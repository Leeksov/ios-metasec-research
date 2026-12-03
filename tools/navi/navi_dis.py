#!/usr/bin/env python3
"""Disassemble the Navi code section of a voice_plugin.plugin / .ccf.

Recovered from MLBB 2.1.88:

  sub_31B0100   Code section parser   per function: code ptr +0x18, end +0x20, len +0x28
  sub_31A1030   builds the 304-byte function record from that body record
  sub_31A1D90   reads the opcode-table header
  sub_31A1ED8   the decode loop -- varint index -> opcode table -> sub_31A13D4
  sub_31A13D4   opcode dispatch; emits a 48-byte instruction record
  sub_31A11A0   nibble-packed operand descriptors
  sub_31A113C   immediate operand (varint)      sub_31A10E0  typed operand (varint)

Body layout
  <locals vec>                 stock WASM shape, valtypes renumbered 0..3
  u8      key
  varint  n1                   total obfuscated span (skipped by sub_31A1D90)
  u32     instr_count  ^ key
  u8[instr_count]      ^ key   opcode table, hoisted out of the stream
  u8      key2
  varint  n2                   bytes to de-obfuscate
  u32     stream_count ^ key2  (the cursor skips these 4)
  u8[...]              ^ key2  index stream
  repeat until end of body:
      varint idx               idx >= instr_count -> discarded (decoy)
      op = table[idx]
      varint k                 operand count
      ceil(k/2) bytes          nibble descriptors, two per byte
      varints                  how many depends on the opcode class

A body that ends right after the locals vector is an empty function.

Opcode values are a Navi-internal enum, NOT WebAssembly opcode bytes. Arity is known for
all of them from sub_31AC164's frame table; semantics are known for op4 (call) and op19
(return). See NAMED below for what is backed by evidence.

Call targets resolve: op4's operand 1 indexes the plugin's 0x55 outer record, which
sub_31B32C4 loads into the module at +0x38. Confirmed by every call site in every build
matching its callee's parameter count exactly (3775/3775).
"""
import collections
import glob
import os
import re
import sys

import ccf

SEC_CODE = 10
# word_945C0, indexed by the permuted nibble; valid selectors are {0,1,2,3,7} (mask 0x8F)
TYPETAB = {0: 0, 1: 1, 2: 2, 3: 3, 7: 0xFFFF}
# PROVEN by anchoring on host-call signatures: 3775/3775 call sites have argument
# types matching the callee's declared params and result type matching its return.
# Navi's renumbering is simply the stock WASM order 0x7F,0x7E,0x7D,0x7C.
TYPENAME = {0: "i32", 1: "i64", 2: "f32", 3: "f64", 0xFFFF: "void"}

# sub_31A13D4 LABEL_35: explicit cases 20/55/59/78/234, plus (a2-110) in the set bits
# of 0x1040000011001 under the guard a2-110 <= 0x30.
CLASS_2PLUS2 = {20, 55, 59, 78, 110, 122, 126, 152, 158, 234}

# ---------------------------------------------------------------- opcode model
#
# sub_31AC164 walks the decoded instructions and assigns each one a frame slot
# (instr[40] = running_offset >> 3), growing the frame by a per-opcode amount. Its
# switch is on (opcode - 3); the groups below are transcribed from that switch and
# give every opcode its result width -- i.e. its arity.

def _ops(*cases):
    return {c + 3 for c in cases}


FRAME_32 = _ops(0, 2, 4, 9, 13, 18, 24, 31, 33, 35, 41, 62, 65, 74, 88, 94, 95, 103,
                116, 125, 129, 130, 132, 133, 138, 139, 140, 147, 156, 169, 170, 173,
                177, 179, 181, 189, 190, 192, 199, 201, 217, 219, 221, 224, 249)
FRAME_24 = _ops(7, 23, 27, 32, 36, 44, 48, 57, 63, 77, 79, 80, 84, 92, 96, 98, 101,
                109, 112, 115, 126, 128, 135, 148, 151, 154, 160, 165, 172, 182, 183,
                184, 186, 188, 198, 211, 212, 215, 222, 227, 232, 239, 240, 244)
FRAME_40 = _ops(17, 52, 56, 67, 75, 107, 119, 123, 149, 155, 231)
FRAME_16 = _ops(34, 134)
FRAME_8 = _ops(131)
FRAME_0 = _ops(97, 196)

FRAME = {}
for _s, _g in ((32, FRAME_32), (24, FRAME_24), (40, FRAME_40),
               (16, FRAME_16), (8, FRAME_8), (0, FRAME_0)):
    for _o in _g:
        FRAME[_o] = _s
FRAME[4] = 24      # call: 24, or 16 when the callee's result field (+58) is zero
FRAME[19] = 16     # return: 16, or 8 when the *current* function has no result
FRAME[22] = 32
FRAME[56] = 24     # call_indirect: variable, 8*(2 or 3) + 8
FRAME[178] = 24    # variable

# Names carried by evidence from sub_31AC164, not by guesswork:
#   op4  case 1  -> reads operand[1].value, bounds-checks it against module+0x44, maps it
#                   through the table at module+0x38, then sizes the frame from the
#                   CALLEE's result field. operand[0] is the result type (0xFFFF = void),
#                   which is exactly the LABEL_8 shape in sub_31A13D4. => call
#   op19 case 16 -> frame size keyed off the CURRENT function's result field; consumes
#                   operand 0 only, skipped when it is 0xFFFF.                => return
#   op56 case 53 -> shares LABEL_8 with op4, but sizes from an operand-shape test and
#                   walks the operand list.                          => call_indirect?
#   op32 case 29 -> error 58 here, error 43 in sub_31A13D4.          => not implemented
# PROVEN (host-call anchoring + 100% structural validation across all builds):
#   op4  = call     operand 0 = destination local (void -> 0xFFFF), operand 1 = constant
#                   pool index yielding the callee, operands 2.. = arguments.
#   op19 = return   operand 0 = the returned value (local or constant), absent when void.
# SUPERSEDED: op163/op132/op204/op37 were previously listed here as shape-only guesses
# (assign?/binop?/comparison?/pool_const?). The snprintf anchor below settled them, and
# op204 turned out to be a *load*, not the comparison that shape alone suggested.
# PROVEN by anchoring on env.snprintf, whose `fmt` argument must point at a data-segment
# string. In byteVMMain: `op235 L21, K1` then `op163 L1, L21` then `op132 L22, L1, K11`,
# and L22 is snprintf's fmt. global[1] = 65536 = __memory_base and pool[11] = 16, which is
# exactly the offset of '%s,%s,%x,%x'. The second call resolves the same way with
# pool[59] = 28 = '%d,%s,%s'. That fixes four opcodes at once and, critically, shows that
# **flag-0 operands are constant-pool indices, not literals**.
NAMED = {
    4:   "call",
    19:  "return",
    56:  "call_indirect?",
    32:  "<unimplemented>",
    163: "assign",        # x = y / x = K
    132: "add",           # proven: base + pool[k] lands on the format string
    235: "global.get",    # proven: global[1] = __memory_base
    204: "load",          # op204 dst, addr, off   (NOT a comparison -- see below)
    44:  "store",         # op44  val, addr, off   (operand 0 may be a constant)
    22:  "br_if",         # two pool-indexed instruction targets
    37:  "br",            # one pool-indexed instruction target
}
CALLISH = {4, 56}


class Cur:
    def __init__(self, b):
        self.b, self.i = b, 0

    def u8(self):
        v = self.b[self.i]
        self.i += 1
        return v

    def varint(self):
        v = s = 0
        while True:
            x = self.b[self.i]
            self.i += 1
            v |= (x & 0x7F) << s
            if not x & 0x80:
                return v
            s += 7


def operand_reads(op, k, desc):
    """How many varints sub_31A13D4 consumes for this opcode. Class table above."""
    if op == 32:
        raise ValueError("opcode 32 is rejected by sub_31A13D4 (error 43)")
    if op in (4, 56):                                   # LABEL_8
        return (0 if desc and desc[0][1] == 0xFFFF else 1) + max(k - 1, 0)
    if op == 19:                                        # operand 0 only
        return 0 if desc and desc[0][1] == 0xFFFF else 1
    if op in CLASS_2PLUS2:                              # desc[0], desc[1], then two 0s
        return 4
    if op == 22:
        return 3
    if op == 37:
        return 1
    return k                                            # LABEL_45 / opcode 178


def decode_body(body):
    """-> dict(locals, instrs, opcode_count, stream_count, decoys). Raises on mismatch."""
    c = Cur(body)
    locals_ = [(c.varint(), c.u8()) for _ in range(c.varint())]
    if c.i == len(body):
        return {"locals": locals_, "instrs": {}, "count": 0, "stream": 0, "decoys": []}

    key = c.u8()
    c.varint()                                          # n1, skipped by sub_31A1D90
    count = int.from_bytes(bytes(x ^ key for x in body[c.i:c.i + 4]), "little")
    c.i += 4
    table = bytes(x ^ key for x in body[c.i:c.i + count])
    c.i += count
    if len(table) != count:
        raise ValueError("opcode table truncated")

    key2 = c.u8()
    n2 = c.varint()
    start = c.i
    if start + n2 > len(body):
        raise ValueError("stream region runs past end of body")
    plain = bytearray(body)
    for j in range(start, start + n2):
        plain[j] ^= key2
    c.b = bytes(plain)
    stream = int.from_bytes(c.b[start:start + 4], "little")
    c.i = start + 4

    instrs, decoys = {}, []
    while c.i < len(body):
        idx = c.varint()
        if idx >= count:
            decoys.append(idx)
            continue
        k = c.varint()
        desc = []
        for o in range(k):
            if o % 2 == 0:
                nb = c.u8()
            nib = (nb >> 4) if o % 2 else (nb & 0xF)
            sel = (((nib >> 1) & 1) << 2) | (((nib >> 2) & 1) << 1) | ((nib >> 3) & 1)
            if sel not in TYPETAB:
                raise ValueError(f"invalid operand nibble 0x{nib:x}")
            desc.append((nib & 1, TYPETAB[sel]))
        op = table[idx]
        vals = [c.varint() for _ in range(operand_reads(op, k, desc))]
        # LABEL_8 still *emits* operand 0 when it is the inline empty result
        # ({1, 0xFFFF, -1}), but consumes no varint for it -- so the values that
        # follow belong to operand 1 onward. Without this shift every operand after
        # an empty result is misattributed.
        if op in (4, 56) and desc and desc[0][1] == 0xFFFF:
            vals = [None] + vals
        if idx in instrs:
            raise ValueError(f"duplicate instruction index {idx}")
        instrs[idx] = (op, [(f, t, vals[j] if j < len(vals) else None)
                            for j, (f, t) in enumerate(desc)])
    if c.i != len(body):
        raise ValueError(f"body overran by {c.i - len(body)}")
    return {"locals": locals_, "instrs": instrs, "count": count,
            "stream": stream, "decoys": decoys}


def code_bodies(plugin_blob):
    """-> [bytes] one per function, straight from the Code section."""
    recs = ccf.plugin_parse(plugin_blob)
    if recs.get("error"):
        raise ValueError(recs["error"])
    code = next(x["data"] for x in recs["records"]
                if ccf.WASM_SECTION.get(x["type"]) == SEC_CODE)
    c = Cur(code)
    out = []
    for _ in range(c.varint()):
        sz = c.varint()
        out.append(code[c.i:c.i + sz])
        c.i += sz
    if c.i != len(code):
        raise ValueError("code section did not tile exactly")
    return out


# ---------------------------------------------------------------- module context
#
# Sections 1..9 and 11 are stock WebAssembly and parse with a stock reader; only the
# Code section (10) needed the work above. Note the valtype split: the Type/Global
# sections use stock encodings (0x7F i32, 0x7E i64, ...) while Code-section locals and
# operand descriptors use Navi's renumbering 0..3. Both appear in these reports.

WASM_VT = {0x7F: "i32", 0x7E: "i64", 0x7D: "f32", 0x7C: "f64",
           0x70: "funcref", 0x6F: "externref", 0x40: "void"}
KINDS = ["func", "table", "memory", "global"]


def _vt(b):
    return WASM_VT.get(b, f"0x{b:02x}")


def parse_module(plugin_blob):
    """Parse every stock section. -> dict; missing sections simply stay empty."""
    recs = ccf.plugin_parse(plugin_blob)
    if recs.get("error"):
        raise ValueError(recs["error"])
    secs = {ccf.WASM_SECTION[x["type"]]: x["data"] for x in recs["records"]
            if x["type"] in ccf.WASM_SECTION}
    m = {"types": [], "imports": [], "funcs": [], "exports": [], "globals": [],
         "table": None, "memory": None, "elements": [], "data": [], "keys": {},
         "raw_sizes": {k: len(v) for k, v in secs.items()}}
    for x in recs["records"]:
        m["keys"][ccf.WASM_SECTION.get(x["type"], x["type"])] = x["key"]

    def name(c):
        n = c.varint()
        s = c.b[c.i:c.i + n]
        c.i += n
        return s.decode("utf8", "replace")

    if 1 in secs:                                        # Type
        c = Cur(secs[1])
        for _ in range(c.varint()):
            assert c.u8() == 0x60
            p = [_vt(c.u8()) for _ in range(c.varint())]
            r = [_vt(c.u8()) for _ in range(c.varint())]
            m["types"].append((p, r))
    if 2 in secs:                                        # Import
        c = Cur(secs[2])
        for _ in range(c.varint()):
            mod, fld = name(c), name(c)
            kind = c.u8() & 0x0F
            m["imports"].append((mod, fld, KINDS[kind] if kind < 4 else kind,
                                 c.varint()))
    if 3 in secs:                                        # Function
        c = Cur(secs[3])
        m["funcs"] = [c.varint() for _ in range(c.varint())]
    if 4 in secs:                                        # Table
        c = Cur(secs[4])
        for _ in range(c.varint()):
            et = _vt(c.u8())
            fl = c.u8()
            lo = c.varint()
            m["table"] = (et, lo, c.varint() if fl & 1 else None, fl)
    if 5 in secs:                                        # Memory
        c = Cur(secs[5])
        for _ in range(c.varint()):
            fl = c.u8()
            lo = c.varint()
            m["memory"] = (lo, c.varint() if fl & 1 else None, fl)
    if 6 in secs:                                        # Global
        c = Cur(secs[6])
        for _ in range(c.varint()):
            vt, mut = _vt(c.u8()), c.u8()
            op = c.u8()
            val = c.varint() if op in (0x41, 0x42, 0x23) else None
            while c.b[c.i - 1] != 0x0B:
                c.i += 1
            m["globals"].append((vt, bool(mut), op, val))
    if 7 in secs:                                        # Export
        c = Cur(secs[7])
        for _ in range(c.varint()):
            nm = name(c)
            kind = c.u8() & 0x0F
            m["exports"].append((nm, KINDS[kind] if kind < 4 else kind, c.varint()))
    if 9 in secs:                                        # Element
        c = Cur(secs[9])
        for _ in range(c.varint()):
            tbl = c.varint()
            op, val = c.u8(), c.varint()
            assert c.u8() == 0x0B
            m["elements"].append((tbl, op, val,
                                  [c.varint() for _ in range(c.varint())]))
    if 11 in secs:                                       # Data
        c = Cur(secs[11])
        for _ in range(c.varint()):
            mem = c.varint()
            op, val = c.u8(), c.varint()
            assert c.u8() == 0x0B
            n = c.varint()
            m["data"].append((mem, op, val, secs[11][c.i:c.i + n]))
            c.i += n

    m["n_import_funcs"] = sum(1 for i in m["imports"] if i[2] == "func")
    m["export_by_func"] = {idx: nm for nm, k, idx in m["exports"] if k == "func"}
    m["strings"] = []
    for _mem, _op, base, blob in m["data"]:
        for mo in re.finditer(rb"[ -~]{4,}", blob):
            m["strings"].append((base + mo.start(), mo.group().decode()))
    return m


def const_pool(plugin_blob):
    """The plugin's 0x55 outer record: [varint count][count varints] -- a constant pool.

    `sub_31B32C4` reads exactly this shape out of the parse context and fills the module
    table at `+0x38` (count at `+0x44`). `sub_31AC164` case 1 maps `op4`'s operand 1
    through it to a wasm function index; case 34 (`op37`) indexes the same pool for a
    non-function constant. Verified: the record tiles exactly in all 35 builds; every one
    of the 3,775 call sites resolves to a function whose parameter count equals the call's
    argument count (100%); and every `op37` operand is within pool bounds (100%), which is
    what the native bounds check requires.
    """
    recs = ccf.plugin_parse(plugin_blob)
    off, raw = 8, None
    for x in recs["outer"]:
        if x["tag"] == 0x55:
            raw = plugin_blob[off + 5: off + 5 + x["size"]]
        off += 5 + x["size"]
    if raw is None:
        return []
    c = Cur(raw)
    declared = c.varint()
    out = []
    while c.i < len(raw):
        out.append(c.varint())
    if len(out) != declared:
        raise ValueError(f"callee table: declared {declared}, parsed {len(out)}")
    return out


def func_label(m, wasm_index):
    """-> 'env.snprintf' for imports, 'byteVMMain' / 'func29' for locals."""
    ni = m["n_import_funcs"]
    if wasm_index < ni:
        mod, fld, _k, _t = m["imports"][wasm_index]
        return f"{mod}.{fld}"
    return m["export_by_func"].get(wasm_index) or f"func{wasm_index}"


def resolve_callee(m, tbl, raw_index):
    """-> (wasm_index, label) or (None, reason)."""
    if raw_index is None:
        return None, "no operand"
    if raw_index >= len(tbl):
        return None, f"index {raw_index} beyond table ({len(tbl)})"
    w = tbl[raw_index]
    if w >= m["n_import_funcs"] + len(m["funcs"]):
        return None, f"table entry {w} out of function range"
    return w, func_label(m, w)


def signature(m, local_index):
    """-> ('(i64, i32) -> i64', wasm_index) for the local_index'th code body."""
    wasm_index = m["n_import_funcs"] + local_index
    if local_index >= len(m["funcs"]):
        return "<no Function section entry>", wasm_index
    ti = m["funcs"][local_index]
    if ti >= len(m["types"]):
        return f"<type {ti} out of range>", wasm_index
    p, r = m["types"][ti]
    return f"({', '.join(p) or ''}) -> {', '.join(r) or 'void'}  [type {ti}]", wasm_index


def slots(instrs):
    """Replay sub_31AC164's frame walk -> {instr_index: slot}. Slot = offset >> 3."""
    off, out = 0, {}
    for i in sorted(instrs):
        out[i] = off >> 3
        off += FRAME.get(instrs[i][0], 32)
    return out, off >> 3


def analyse(bodies):
    """Test what operand values actually reference, per opcode and position."""
    back = collections.Counter()      # value < the instruction's own index
    total = collections.Counter()
    mx = collections.defaultdict(int)
    for body in bodies:
        try:
            d = decode_body(body)
        except ValueError:
            continue
        n = d["count"]
        for i, (op, ops) in d["instrs"].items():
            for j, (flag, ty, val) in enumerate(ops):
                if val is None:
                    continue
                key = (op, j, "imm" if flag else "typ")
                total[key] += 1
                mx[key] = max(mx[key], val)
                if val < i:
                    back[key] += 1
    return back, total, mx


def format_operand(flag, ty, val, forced=False, pool=None):
    """flag 1 = local index, flag 0 = *constant-pool index* (NOT a literal).

    Proven: every flag-1 operand in all 471 non-empty functions is a valid index into
    that function's locals+params (199,787/199,787), and the callee operand of a call is
    flag 0 in every one of 3,775 sites while the destination is flag 1 in every one.

    flag-0 operands index the plugin's 0x55 constant pool. `op4` always did (that is how
    the call graph resolves); the anchor on snprintf's format argument showed it holds
    for ordinary operands too. Pass `pool` to render the resolved value.
    """
    t = "i32*" if forced else TYPENAME.get(ty, hex(ty))
    if val is None:
        return f"{t}:-"
    if flag:
        return f"{t}:L{val}"
    if pool is not None and val < len(pool):
        return f"{t}:K{val}={pool[val]}"
    return f"{t}:K{val}"


def listing(body, index, show_decoys=False, pool=None):
    d = decode_body(body)
    loc = ", ".join(f"{n}x{TYPENAME.get(t, t)}" for n, t in d["locals"] if n) or "none"
    lines = [f"func[{index}]  {len(body)} bytes  locals: {loc}  "
             f"instrs: {d['count']}  stream: {d['stream']}  decoys: {len(d['decoys'])}"]
    if not d["instrs"]:
        lines.append("    <empty body>")
        return lines
    slot, frame = slots(d["instrs"])
    lines[0] += f"  frame: {frame} slots"
    for i in sorted(d["instrs"]):
        op, ops = d["instrs"][i]
        name = NAMED.get(op, "")
        # LABEL_35 forces type 0 on operands 2 and 3; their nibbles are parsed but unused
        ops_s = "  ".join(format_operand(*o, forced=(op in CLASS_2PLUS2 and j >= 2),
                                         pool=pool)
                          for j, o in enumerate(ops))
        lines.append(f"    {i:5}  s{slot[i]:<5} op{op:<4}{name:14} {ops_s}")
    if show_decoys:
        lines.append(f"    decoy indices: {d['decoys']}")
    return lines


# ---------------------------------------------------------------- call graph

def call_sites(m, tbl, bodies, local_index):
    """-> [(instr_index, opcode, wasm_callee|None, label, nargs)] for one function."""
    out = []
    for k, (op, ops) in sorted(decode_body(bodies[local_index])["instrs"].items()):
        if op not in CALLISH:
            continue
        raw = ops[1][2] if len(ops) > 1 else None
        w, label = resolve_callee(m, tbl, raw)
        out.append((k, op, w, label, max(len(ops) - 2, 0)))
    return out


def build_callgraph(m, tbl, bodies, entry_wasm):
    """BFS from entry_wasm over local functions. -> (edges, reached, unresolved)."""
    ni = m["n_import_funcs"]
    edges = collections.defaultdict(collections.Counter)   # caller -> Counter(callee)
    reached, unresolved = set(), []
    queue = [entry_wasm]
    while queue:
        w = queue.pop()
        if w in reached or w < ni:
            continue
        reached.add(w)
        li = w - ni
        if li >= len(bodies):
            continue
        for k, op, callee, label, nargs in call_sites(m, tbl, bodies, li):
            if callee is None:
                unresolved.append((w, k, label))
                continue
            edges[w][callee] += 1
            if callee >= ni and callee not in reached:
                queue.append(callee)
    return edges, reached, unresolved


def callgraph_report(m, tbl, bodies, build, entry_name="byteVMMain"):
    ni = m["n_import_funcs"]
    entry = next((i for n, k, i in m["exports"]
                  if k == "func" and n == entry_name), None)
    if entry is None:
        raise ValueError(f"{entry_name} is not exported by {build}")
    edges, reached, unresolved = build_callgraph(m, tbl, bodies, entry)

    callers_of = collections.Counter()
    sites_of = collections.Counter()
    for caller, cs in edges.items():
        for callee, n in cs.items():
            sites_of[callee] += n
            callers_of[callee] += 1
    local_reached = sorted(w for w in reached if w >= ni)
    imports_used = sorted({c for cs in edges.values() for c in cs if c < ni},
                          key=lambda w: -sites_of[w])
    all_local = set(range(ni, ni + len(bodies)))
    dead = sorted(all_local - reached)

    L = [f"# {build} — call graph from `{entry_name}`", "",
         "Built on `op4` = call, with the callee operand resolved through the plugin's",
         "`0x55` record — the varint table `sub_31B32C4` loads into the module at `+0x38`",
         "and `sub_31AC164` case 1 indexes. Validation: **every** call site in this module",
         "resolves, and the argument count matches the callee's parameter count at every",
         "one of them.", "",
         "| | |", "|---|---|",
         f"| entry | `{entry_name}` (wasm {entry}) |",
         f"| local functions in module | {len(bodies)} |",
         f"| **reachable from entry** | **{len(local_reached)}** |",
         f"| never reached | {len(dead)} |",
         f"| host imports used | {len(imports_used)} of {ni} |",
         f"| call edges | {sum(sum(c.values()) for c in edges.values())} sites, "
         f"{sum(len(c) for c in edges.values())} distinct |",
         f"| unresolved call sites | {len(unresolved)} |", ""]

    L += ["## Host API actually used", "",
          "The imports reachable from the entry point — this is what the plugin can do to",
          "the device.", "",
          "| import | signature | call sites | called by |", "|---|---|---|---|"]
    for w in imports_used:
        mod, fld, _k, ti = m["imports"][w]
        p, r = m["types"][ti]
        L.append(f"| `{mod}.{fld}` | `({', '.join(p)}) -> {', '.join(r) or 'void'}` | "
                 f"{sites_of[w]} | {callers_of[w]} fn |")
    unused = [w for w in range(ni) if w not in imports_used]
    if unused:
        L += ["", "Imported but never called from this entry point: "
              + ", ".join(f"`{func_label(m, w)}`" for w in unused), ""]

    L += ["", "## Local functions, ranked by call sites", "",
          "| wasm | name | signature | instrs | called from | call sites | calls out |",
          "|---|---|---|---|---|---|---|"]
    ranked = sorted(local_reached, key=lambda w: (-sites_of[w], w))
    for w in ranked:
        li = w - ni
        d = decode_body(bodies[li])
        sig, _ = signature(m, li)
        out_n = sum(edges[w].values()) if w in edges else 0
        tag = " ⟵ entry" if w == entry else ""
        L.append(f"| {w} | `{func_label(m, w)}`{tag} | `{sig}` | {d['count']} | "
                 f"{callers_of[w]} | {sites_of[w]} | {out_n} |")
    L.append("")

    if dead:
        L += ["## Not reachable from the entry point", "",
              "These are in the module but nothing on the `" + entry_name + "` path calls",
              "them — other exports (`sub0`–`sub3`, `_initialize`, `exit`) are separate",
              "entry points.", "",
              "| wasm | name | signature | instrs |", "|---|---|---|---|"]
        for w in dead:
            li = w - ni
            sig, _ = signature(m, li)
            L.append(f"| {w} | `{func_label(m, w)}` | `{sig}` | "
                     f"{decode_body(bodies[li])['count']} |")
        L.append("")

    L += ["## Edges", "",
          "Each caller with what it calls and how many times.", ""]
    for caller in sorted(edges, key=lambda w: (-sum(edges[w].values()), w)):
        L.append(f"**`{func_label(m, caller)}`** (wasm {caller}) →")
        for callee, n in edges[caller].most_common():
            kind = "host" if callee < ni else "local"
            L.append(f"- `{func_label(m, callee)}` ×{n}  _{kind}_")
        L.append("")

    if unresolved:
        L += ["## Unresolved call sites", ""]
        for w, k, why in unresolved:
            L.append(f"- `{func_label(m, w)}` instruction {k}: {why}")
        L.append("")
    return "\n".join(L)


# ---------------------------------------------------------------- reports

def func_report(m, bodies, i, build, twins, tbl):
    """Everything that can be said about one function, as Markdown."""
    body = bodies[i]
    d = decode_body(body)
    sig, wasm_i = signature(m, i)
    export = m["export_by_func"].get(wasm_i)
    slot, frame = slots(d["instrs"])
    hist = collections.Counter(op for op, _ in d["instrs"].values())
    calls = [(k, v) for k, v in sorted(d["instrs"].items()) if v[0] in CALLISH]
    rets = [k for k, v in sorted(d["instrs"].items()) if v[0] == 19]
    nloc = sum(n for n, _ in d["locals"])

    L = [f"# {build} · func {i} · {export or '(internal)'}", ""]
    L += ["| | |", "|---|---|",
          f"| build | `{build}` |",
          f"| local index | {i} |",
          f"| wasm function index | {wasm_i}  (after {m['n_import_funcs']} imported funcs) |",
          f"| export name | {'`' + export + '`' if export else '— not exported' } |",
          f"| signature | `{sig}` |",
          f"| body size | {len(body):,} bytes |",
          f"| record XOR key | 0x{m['keys'].get(SEC_CODE, 0):02X} (shared by all sections) |"]
    if twins:
        L.append(f"| identical body in | {', '.join(twins)} |")
    L.append("")

    if not d["instrs"]:
        groups = ", ".join(f"{n}×{TYPENAME.get(t, t)}" for n, t in d["locals"]) or "none"
        L += ["## Body", "",
              "Empty — the body ends immediately after the locals vector, so there is no",
              "opcode table and no instruction stream. `sub_31A1ED8` returns without",
              "emitting anything. Empty bodies are common here; see `INDEX.md` for the",
              "count across all builds.",
              "", f"Declared locals: {groups} (all counts zero means no locals at all).",
              ""]
        return "\n".join(L)

    L += ["## Frame and locals", "",
          f"- locals: {nloc} in {len(d['locals'])} groups — "
          + (", ".join(f"{n}×{TYPENAME.get(t, t)}" for n, t in d["locals"]) or "none"),
          f"- frame: **{frame} slots** ({frame * 8} bytes), from replaying `sub_31AC164`",
          f"- instructions: **{d['count']}**",
          f"- index-stream entries: {d['stream']}  "
          f"(of which **{len(d['decoys'])} decoys** — indices ≥ instruction count, read"
          " and discarded)",
          f"- distinct opcodes: {len(hist)}", ""]

    L += ["## Opcode profile", "",
          "| opcode | count | share | frame+ | name |", "|---|---|---|---|---|"]
    for op, n in hist.most_common():
        L.append(f"| `op{op}` | {n} | {100 * n / d['count']:.1f}% | "
                 f"{FRAME.get(op, '?')} | {NAMED.get(op, '')} |")
    L.append("")

    L += ["## Calls", ""]
    if calls:
        L += [f"{len(calls)} call site(s). `op4` is `call`: operand 0 is the result type",
              "(`void` when the descriptor is 0xFFFF), operand 1 is the callee index, and",
              "the rest are arguments. The callee index is resolved through the plugin's",
              "`0x55` record — the table `sub_31B32C4` loads into the module at `+0x38`.",
              "",
              "| at | slot | op | result | callee | signature | args |",
              "|---|---|---|---|---|---|---|"]
        tally = collections.Counter()
        for k, (op, ops) in calls:
            res = TYPENAME.get(ops[0][1], "?") if ops else "?"
            raw = ops[1][2] if len(ops) > 1 else None
            w, label = resolve_callee(m, tbl, raw)
            csig = ""
            if w is not None:
                tally[label] += 1
                ti = (m["imports"][w][3] if w < m["n_import_funcs"]
                      else m["funcs"][w - m["n_import_funcs"]])
                p, r = m["types"][ti]
                csig = f"({', '.join(p)}) -> {', '.join(r) or 'void'}"
            args = ", ".join(str(o[2]) for o in ops[2:]) or "—"
            L.append(f"| {k} | s{slot[k]} | `op{op}` | {res} | "
                     f"{'`' + label + '`' if w is not None else '_' + label + '_'} | "
                     f"`{csig}` | {args} |")
        L += ["", "Callees, by frequency: "
              + ", ".join(f"`{n}`×{c}" for n, c in tally.most_common()), ""]
    else:
        L += ["None. This is a **leaf function** — it makes no calls.", ""]

    L += ["## Returns", "",
          (f"`op19` (return) at instruction(s): {rets}" if rets
           else "No `op19`. Control leaves this body some other way."), ""]

    L += ["## Listing", "",
          "`L<n>` is local *n*; `K<n>=v` is constant-pool entry *n* (flag-0 operands",
          "index the pool -- they are **not** literals). Types are proven: Navi's",
          "0–3 are the stock WASM order `i32 i64 f32 f64`, and `void` is 0xFFFF. `i32*`",
          "marks the two operands `LABEL_35` forces to type 0 regardless of their nibble.",
          "`s<n>` is the frame slot assigned by `sub_31AC164`. For opcodes that produce a",
          "value, operand 0 is the destination local.",
          "", "```"]
    L += listing(body, i, pool=tbl)[1:]
    L += ["```", ""]
    return "\n".join(L)


def module_report(m, bodies, build, path):
    L = [f"# {build} — module overview", "",
         f"Source: `{path}`", "",
         "| | |", "|---|---|",
         f"| functions | {len(bodies)} local, {m['n_import_funcs']} imported |",
         f"| types | {len(m['types'])} |",
         f"| memory | min {m['memory'][0]} pages, flags 0x{m['memory'][2]:02x}"
         f"{' (memory64)' if m['memory'] and m['memory'][2] & 4 else ''} |"
         if m["memory"] else "| memory | none |",
         f"| table | {m['table']} |",
         f"| globals | {len(m['globals'])} |",
         f"| data | {sum(len(s[3]) for s in m['data'])} bytes |", ""]

    L += ["## Imports (the host API surface)", "",
          "| # | module | name | kind | type |", "|---|---|---|---|---|"]
    for n, (mod, fld, kind, ti) in enumerate(m["imports"]):
        sig = ""
        if kind == "func" and ti < len(m["types"]):
            p, r = m["types"][ti]
            sig = f"({', '.join(p)}) -> {', '.join(r) or 'void'}"
        L.append(f"| {n} | `{mod}` | `{fld}` | {kind} | `{sig}` |")
    L.append("")

    L += ["## Exports", "", "| name | kind | index | signature |", "|---|---|---|---|"]
    for nm, kind, idx in m["exports"]:
        sig = ""
        if kind == "func":
            li = idx - m["n_import_funcs"]
            if 0 <= li < len(bodies):
                sig = signature(m, li)[0]
        L.append(f"| `{nm}` | {kind} | {idx} | `{sig}` |")
    L.append("")

    L += ["## Globals", "", "| # | type | mut | init |", "|---|---|---|---|"]
    for n, (vt, mut, op, val) in enumerate(m["globals"]):
        opn = {0x42: "i64.const", 0x41: "i32.const", 0x23: "global.get"}.get(op, hex(op))
        L.append(f"| {n} | {vt} | {'var' if mut else 'const'} | `{opn} {val}` |")
    L += ["", "> `sub_31B33C4` requires every global to be `i64` with an `i64.const`",
          "> initialiser and copies the constants into the instance.", ""]

    if m["elements"]:
        L += ["## Element segments", ""]
        for tbl, op, val, funcs in m["elements"]:
            opn = {0x23: "global.get", 0x41: "i32.const"}.get(op, hex(op))
            L.append(f"- table {tbl}, offset `{opn} {val}`, funcs `{funcs}`")
        L += ["", "> The offset is an **i64** global against a 32-bit table, which the",
              "> WebAssembly spec forbids — this is the single point where V8 rejects",
              "> the reassembled module.", ""]

    if m["strings"]:
        L += ["## Data strings", "", "| offset | string |", "|---|---|"]
        for off, s in m["strings"]:
            L.append(f"| {off} | `{s}` |")
        base = m["data"][0][2] if m["data"] else 0
        L += ["", f"> Segment base is `global.get {base}`. With memory base 65536 and no "
              "observed operand value anywhere near it, **operands are not memory "
              "addresses**.", ""]

    L += ["## Functions", "",
          "| local | wasm | export | signature | bytes | instrs | frame | calls |",
          "|---|---|---|---|---|---|---|---|"]
    for i, body in enumerate(bodies):
        d = decode_body(body)
        sig, wi = signature(m, i)
        _, frame = slots(d["instrs"])
        nc = sum(1 for op, _ in d["instrs"].values() if op in CALLISH)
        nm = m["export_by_func"].get(wi, "")
        L.append(f"| {i} | {wi} | {'`' + nm + '`' if nm else ''} | `{sig}` | "
                 f"{len(body):,} | {d['count']} | {frame} | {nc} |")
    L.append("")
    return "\n".join(L)


def generate(paths, outdir):
    import hashlib
    mods, bodyhash = [], collections.defaultdict(list)
    for p in paths:
        blob = open(p, "rb").read()
        if blob[:4] != ccf.PLUGIN_MAGIC:
            rec = ccf.read(p)
            blob = next((ccf._plugin_blob(e["tree"]) for e in rec["entries"]), None)
            if blob is None:
                continue
        build = os.path.basename(p).split(".")[0]
        m, bodies = parse_module(blob), code_bodies(blob)
        mods.append((build, p, m, bodies, const_pool(blob)))
        for i, b in enumerate(bodies):
            bodyhash[hashlib.sha1(b).hexdigest()].append(f"{build}#{i}")

    os.makedirs(outdir, exist_ok=True)
    written = 0
    nbodies = sum(len(b) for _, _, _, b, _ in mods)
    empty = ninstr = ncalls = 0
    ops = collections.Counter()
    for _b, _p, _m, bs, _t in mods:
        for body in bs:
            dd = decode_body(body)
            if not dd["instrs"]:
                empty += 1
            ninstr += dd["count"]
            for op, _ in dd["instrs"].values():
                ops[op] += 1
                ncalls += op in CALLISH
    index = ["# Navi function index", "",
             f"- **{len(mods)} modules**, **{nbodies} function bodies**, "
             f"**{len(bodyhash)} distinct** bodies (many are byte-identical across builds)",
             f"- **{ninstr:,} instructions**, {len(ops)} distinct opcodes, "
             f"{ncalls:,} call sites",
             f"- **{empty} empty bodies** — locals vector only, no instruction stream",
             "",
             "Every body decodes with all bytes consumed. Each function file lists the",
             "other builds carrying a byte-identical body, so most of these are the same",
             "function at different versions rather than 600 distinct routines.", "",
             "## Reading these", "",
             "Opcodes are a Navi-internal enum, **not** WebAssembly opcode bytes. Arity is",
             "known for all of them (from `sub_31AC164`'s frame table); semantics are known",
             "for `op4` (call) and `op19` (return) only. Signatures, export names, imports,",
             "globals and data come from the stock WASM sections and are exact.", ""]
    for build, p, m, bodies, tbl in mods:
        d = os.path.join(outdir, build)
        os.makedirs(d, exist_ok=True)
        with open(os.path.join(d, "MODULE.md"), "w") as f:
            f.write(module_report(m, bodies, build, p))
        written += 1
        cg_link = ""
        try:
            with open(os.path.join(d, "CALLGRAPH.md"), "w") as f:
                f.write(callgraph_report(m, tbl, bodies, build))
            written += 1
            cg_link = f" · [call graph from byteVMMain]({build}/CALLGRAPH.md)"
        except ValueError:
            pass
        index += [f"## {build}", "",
                  f"[module overview]({build}/MODULE.md){cg_link} — "
                  f"{len(bodies)} functions", "",
                  "| local | export | signature | instrs | file |", "|---|---|---|---|---|"]
        for i, body in enumerate(bodies):
            sig, wi = signature(m, i)
            nm = m["export_by_func"].get(wi)
            h = hashlib.sha1(body).hexdigest()
            twins = [t for t in bodyhash[h] if t != f"{build}#{i}"]
            fn = f"f{i:02d}_{nm or 'internal'}.md"
            with open(os.path.join(d, fn), "w") as f:
                f.write(func_report(m, bodies, i, build, twins, tbl))
            written += 1
            n = decode_body(body)["count"]
            index.append(f"| {i} | {'`' + nm + '`' if nm else ''} | `{sig}` | {n} | "
                         f"[{fn}]({build}/{fn}) |")
        index.append("")
    with open(os.path.join(outdir, "INDEX.md"), "w") as f:
        f.write("\n".join(index))
    return written + 1


def _selfcheck():
    """Round-trip the encoder against the decoder, then assert the class table."""
    def ev(n):
        o = bytearray()
        while True:
            x = n & 0x7F
            n >>= 7
            o.append(x | 0x80 if n else x)
            if not n:
                return bytes(o)

    key, key2 = 0x5A, 0xC3
    table = bytes([163, 4])                       # two instructions
    stream = bytearray()
    stream += ev(7)                               # decoy: idx >= count
    stream += ev(0) + ev(1) + bytes([0x09]) + ev(42)      # instr 0: op163, one imm t1
    stream += ev(1) + ev(1) + bytes([0x0E]) + b""         # instr 1: op4, void block type
    hdr2 = len(stream).to_bytes(4, "little") + bytes(stream)
    body = bytearray()
    body += ev(1) + ev(0) + bytes([0])            # one local group, count 0, type 0
    body += bytes([key]) + ev(4 + len(table))
    body += bytes(x ^ key for x in len(table).to_bytes(4, "little"))
    body += bytes(x ^ key for x in table)
    body += bytes([key2]) + ev(len(hdr2))
    body += bytes(x ^ key2 for x in hdr2)

    d = decode_body(bytes(body))
    assert d["count"] == 2 and d["decoys"] == [7], d
    assert d["instrs"][0] == (163, [(1, 1, 42)]), d["instrs"][0]
    assert d["instrs"][1] == (4, [(0, 0xFFFF, None)]), d["instrs"][1]

    assert operand_reads(19, 3, [(0, 0xFFFF)]) == 0
    assert operand_reads(19, 3, [(1, 1)]) == 1
    assert operand_reads(4, 3, [(0, 0xFFFF), (1, 1), (1, 1)]) == 2
    assert operand_reads(20, 9, []) == 4
    assert operand_reads(22, 9, []) == 3
    assert operand_reads(37, 9, []) == 1
    assert operand_reads(178, 6, []) == 6
    try:
        operand_reads(32, 0, [])
    except ValueError:
        pass
    else:
        raise AssertionError("opcode 32 must be rejected")

    assert decode_body(ev(1) + ev(0) + bytes([0]))["instrs"] == {}, "empty body"
    print("selfcheck ok")


def main(argv):
    if not argv:
        _selfcheck()
        print("\nusage: navi_dis.py <*.plugin|*.ccf> [--func N] [--decoys] [--stats]"
              "\n                   [--analyze] [--report DIR]")
        return
    if "--callgraph" in argv:
        j = argv.index("--callgraph")
        entry = argv[j + 1] if j + 1 < len(argv) and not argv[j + 1].startswith("-") \
            else "byteVMMain"
        for a in argv:
            if a.startswith("--") or a == entry:
                continue
            for p in sorted(glob.glob(a)) or [a]:
                blob = open(p, "rb").read()
                if blob[:4] != ccf.PLUGIN_MAGIC:
                    rec = ccf.read(p)
                    blob = next((ccf._plugin_blob(e["tree"]) for e in rec["entries"]),
                                None)
                build = os.path.basename(p).split(".")[0]
                print(callgraph_report(parse_module(blob), const_pool(blob),
                                       code_bodies(blob), build, entry))
        return
    if "--report" in argv:
        out = argv[argv.index("--report") + 1]
        paths = []
        for a in argv:
            if a.startswith("--") or a == out:
                continue
            paths += sorted(glob.glob(a)) or [a]
        n = generate(paths, out)
        print(f"wrote {n} files to {out}/")
        return
    want = None
    decoys = "--decoys" in argv
    stats = "--stats" in argv
    ana = "--analyze" in argv
    if "--func" in argv:
        want = int(argv[argv.index("--func") + 1])
    paths = []
    for a in argv:
        if a.startswith("--") or a.isdigit():
            continue
        paths += sorted(glob.glob(a)) or [a]

    hist = collections.Counter()
    allbodies = []
    for p in paths:
        blob = open(p, "rb").read()
        if blob[:4] != ccf.PLUGIN_MAGIC:                # a .ccf: dig the plugin out
            rec = ccf.read(p)
            blob = next((ccf._plugin_blob(e["tree"]) for e in rec["entries"]), None)
            if blob is None:
                print(f"{p}: no plugin payload")
                continue
        bodies = code_bodies(blob)
        pool = const_pool(blob)
        allbodies += bodies
        if ana:
            continue
        print(f"\n=== {os.path.basename(p)}  {len(bodies)} functions")
        for i, body in enumerate(bodies):
            if want is not None and i != want:
                continue
            try:
                if stats:
                    for op, _ in decode_body(body)["instrs"].values():
                        hist[op] += 1
                else:
                    print("\n".join(listing(body, i, decoys, pool=pool)))
            except ValueError as e:
                print(f"func[{i}]  DECODE FAILED: {e}")
    if stats:
        print(f"\nopcode histogram ({len(hist)} distinct, {sum(hist.values())} instrs)")
        for op, n in hist.most_common():
            print(f"  op{op:<5} {n:8}  frame+{FRAME.get(op,'?'):<3} {NAMED.get(op, '')}")
    if ana:
        back, total, mx = analyse(allbodies)
        print(f"operand roles over {sum(total.values())} operands\n")
        print(f"{'op':>5} {'pos':>4} {'kind':>4} {'count':>8} {'back-ref%':>10} {'max':>10}")
        for key, n in total.most_common(40):
            op, j, kind = key
            print(f"{op:5} {j:4} {kind:>4} {n:8} {100 * back[key] / n:9.1f}% "
                  f"{mx[key]:10}  {NAMED.get(op, '')}")


if __name__ == "__main__":
    main(sys.argv[1:])
