#!/usr/bin/env python3
"""Recover the Navi host-ABI registry (the `env.testFunNN` bridge) from the raw Mach-O.

How the bridge is wired, from MLBB 2.1.88:

  Navi_ImportResolver  0x31B270C
      module "env"                    -> bsearch(g_NaviHostABITable @0x2176968,
                                                 356 records x 24 bytes)
                                         record = { const char *name; callback[16] }
                                         miss -> per-instance fallback sub_31B24A8
      module "wasi_snapshot_preview1" -> Navi_ResolveWasiImport
      miss -> "[NaviError] Resolve function %s.%s failed"

  InitFunc_64_0  0x31BC994 (0x1A33C bytes) builds 168 stack records, each
  `{ callback, std::string name }` (32 bytes), then copies them into the per-instance
  fallback registry.  The callback is the first word of each record.  The copy is done
  by `sub_2FB4DC0`, which InitFunc_64_0 calls once.  `sub_2FBDDE4` is NOT the registrar
  -- it is a non-returning failure/unwind helper, one call site per entry.

  Both verified by decompilation:
    sub_2FB4DC0(dest_vec, src_array, count) is a vector copy-ctor over 32-byte elements:
      +0x00  void*        callback      copied raw as the first quadword
      +0x08  std::string  name          24 bytes; long-form flag is the sign bit of +0x1F,
                                        so it takes the SSO fast path or sub_2FBDE8C
    sub_2FBDDE4() is `__noreturn`, takes no arguments, and guards a one-time init before
    a throw -- the libc++ __throw_length_error shape.  Its 168 call sites are the
    length-error path of 168 vector/string operations, which is why the count matched
    and briefly looked like a per-entry registration.

  Entries are therefore segmented by their *store* sites (navi_abi_records.RECORDS),
  never by a call: entry i's name blob and LCG seed both live in
  (store[i-1], store[i]].

  The name strings exist nowhere in plaintext. Each is XOR'd with an LCG keystream
  and materialised into a __bss scratch buffer at init:

      k = 134775813 * k + 1                (mod 2^32)   -- Borland/Turbo Pascal LCG
      out_word[j] = blob_word[j] ^ k       -- k advanced BEFORE each word
      trailing bytes use successive bytes of the final k

  Verified byte-exact: blob 0x8CBD2, seed 0x5DD9481F, len 9 -> "testFun1".

Address mapping: __TEXT is file-identity; __BD_TEXT (where all Navi/BD code lives) is
file = vaddr - 0x2B0000.
"""
import collections
import struct
import sys

BIN = "/Users/eux/Documents/MLBBDump/2.1.88/MLBB2.1.88"
BD_DELTA = 0x2B0000
BD_LO, BD_HI = 0x23E4000, 0x9C20000
TEXT_HI = 0xDE4000
M = 0xFFFFFFFF

INIT_VA, INIT_SIZE = 0x31BC994, 0x1A33C
NAME_LO, NAME_HI = 0x8C000, 0x8E000
RECORD_BASE, RECORD_SIZE, RECORD_COUNT = 0x20, 32, 0xA8

IMG = open(BIN, "rb").read()


def va2off(va):
    return va - BD_DELTA if va >= BD_LO else va


def rd(va, n):
    o = va2off(va)
    return IMG[o:o + n]


def lcg(k):
    return (134775813 * k + 1) & M


def decode(va, seed, n):
    blob = rd(va, n)
    out, k = bytearray(), seed
    for j in range(0, (n // 4) * 4, 4):
        k = lcg(k)
        out += (int.from_bytes(blob[j:j + 4], "little") ^ k).to_bytes(4, "little")
    for t, i in enumerate(range((n // 4) * 4, n)):
        out.append(blob[i] ^ ((k >> (8 * t)) & 0xFF))
    return bytes(out)


def sx(v, bits):
    return v - (1 << bits) if v & (1 << (bits - 1)) else v


def scan(va, size):
    """-> (pcrel, imms, bls): resolved ADRP/ADD targets, 32-bit MOV values, BL edges."""
    code = rd(va, size)
    pend, pcrel, imms, bls, cur = {}, {}, [], [], {}
    for i in range(0, size, 4):
        w = int.from_bytes(code[i:i + 4], "little")
        pc = va + i
        top = w & 0x9F000000
        if top in (0x90000000, 0x10000000):
            imm = sx((((w >> 5) & 0x7FFFF) << 2) | ((w >> 29) & 3), 21)
            r = w & 31
            if top == 0x90000000:
                pend[r] = (((pc >> 12) << 12) + (imm << 12), pc)
            else:
                pcrel[pc] = pc + imm
                pend.pop(r, None)
        elif (w & 0xFF800000) == 0x91000000:
            rn, rdd = (w >> 5) & 31, w & 31
            off = ((w >> 10) & 0xFFF) << (12 if (w >> 22) & 1 else 0)
            if rn in pend:
                base, apc = pend[rn]
                pcrel[apc] = pcrel[pc] = base + off
                # The result must never stay pending as a *page base*: chaining a second
                # ADD onto it synthesises interior addresses that are not symbol starts.
                # But the ADRP base register itself must survive when the result goes to
                # a different register -- one ADRP commonly feeds several ADDs.
                if rdd == rn:
                    pend.pop(rn, None)      # base register overwritten by the result
                else:
                    pend.pop(rdd, None)     # result register is not a page base
        elif (w & 0x7F800000) in (0x52800000, 0x72800000):
            r, imm16, hw = w & 31, (w >> 5) & 0xFFFF, (w >> 21) & 3
            base = cur.get(r, 0) if (w & 0x7F800000) == 0x72800000 else 0
            cur[r] = (base & ~(0xFFFF << (16 * hw)) | (imm16 << (16 * hw))) & M
            imms.append((pc, cur[r]))
        elif (w & 0xFC000000) == 0x94000000:
            bls.append((pc, pc + (sx(w & 0x3FFFFFF, 26) << 2)))
    return pcrel, imms, bls


def recover_callbacks():
    """Return callback stores; a `got` value is an imported pointer loaded at runtime."""
    targets, stack, stores = {}, {31: 0}, {}
    code = rd(INIT_VA, INIT_SIZE)
    for i in range(0, INIT_SIZE, 4):
        w = int.from_bytes(code[i:i + 4], "little")
        pc = INIT_VA + i
        top = w & 0x9F000000
        if top in (0x90000000, 0x10000000):
            imm = sx((((w >> 5) & 0x7FFFF) << 2) | ((w >> 29) & 3), 21)
            reg = w & 31
            targets[reg] = (((pc >> 12) << 12) + (imm << 12)
                            if top == 0x90000000 else pc + imm)
            stack.pop(reg, None)
        elif (w & 0x7F800000) == 0x11000000:
            src, dst = (w >> 5) & 31, w & 31
            off = ((w >> 10) & 0xFFF) << (12 if (w >> 22) & 1 else 0)
            if src in targets and isinstance(targets[src], int):
                targets[dst] = targets[src] + off
                stack.pop(dst, None)
            elif src in stack:
                stack[dst] = stack[src] + off
                targets.pop(dst, None)
        elif (w & 0xFFC00000) == 0xF9400000:  # LDR Xt, [Xn,#imm]
            dst, base = w & 31, (w >> 5) & 31
            if base in targets and isinstance(targets[base], int):
                targets[dst] = ("got", targets[base] + (((w >> 10) & 0xFFF) * 8))
                stack.pop(dst, None)
        elif (w & 0xFFC00000) == 0xF9000000:  # STR Xt, [Xn,#imm]
            src, base = w & 31, (w >> 5) & 31
            off = stack.get(base, -1) + (((w >> 10) & 0xFFF) * 8)
            if src in targets and RECORD_BASE <= off < RECORD_BASE + RECORD_SIZE * RECORD_COUNT:
                delta = off - RECORD_BASE
                if delta % RECORD_SIZE == 0:
                    stores[delta // RECORD_SIZE] = (pc, targets[src])

    assert set(stores) == set(range(RECORD_COUNT)), "incomplete callback record table"
    assert stores[0][1] == 0x2F9FA44, "testFun1 callback anchor changed"
    return [{"index": i, "store_pc": stores[i][0],
             "callback": stores[i][1] if isinstance(stores[i][1], int) else None,
             "got": stores[i][1][1] if isinstance(stores[i][1], tuple) else None}
            for i in range(RECORD_COUNT)]


def recover():
    """Recover independently decoded name blobs; their record pairing is not solved."""
    pcrel, imms, bls = scan(INIT_VA, INIT_SIZE)
    names = sorted({t for t in pcrel.values() if NAME_LO <= t < NAME_HI})
    span = {b: (names[i + 1] - b if i + 1 < len(names) else 12)
            for i, b in enumerate(names)}
    seeds = sorted({v for _, v in imms})

    # InitFunc has two phases: phase 1 decodes each name and loads its handler into a
    # 32-byte stack record; phase 2 is `len(regs)` back-to-back registration calls that
    # walk those records in order. So entries must be segmented by phase-1 name blocks,
    # not by the registration calls -- the calls carry no ADRLs of their own.
    first = {}
    for pc, t in sorted(pcrel.items()):
        if NAME_LO <= t < NAME_HI:
            first.setdefault(t, pc)
    order = sorted(first, key=lambda b: first[b])
    # NOTE: handler pairing is NOT solved. Every proximity heuristic tried here failed
    # its sanity check -- segmenting by phase-1 name blocks yields 204 blocks for 168
    # entries, and the "nearest" __BD_TEXT target is sometimes an odd address, which
    # cannot be an arm64 entry point. The handler for each name therefore stays unknown;
    # see the open problem noted in reports/analysis.md.
    entries = []
    for i, b in enumerate(order):
        e = {"index": i, "blob": b,
             "handler": None, "name": None, "seed": None}
        if True:
            n = span[b]
            for seed in seeds:
                for ln in (n, n - 1, n - 2):
                    if ln < 2:
                        continue
                    d = decode(b, seed, ln)
                    if b"\0" in d:
                        s = d[:d.index(b"\0")]
                        if s[:7] in (b"testFun", b"deadFun") and s[7:].isdigit():
                            e["name"], e["seed"] = s.decode(), seed
                            break
                if e["name"]:
                    break
        entries.append(e)
    return entries


if __name__ == "__main__":
    assert decode(0x8CBD2, 0x5DD9481F, 9) == b"testFun1\0", "LCG decoder broken"
    callbacks = recover_callbacks()
    es = recover()
    named = [e for e in es if e["name"]]
    withh = []
    print(f"registry entries (phase-1 name blocks): {len(es)}")
    print(f"callback records                    : {len(callbacks)}")
    print(f"  names decoded : {len(named)}")
    print(f"  handlers      : unresolved (pairing heuristics failed their checks)")
    print()
    print(f"{'name':<12} {'blob':>9} {'seed':>11}")
    for e in sorted(es, key=lambda x: (x["name"] or "")[:7] + f"{int((x['name'] or 'x0')[7:] or 0):04d}"):
        if e["name"]:
            print(f"{e['name']:<12} {e['blob']:>#9x} {e['seed']:>#11x}")
    print("\ncallback records (record, callback/GOT slot, store):")
    for e in callbacks:
        name = "testFun1" if e["index"] == 0 else ""
        target = f"{e['callback']:#010x}" if e["callback"] is not None else f"GOT[{e['got']:#010x}]"
        print(f"{e['index']:>3}  {name:<10} {target:<16} {e['store_pc']:#010x}")
    print("\nOnly record 0 is paired to a name byte-exactly; the remaining name variants still need record-level decoding.")
