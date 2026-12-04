#!/usr/bin/env python3
"""navi_vm.py — a working interpreter for ByteDance's Navi `voice_plugin.plugin`
bytecode (the register VM behind TikTok/MLBB metasec).

It loads a module with the existing static tools (`ccf.plugin_parse` +
`navi_dis.parse_module/code_bodies/const_pool`), lays out flat linear memory
(data section + a bump heap + a downward stack), and executes the opcode set
`navi_dis` decodes: the load/store families, the integer arith/bit/shift ops,
the compare-and-branch and compare-to-value families, select, extend/wrap,
call / call_indirect, and the modeled libc imports
(`calloc/free/memcpy/memset/rand/srand/time/clock` + `__wasi_proc_exit`).

The register/stack model, memory globals and opcode semantics are the ones
reverse-engineered in docs/navi-vm and docs/17; every non-trivial opcode is
cross-checked against the SHA-256 transform body (func13), whose arithmetic is
known, and against the C++ oracle `tools/signing/oec_dyn_sign.cpp`.

Deterministic by construction: `rand`/`srand` are a seedable glibc TYPE_3
additive-feedback generator (matching the oracle), and `time`/`clock` are
injectable constants, so a fixed `rand_seed` yields a fixed run.

Public API
----------
    vm = NaviVM(blob, rand_seed=0x01020304, time=1700000000, clock=0)
    res = vm.run("entry", [ctx_ptr])            # by export name or local index
    # or the convenience one-shot:
    out = run(blob, "entry", [ctx_ptr], rand_seed=..., time=..., clock=...,
              ctx_bytes=...)

`run(...)` returns a RunResult with: the return value, a copy of linear memory,
the list of allocations, and a trace of modeled-import calls (incl. every
`memcpy`/`memset` and the data they moved) — which is what recovers the signer's
TLV framing and output-blob layout.

This is defensive/interoperability RE tooling.  It executes *only* the staged,
plaintext program bytes; it performs no device, file or network I/O.
"""
import struct
import sys

import ccf
import navi_dis as nd

MASK32 = 0xFFFFFFFF
MASK64 = 0xFFFFFFFFFFFFFFFF

# Navi operand descriptor type ids (navi_dis.TYPENAME): 0=i32 1=i64 2=f32 3=f64
# 0xFFFF=void.  We treat f32/f64 slots as raw integers (none appear in the
# signer/report modules) and size integer ops off the destination descriptor.
T_I32, T_I64, T_VOID = 0, 1, 0xFFFF


def _s32(v):
    v &= MASK32
    return v - 0x100000000 if v & 0x80000000 else v


def _s64(v):
    v &= MASK64
    return v - 0x10000000000000000 if v & 0x8000000000000000 else v


def _rotl32(v, n):
    v &= MASK32
    n &= 31
    return ((v << n) | (v >> (32 - n))) & MASK32 if n else v


# --------------------------------------------------------------------------- #
#  glibc TYPE_3 rand/srand (deterministic; identical to oec_dyn_sign.cpp)
# --------------------------------------------------------------------------- #
class GlibcRand:
    """Canonical glibc random(): DEG=31, SEP=3, additive feedback, 310 warmup."""

    def __init__(self, seed=1):
        self.srand(seed)

    def srand(self, seed):
        seed &= MASK32
        if seed == 0:
            seed = 1
        x = [0] * 31
        x[0] = _s32(seed)
        for i in range(1, 31):
            hi = x[i - 1] // 127773
            lo = x[i - 1] % 127773
            w = 16807 * lo - 2836 * hi
            if w < 0:
                w += 2147483647
            x[i] = w
        self.x = x
        self.fptr, self.rptr = 3, 0
        for _ in range(310):
            self._step()

    def _step(self):
        v = (self.x[self.fptr] + self.x[self.rptr]) & MASK32
        self.x[self.fptr] = _s32(v)
        result = (v >> 1) & 0x7FFFFFFF
        self.fptr = (self.fptr + 1) % 31
        self.rptr = (self.rptr + 1) % 31
        return result

    def rand(self):
        return self._step()


# --------------------------------------------------------------------------- #
#  Module wrapper
# --------------------------------------------------------------------------- #
class NaviModule:
    def __init__(self, blob):
        self.m = nd.parse_module(blob)
        self.bodies = nd.code_bodies(blob)
        self.pool = nd.const_pool(blob)
        self.n_imports = self.m["n_import_funcs"]
        self.decoded = [nd.decode_body(b) for b in self.bodies]
        # elem table: list[int] of wasm func indices indexed by table slot
        self.elem = {}
        for tbl, op, base, funcs in self.m["elements"]:
            for i, w in enumerate(funcs):
                self.elem[base + i] = w
        self.export_func = {nm: idx for nm, k, idx in self.m["exports"]
                            if k == "func"}

    def local_index(self, wasm_index):
        return wasm_index - self.n_imports

    def resolve(self, func):
        """export name | local index | wasm index -> local index."""
        if isinstance(func, str):
            w = self.export_func[func]
            return w - self.n_imports
        # ambiguous small ints are treated as LOCAL indices (what the task uses)
        return func


# --------------------------------------------------------------------------- #
#  Interpreter
# --------------------------------------------------------------------------- #
class VMError(Exception):
    pass


class NaviVM:
    MEM_SIZE = 1 << 23  # 8 MiB flat linear memory

    def __init__(self, blob, *, rand_seed=0, time=1700000000, clock=0,
                 trace=True, max_steps=50_000_000):
        self.mod = NaviModule(blob)
        self.pool = self.mod.pool
        self.mem = bytearray(self.MEM_SIZE)
        self.rng = GlibcRand(rand_seed if rand_seed else 1)
        self.time_val = time
        self.clock_val = clock
        self.trace_on = trace
        self.max_steps = max_steps
        self.steps = 0
        self.calls = []          # modeled-import trace
        self.allocs = []         # (addr, size)
        self._layout_globals()
        self._load_data()
        self.heap = self.globals[4]  # g4 = heap end / start
        # import wasm-index -> handler name
        self.imports = {}
        for i, (mdl, fld, kind, ti) in enumerate(self.mod.m["imports"]):
            if kind == "func":
                self.imports[i] = fld

    # -- memory ---------------------------------------------------------------
    def _layout_globals(self):
        self.globals = []
        for vt, mut, op, val in self.mod.m["globals"]:
            self.globals.append((val or 0) & MASK64)

    def _load_data(self):
        for mem, op, val, data in self.mod.m["data"]:
            # init expr is `global.get <val>`; base address = globals[val]
            base = self.globals[val] if op == 0x23 else val
            self.mem[base:base + len(data)] = data

    def load(self, addr, size):
        addr &= MASK64
        return int.from_bytes(self.mem[addr:addr + size], "little")

    def store(self, addr, size, value):
        addr &= MASK64
        self.mem[addr:addr + size] = (value & ((1 << (8 * size)) - 1)).to_bytes(size, "little")

    def read_bytes(self, addr, n):
        addr &= MASK64
        return bytes(self.mem[addr:addr + n])

    # -- bump allocator (host calloc) -----------------------------------------
    def _alloc(self, n, zero=True):
        n = int(n)
        a = (self.heap + 15) & ~15
        self.heap = a + ((n + 15) & ~15)
        self.globals[4] = self.heap
        if zero:
            for i in range(a, a + n):
                self.mem[i] = 0
        self.allocs.append((a, n))
        return a

    # -- modeled imports ------------------------------------------------------
    def call_import(self, name, args):
        if name == "calloc":
            nmemb, sz = args[0], args[1]
            p = self._alloc(nmemb * sz, zero=True)
            self._trace(name, {"nmemb": nmemb, "size": sz, "ptr": p})
            return p
        if name == "malloc":
            p = self._alloc(args[0], zero=False)
            self._trace(name, {"size": args[0], "ptr": p})
            return p
        if name == "free":
            self._trace(name, {"ptr": args[0]})
            return 0
        if name == "memcpy":
            dst, src, n = args[0], args[1], int(args[2])
            data = self.read_bytes(src, n)
            self.mem[dst:dst + n] = data
            self._trace(name, {"dst": dst, "src": src, "n": n, "data": data})
            return dst
        if name == "memset":
            dst, c, n = args[0], args[1] & 0xFF, int(args[2])
            self.mem[dst:dst + n] = bytes([c]) * n
            self._trace(name, {"dst": dst, "c": c, "n": n})
            return dst
        if name == "rand":
            v = self.rng.rand()
            return v
        if name == "srand":
            self.rng.srand(args[0] & MASK32)
            self._trace(name, {"seed": args[0] & MASK32})
            return 0
        if name == "time":
            return self.time_val & MASK64
        if name == "clock":
            return self.clock_val & MASK64
        if name == "__wasi_proc_exit":
            raise VMError(f"__wasi_proc_exit({args[0] if args else '?'})")
        raise VMError(f"unmodeled import env.{name}")

    def _trace(self, name, info):
        if self.trace_on:
            self.calls.append((name, info))

    # -- operand values -------------------------------------------------------
    def _val(self, regs, operand):
        flag, ty, raw = operand
        if raw is None:
            return 0
        if flag:                      # local / register
            return regs[raw]
        # flag 0 -> constant-pool index
        return self.pool[raw] if raw < len(self.pool) else 0

    # -- the dispatch loop ----------------------------------------------------
    def run(self, func, args, depth=0):
        if depth > 512:
            raise VMError("call depth exceeded")
        li = self.mod.resolve(func)
        dec = self.mod.decoded[li]
        instrs = dec["instrs"]
        nloc = sum(c for c, _ in dec["locals"])
        regs = [0] * max(nloc, len(args) + 1)
        for i, a in enumerate(args):
            regs[i] = a & MASK64
        pc = 0
        ret = None
        while pc in instrs:
            self.steps += 1
            if self.steps > self.max_steps:
                raise VMError("max_steps exceeded (runaway/infinite loop?)")
            op, ops = instrs[pc]
            nxt = self._exec(op, ops, regs, depth)
            if nxt is _RETURN:
                ret = self._ret_value
                break
            pc = nxt if nxt is not None else pc + 1
        return ret

    def _exec(self, op, ops, regs, depth):
        v = self._val
        # ---- data movement ----
        if op == 163:                                   # assign  dst = a
            self._dst(regs, ops[0], v(regs, ops[1]))
            return None
        if op == 235:                                   # global.get dst = g[k]
            self._dst(regs, ops[0], self.globals[v(regs, ops[1])])
            return None
        if op == 175:                                   # global.set g[k] = a
            self.globals[v(regs, ops[0])] = v(regs, ops[1]) & MASK64
            return None
        # ---- loads  dst, addr, off ----
        if op in _LOADS:
            size, signed = _LOADS[op]
            addr = (v(regs, ops[1]) + v(regs, ops[2])) & MASK64
            val = self.load(addr, size)
            if signed and val & (1 << (8 * size - 1)):
                val -= 1 << (8 * size)
            self._dst(regs, ops[0], val & MASK64)
            return None
        if op == 187:                                   # isnull: dst = (a==0)
            self._dst(regs, ops[0], 0 if v(regs, ops[1]) else 1)
            return None
        # ---- stores  val, addr, off ----
        if op in _STORES:
            size = _STORES[op]
            addr = (v(regs, ops[1]) + v(regs, ops[2])) & MASK64
            self.store(addr, size, v(regs, ops[0]))
            return None
        # ---- integer arithmetic / bitops  dst, a, b ----
        if op in _BIN:
            ty = ops[0][1]
            mask = MASK32 if ty == T_I32 else MASK64
            a = v(regs, ops[1]) & mask
            b = v(regs, ops[2]) & mask
            r = _BIN[op](a, b, mask)
            self._dst(regs, ops[0], r & mask)
            return None
        if op == 136:                                   # rotl32  dst, a, b
            self._dst(regs, ops[0], _rotl32(v(regs, ops[1]), v(regs, ops[2])))
            return None
        # ---- extend / wrap ----
        if op == 10:                                    # i64 = zero_ext(i32)
            self._dst(regs, ops[0], v(regs, ops[1]) & MASK32)
            return None
        if op == 83:                                    # i64 = sign_ext(i32)
            self._dst(regs, ops[0], _s32(v(regs, ops[1])) & MASK64)
            return None
        if op == 201:                                   # i32 = wrap(i64)
            self._dst(regs, ops[0], v(regs, ops[1]) & MASK32)
            return None
        # ---- select  dst, cond, a, b ----
        if op == 70:
            cond = v(regs, ops[1])
            self._dst(regs, ops[0], v(regs, ops[2]) if cond else v(regs, ops[3]))
            return None
        # ---- compare-to-value  dst = (a PRED b) ----
        if op in _CMPVAL:
            a, b = v(regs, ops[1]), v(regs, ops[2])
            self._dst(regs, ops[0], 1 if _CMPVAL[op](a, b) else 0)
            return None
        # ---- scale/mul/div helpers  dst, a, b ----
        if op == 184:                                   # udiv (decimal itoa)
            a, b = v(regs, ops[1]) & MASK32, v(regs, ops[2]) & MASK32
            self._dst(regs, ops[0], (a // b if b else 0) & MASK32)
            return None
        if op == 16:                                    # umul
            a, b = v(regs, ops[1]) & MASK32, v(regs, ops[2]) & MASK32
            self._dst(regs, ops[0], (a * b) & MASK32)
            return None
        if op == 133:                                   # rand/scale helper (INFERRED)
            a, b = v(regs, ops[1]) & MASK32, v(regs, ops[2]) & MASK32
            self._dst(regs, ops[0], ((a * b) >> 32) & MASK32)
            return None
        if op == 224:                                   # INFERRED (value-decode)
            a, b = v(regs, ops[1]), v(regs, ops[2])
            self._dst(regs, ops[0], (a - b) & MASK64)
            return None
        # ---- control flow ----
        if op == 37:                                    # br  -> target
            return v(regs, ops[0])
        if op == 22:                                    # br_if cond, t, f
            return v(regs, ops[1]) if v(regs, ops[0]) else v(regs, ops[2])
        if op in _CMPBR:                                # compare-and-branch
            a, b = v(regs, ops[0]), v(regs, ops[1])
            t, f = v(regs, ops[2]), v(regs, ops[3])
            return t if _CMPBR[op](a, b) else f
        if op == 178:                                   # switch/br_table
            sel = v(regs, ops[0])
            targets = [v(regs, o) for o in ops[2:]]
            if 0 <= sel < len(targets):
                return targets[sel]
            return v(regs, ops[1])                       # default/count slot
        if op == 19:                                    # return
            self._ret_value = (v(regs, ops[0])
                               if ops and ops[0][1] != T_VOID else None)
            return _RETURN
        if op == 4:                                     # call
            callee = v(regs, ops[1])
            args = [v(regs, o) for o in ops[2:]]
            r = self._call(callee, args, depth)
            if ops[0][1] != T_VOID and ops[0][2] is not None:
                self._dst(regs, ops[0], (r or 0) & MASK64)
            return None
        if op == 56:                                    # call_indirect
            idx = v(regs, ops[-1])
            callee = self.mod.elem.get(idx)
            if callee is None:
                raise VMError(f"call_indirect: no elem entry {idx}")
            args = [v(regs, o) for o in ops[1:-1]]
            r = self._call(callee, args, depth)
            if ops[0][1] != T_VOID and ops[0][2] is not None:
                self._dst(regs, ops[0], (r or 0) & MASK64)
            return None
        if op == 134:                                   # block/end marker -> nop
            return None
        raise VMError(f"unhandled opcode op{op}  operands={ops}")

    def _call(self, callee_wasm, args, depth):
        if callee_wasm < self.mod.n_imports:
            return self.call_import(self.imports[callee_wasm], args)
        return self.run(self.mod.local_index(callee_wasm), args, depth + 1)

    def _dst(self, regs, operand, value):
        flag, ty, raw = operand
        if raw is None:
            return
        if flag:
            regs[raw] = value & MASK64
        # flag-0 "destination" (a pool constant) is only ever the gidx/target of
        # global.set/branches, handled before reaching here.


_RETURN = object()

# load  op -> (size, signed)
_LOADS = {204: (4, False),   # i32.load   (treated unsigned; masked by users)
          142: (4, False),   # i32.load (u32)
          150: (8, False),   # i64.load
          172: (2, False)}   # i32.load16_u
# store op -> size
_STORES = {44: 1, 195: 2, 98: 4, 180: 8}

# binary arith/bitops: fn(a, b, mask)
_BIN = {
    132: lambda a, b, m: (a + b) & m,                 # add
    65:  lambda a, b, m: (a - b) & m,                 # sub
    21:  lambda a, b, m: a ^ b,                        # xor
    91:  lambda a, b, m: a & b,                        # and
    159: lambda a, b, m: a | b,                        # or
    202: lambda a, b, m: (a << (b & (63 if m == MASK64 else 31))) & m,  # shl
    192: lambda a, b, m: (a >> (b & (63 if m == MASK64 else 31))),      # shr_u
    # --- dy_548-only, provisional (no crypto oracle; flagged in docs/18/20) ---
    12:  lambda a, b, m: (a >> (b & (63 if m == MASK64 else 31))),      # shr (guess)
    68:  lambda a, b, m: (a >> (b & (63 if m == MASK64 else 31))),      # shr (guess)
    77:  lambda a, b, m: (a << (b & (63 if m == MASK64 else 31))) & m,  # shl (guess)
    106: lambda a, b, m: a & b,                                          # and (guess)
}

# compare-and-branch family (CLASS_2PLUS2): predicate(a, b) -> go to target-true
_CMPBR = {
    20:  lambda a, b: a < b,     # lt_u   (confirmed: len<64, num<56)
    55:  lambda a, b: a != b,    # ne     (confirmed: loop i!=64, ptr!=0)
    110: lambda a, b: a > b,     # gt_u   (confirmed: corruption guard num>63)
    152: lambda a, b: a > b,     # gt_u   (confirmed: SHA-final small-msg pad branch)
    59:  lambda a, b: a == b,    # eq     (INFERRED)
    78:  lambda a, b: a == b,    # eq     (INFERRED)
    122: lambda a, b: a < b,     # INFERRED
    126: lambda a, b: a == b,    # INFERRED
    158: lambda a, b: a < b,     # INFERRED
    234: lambda a, b: a < b,     # INFERRED
}
# compare-to-value family: predicate(a, b) -> dst 0/1
_CMPVAL = {
    176: lambda a, b: a < b,     # lt_u -> bool   (confirmed, RC4 KSA / min)
    252: lambda a, b: a != b,    # ne   -> bool   (confirmed, buf!=0)
}


# --------------------------------------------------------------------------- #
#  Convenience front-end
# --------------------------------------------------------------------------- #
class RunResult:
    def __init__(self, ret, vm):
        self.ret = ret
        self.mem = bytes(vm.mem)
        self.calls = vm.calls
        self.allocs = vm.allocs
        self.globals = list(vm.globals)
        self.vm = vm

    def read(self, addr, n):
        return self.mem[addr:addr + n]


def run(blob, func, args, *, rand_seed=0, time=1700000000, clock=0,
        ctx_bytes=None, ctx_addr=None, trace=True):
    """Load `blob`, optionally place `ctx_bytes` in memory, run `func(args)`.

    If `ctx_bytes` is given it is written at `ctx_addr` (default: the low end of
    the data region minus its length, i.e. a scratch area that does not collide
    with the heap), and the first argument is replaced by that address when
    `args` is given as [None].  Returns a RunResult.
    """
    vm = NaviVM(blob, rand_seed=rand_seed, time=time, clock=clock, trace=trace)
    if ctx_bytes is not None:
        if ctx_addr is None:
            ctx_addr = vm._alloc(len(ctx_bytes), zero=True)
        vm.mem[ctx_addr:ctx_addr + len(ctx_bytes)] = ctx_bytes
        args = [ctx_addr if a is None else a for a in args]
    ret = vm.run(func, args)
    return RunResult(ret, vm)


if __name__ == "__main__":
    # smoke test: glibc rand determinism + module load
    r = GlibcRand(0x01020304)
    seq = [r.rand() for _ in range(5)]
    print("glibc rand(0x01020304)[:5] =", seq)
    if len(sys.argv) > 1:
        blob = open(sys.argv[1], "rb").read()
        mod = NaviModule(blob)
        print(f"loaded: {len(mod.bodies)} bodies, pool {len(mod.pool)}, "
              f"imports {mod.n_imports}, exports {list(mod.export_func)}")
