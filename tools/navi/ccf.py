#!/usr/bin/env python3
"""Navi .ccf container reader.

Layout and transform verified against MLBB 2.1.88 (arm64) decompilation:

  sub_31402BC   span guard          requires size >= 24
  sub_3140FF0   entry table         reads u32 @0x08 (offset, !=0, 4-aligned)
                                    reads u32 @0x0C (count), stride 24
  sub_313A3EC   entry selector      matches u16 @entry+0x04 against a "kind"
  sub_313D8F4   data view           u32 @entry+0x08 offset, u32 @entry+0x0C length,
                                    bounds-checked as off+len <= filesize
  sub_2FEDD38   entry-data decoder  8-byte obfuscated header + chained-XOR body

File layout
  0x00 u32  magic 0xDEAD0CCF        never read by the native reader
  0x04 u32  version                 never read by the native reader (1 or 2 observed)
  0x08 u32  entry-table offset      = 24
  0x0C u32  entry count
  0x10 8 bytes reserved, zero
  entry[i] at table_offset + 24*i:
       +0x00 u32  unread (0 in every sample)
       +0x04 u16  kind               6 = plugin package, 10 = Navi config
       +0x08 u32  data offset
       +0x0C u32  data length        authoritative; file may hold up to 3 pad bytes
       +0x10 u32  unread (4)
       +0x14 u32  unread (4)

Entry-data transform, straight from sub_2FEDD38 (this is obfuscation, not encryption --
there is no key schedule and no secret beyond a 4-byte constant):

  seed = src[-1]
  header (h bytes, only when h > 0):
      hdr[i] = src[i] ^ src[i+h] ^ HDR_KEY[i&3]      HDR_KEY = AB BC CD DE
      hdr must decode to magic 0xDEADBEEF + version 1
  body (chained XOR over src[h:]):
      out[0] = seed ^ src[h]
      out[1] = out[0] ^ src[h+1]
      out[i] = src[h+i-1] ^ src[h+i]                 for i >= 2

The seed folds into the first two bytes only. Ignoring it still yields readable output
from byte 2 onward, which is why a naive running XOR looks almost right.

Decoded body is a protobuf message. kind 6 carries a deflate ZIP; kind 10 carries a
device-integrity path list.
"""
import glob
import html
import io
import os
import re
import struct
import sys
import zipfile

HDR_KEY = bytes.fromhex("abbccdde")
INNER_MAGIC = 0xDEADBEEF
KIND_NAMES = {6: "plugin package", 10: "Navi config"}
PLUGIN_MAGIC = b"\x00\x90\x67\x37"
PLUGIN_INNER_MAGIC = b"\x00\x67\xf9\xf5"


# ---------------------------------------------------------------- container

def entries(buf):
    """-> [(kind, data_offset, data_length)], mirroring sub_3140FF0 + sub_313D8F4."""
    if len(buf) < 24:
        raise ValueError("shorter than 24 bytes; sub_31402BC rejects this")
    off, count = struct.unpack_from("<II", buf, 8)
    if off == 0:
        return []
    if off & 3:
        raise ValueError(f"entry-table offset {off} is not 4-byte aligned")
    if len(buf) < off + 24 * count:
        raise ValueError("entry table runs past end of file")
    out = []
    for i in range(count):
        e = off + 24 * i
        kind, doff, dlen = struct.unpack_from("<H2xII", buf, e + 4)
        if doff + dlen > len(buf):
            raise ValueError(f"entry {i} data runs past end of file")
        out.append((kind, doff, dlen))
    return out


def decode(src, hdr_len):
    """-> (header_bytes, body_bytes). Exact port of sub_2FEDD38."""
    if hdr_len and len(src) < 2 * hdr_len:
        raise ValueError("too short for a header")
    hdr = bytes(src[i] ^ src[i + hdr_len] ^ HDR_KEY[i & 3] for i in range(hdr_len))
    n = len(src) - hdr_len
    if n <= 0:
        return hdr, b""
    out = bytearray(n)
    out[0] = src[-1] ^ src[hdr_len]
    for i in range(n - 1, 1, -1):
        out[i] = src[hdr_len + i - 1] ^ src[hdr_len + i]
    if n > 1:
        out[1] = out[0] ^ src[hdr_len + 1]
    return hdr, bytes(out)


def decode_auto(src):
    """-> (hdr_len, header_or_None, body). Prefers the 8-byte header when it validates."""
    try:
        hdr, body = decode(src, 8)
        magic, ver = struct.unpack_from("<II", hdr)
        if magic == INNER_MAGIC and ver == 1:
            return 8, hdr, body
    except (ValueError, struct.error):
        pass
    return 0, None, decode(src, 0)[1]


# ---------------------------------------------------------------- protobuf

def _varint(b, i):
    v = s = 0
    while True:
        x = b[i]
        i += 1
        v |= (x & 0x7F) << s
        if not x & 0x80:
            return v, i
        s += 7


def _printable(data):
    if not data:
        return None
    try:
        s = data.decode()
    except UnicodeDecodeError:
        return None
    return s if all(32 <= ord(c) < 127 for c in s) else None


def pb_parse(buf, depth=0):
    """Best-effort protobuf walk -> list of nodes. Never raises on junk; stops instead."""
    out = []
    i = 0
    while i < len(buf):
        try:
            key, i = _varint(buf, i)
            fld, wt = key >> 3, key & 7
            if fld == 0:
                break
            if wt == 0:
                v, i = _varint(buf, i)
                out.append({"f": fld, "t": "varint", "v": v})
            elif wt == 2:
                ln, i = _varint(buf, i)
                data, i = buf[i:i + ln], i + ln
                if len(data) != ln:
                    break
                s = _printable(data)
                if s is not None:
                    out.append({"f": fld, "t": "str", "v": s})
                elif data[:2] == b"PK":
                    out.append({"f": fld, "t": "zip", "v": data})
                else:
                    kids = pb_parse(data, depth + 1) if depth < 8 else []
                    if kids:
                        out.append({"f": fld, "t": "msg", "v": kids, "raw": data})
                    else:
                        out.append({"f": fld, "t": "bytes", "v": data})
            elif wt == 5:
                out.append({"f": fld, "t": "f32", "v": struct.unpack_from("<I", buf, i)[0]})
                i += 4
            elif wt == 1:
                out.append({"f": fld, "t": "f64", "v": struct.unpack_from("<Q", buf, i)[0]})
                i += 8
            else:
                break
        except (IndexError, struct.error):
            break
    return out


def pb_text(nodes, depth=0):
    pad = "  " * depth
    lines = []
    for n in nodes:
        f, t, v = n["f"], n["t"], n["v"]
        if t == "msg":
            lines.append(f"{pad}{f} {{")
            lines += pb_text(v, depth + 1)
            lines.append(f"{pad}}}")
        elif t == "zip":
            lines.append(f"{pad}{f}: <zip {len(v)} bytes>")
            for name, size, comp in zip_entries(v):
                lines.append(f"{pad}    {name}  {size} -> {comp}")
        elif t == "bytes":
            lines.append(f"{pad}{f}: <{len(v)} bytes> {v[:24].hex()}")
        elif t == "str":
            lines.append(f"{pad}{f}: {v!r}")
        else:
            lines.append(f"{pad}{f}: {v}")
    return lines


def zip_entries(blob):
    try:
        with zipfile.ZipFile(io.BytesIO(blob)) as z:
            return [(i.filename, i.file_size, i.compress_size) for i in z.infolist()]
    except zipfile.BadZipFile:
        return []


# ---------------------------------------------------------------- plugin package

def _plugin_blob(nodes):
    """Return voice_plugin.plugin from a decoded PBC protobuf, if present."""
    for n in nodes:
        if n["t"] == "zip":
            try:
                with zipfile.ZipFile(io.BytesIO(n["v"])) as z:
                    return z.read("voice_plugin.plugin")
            except (KeyError, zipfile.BadZipFile):
                pass
        elif n["t"] == "msg":
            found = _plugin_blob(n["v"])
            if found is not None:
                return found
    return None


def plugin_parse(blob):
    """Read the non-executing Navi plugin container and its XOR-decoded records."""
    rec = {"size": len(blob), "outer": [], "records": [], "error": None}
    if len(blob) < 8 or blob[:4] != PLUGIN_MAGIC:
        rec["error"] = "not a Navi plugin container"
        return rec
    rec["format_word"] = struct.unpack_from("<I", blob, 4)[0]
    pos = 8
    inner = None
    try:
        while pos < len(blob):
            if pos + 5 > len(blob):
                raise ValueError("truncated outer record")
            tag = blob[pos]
            size = struct.unpack_from("<I", blob, pos + 1)[0]
            start, pos = pos + 5, pos + 5 + size
            if pos > len(blob):
                raise ValueError("outer record runs past end")
            rec["outer"].append({"tag": tag, "size": size})
            if tag == 65:
                inner = blob[start:pos]
        if inner is None or len(inner) < 8 or inner[:4] != PLUGIN_INNER_MAGIC:
            raise ValueError("missing inner program stream")
        rec["inner_version"] = struct.unpack_from("<I", inner, 4)[0]
        pos = 8
        while pos < len(inner):
            if pos + 2 > len(inner):
                raise ValueError("truncated inner record")
            typ, key = inner[pos], inner[pos + 1]
            size, start = _varint(inner, pos + 2)
            pos = start + size
            if pos > len(inner):
                raise ValueError("inner record runs past end")
            rec["records"].append({
                "type": typ, "key": key, "size": size,
                "data": bytes(b ^ key for b in inner[start:pos]),
            })
    except (IndexError, ValueError, struct.error) as ex:
        rec["error"] = str(ex)
    return rec


def plugin_text(rec):
    if rec["error"]:
        return f"plugin parse error: {rec['error']}"
    outer = ", ".join(f"0x{x['tag']:02X}:{x['size']}" for x in rec["outer"])
    lines = [f"outer records: {outer}",
             f"inner stream: v{rec['inner_version']} · {len(rec['records'])} records"]
    for i, x in enumerate(rec["records"]):
        sid = WASM_SECTION.get(x["type"])
        tag = f"wasm {sid} {WASM_NAMES[sid]}" if sid else "unknown"
        lines.append(f"  {i:02}: type {x['type']:2} -> {tag:16} · xor 0x{x['key']:02X}"
                     f" · {x['size']:,} bytes")
    return "\n".join(lines)


# ---------------------------------------------------------------- wasm

# Inner record type -> WebAssembly section id. Derived by reading each body against the
# WASM binary spec; every mapping below is confirmed by content across 35 builds.
WASM_SECTION = {11: 1, 10: 2, 16: 3, 9: 4, 8: 5, 7: 6, 6: 7, 4: 9, 3: 10, 2: 11}
WASM_NAMES = {1: "Type", 2: "Import", 3: "Function", 4: "Table", 5: "Memory",
              6: "Global", 7: "Export", 8: "Start", 9: "Element", 10: "Code", 11: "Data"}
WASM_KIND = ["func", "table", "memory", "global"]

# Navi's Code record is not stock WASM.  These rules are the direct behaviour of
# sub_31A1D90, sub_31A1ED8, sub_31A13D4 and sub_31A11A0.
_TYPE_TAB = {0: 0, 1: 1, 2: 2, 3: 3, 7: 0xFFFF}
_OP_2PLUS2 = {20, 55, 59, 78, 110, 122, 126, 152, 158, 234}


class _CodeCursor:
    def __init__(self, data, pos=0, end=None):
        self.data, self.pos, self.end = data, pos, len(data) if end is None else end

    def u8(self):
        if self.pos >= self.end:
            raise ValueError("truncated byte")
        value = self.data[self.pos]
        self.pos += 1
        return value

    def varint(self):
        value = shift = 0
        while True:
            byte = self.u8()
            value |= (byte & 0x7F) << shift
            if not byte & 0x80:
                return value
            shift += 7
            if shift > 35:
                raise ValueError("overlong varint")


def _decode_body(body):
    """Decode one Navi Code body into its locals and lowered instruction records."""
    c = _CodeCursor(body)
    locals_ = [(c.varint(), c.u8()) for _ in range(c.varint())]
    if c.pos == len(body):
        return {"locals": locals_, "instructions": {}, "count": 0, "stream_count": 0,
                "seen": 0, "skipped": 0}

    key = c.u8()
    c.varint()  # metadata span consumed by sub_31A1D90
    if c.pos + 4 > len(body):
        raise ValueError("truncated opcode count")
    count = int.from_bytes(bytes(x ^ key for x in body[c.pos:c.pos + 4]), "little")
    c.pos += 4
    if c.pos + count > len(body):
        raise ValueError("truncated opcode table")
    table = bytes(x ^ key for x in body[c.pos:c.pos + count])
    c.pos += count

    key2 = c.u8()
    span = c.varint()
    start = c.pos
    if start + span > len(body) or span < 4:
        raise ValueError("truncated index stream")
    decoded = bytearray(body)
    for i in range(start, start + span):
        decoded[i] ^= key2
    c.data = bytes(decoded)
    stream_count = int.from_bytes(c.data[start:start + 4], "little")
    c.pos = start + 4

    instructions, seen, skipped = {}, 0, 0
    while c.pos < len(body):
        index = c.varint()
        seen += 1
        if index >= count:
            skipped += 1
            continue
        n_desc = c.varint()
        descriptors = []
        for i in range(n_desc):
            if not i % 2:
                packed = c.u8()
            nibble = packed & 0xF if not i % 2 else packed >> 4
            selector = ((nibble >> 1 & 1) << 2) | ((nibble >> 2 & 1) << 1) | (nibble >> 3 & 1)
            if selector not in _TYPE_TAB:
                raise ValueError(f"invalid operand nibble 0x{nibble:x}")
            descriptors.append((bool(nibble & 1), _TYPE_TAB[selector]))
        opcode = table[index]
        if opcode == 32:
            raise ValueError("opcode 32 is rejected")
        if opcode in (4, 56):
            reads = (0 if descriptors and descriptors[0][1] == 0xFFFF else 1) + max(n_desc - 1, 0)
        elif opcode == 19:
            reads = 0 if descriptors and descriptors[0][1] == 0xFFFF else 1
        elif opcode in _OP_2PLUS2:
            reads = 4
        elif opcode == 22:
            reads = 3
        elif opcode == 37:
            reads = 1
        else:
            reads = n_desc
        values = [c.varint() for _ in range(reads)]
        if index in instructions:
            raise ValueError(f"duplicate instruction index {index}")
        instructions[index] = {"opcode": opcode, "descriptors": descriptors, "values": values}
    if len(instructions) != count:
        raise ValueError(f"decoded {len(instructions)} of {count} instruction slots")
    return {"locals": locals_, "instructions": instructions, "count": count,
            "stream_count": stream_count, "seen": seen, "skipped": skipped}


def decode_code_section(data):
    """Decode every size-framed function body in a Navi Code section."""
    c = _CodeCursor(data)
    functions = []
    for index in range(c.varint()):
        size = c.varint()
        end = c.pos + size
        if end > len(data):
            raise ValueError(f"function {index} runs past Code section")
        functions.append(_decode_body(data[c.pos:end]))
        c.pos = end
    if c.pos != len(data):
        raise ValueError("trailing Code-section bytes")
    return functions


def code_listing(function, index):
    """A semantic-neutral listing: Navi enum values, descriptors, and operands only."""
    local_text = ", ".join(f"{count}:type{typ}" for count, typ in function["locals"]) or "none"
    lines = [f"function {index}", f"locals: {local_text}",
             f"instructions: {function['count']} · stream {function['stream_count']} · "
             f"decoys {function['skipped']}"]
    for slot, inst in sorted(function["instructions"].items()):
        desc = " ".join(f"{'imm' if imm else 'ref'}:type{typ if typ != 0xFFFF else 'void'}"
                         for imm, typ in inst["descriptors"]) or "none"
        vals = ", ".join(map(str, inst["values"])) or "none"
        lines.append(f"{slot:04}: op_{inst['opcode']:03}  [{desc}]  values: {vals}")
    return "\n".join(lines) + "\n"


def _name(b, i):
    ln, i = _varint(b, i)
    return b[i:i + ln].decode("utf8", "replace"), i + ln


def _norm_desc(body, n_names):
    """Rewrite import/export desc bytes 0xF0|kind -> kind, and list the entries.

    Navi stores the descriptor kind with the high nibble set; every other field in
    these two sections is stock WASM. Returns (normalised_body, [(names, kind, idx)]).
    """
    out = bytearray()
    n, i = _varint(body, 0)
    out += body[:i]
    items = []
    for _ in range(n):
        names = []
        for _ in range(n_names):
            start = i
            s, i = _name(body, i)
            out += body[start:i]
            names.append(s)
        d = body[i]
        i += 1
        out.append(d & 0x0F if d & 0xF0 == 0xF0 else d)
        start = i
        idx, i = _varint(body, i)
        out += body[start:i]
        items.append((names, d & 0x0F, idx))
    if i != len(body):
        raise ValueError("descriptor section did not consume exactly")
    return bytes(out), items


def wasm_module(prec):
    """-> dict with the reassembled module and its interface, or {'error': ...}."""
    if prec.get("error"):
        return {"error": prec["error"]}
    secs = {}
    for x in prec["records"]:
        sid = WASM_SECTION.get(x["type"])
        if sid is None:
            return {"error": f"unknown inner record type {x['type']}"}
        secs[sid] = x["data"]
    m = {"sections": {k: len(v) for k, v in secs.items()},
         "imports": [], "exports": [], "strings": [], "code": None,
         "decoded_code": None, "error": None}
    try:
        secs[2], imps = _norm_desc(secs[2], 2)
        secs[7], exps = _norm_desc(secs[7], 1)
        m["imports"] = [(f"{a}.{b}", WASM_KIND[k], i) for (a, b), k, i in imps]
        m["exports"] = [(a, WASM_KIND[k], i) for (a,), k, i in exps]
        d = secs[11]
        n, i = _varint(d, 0)
        blob = bytearray()
        for _ in range(n):
            _, i = _varint(d, i)
            while d[i] != 0x0B:
                i = _varint(d, i + 1)[1]
            sz, i = _varint(d, i + 1)
            blob += d[i:i + sz]
            i += sz
        m["strings"] = sorted({s.decode() for s in re.findall(rb"[ -~]{4,}", bytes(blob))})
        # Code: stock framing (count + size-prefixed bodies), non-stock body encoding
        d = secs[10]
        n, i = _varint(d, 0)
        sizes = []
        for _ in range(n):
            sz, i = _varint(d, i)
            sizes.append(sz)
            i += sz
        m["code"] = {"bodies": n, "sizes": sizes, "tiles": i == len(d)}
        m["decoded_code"] = decode_code_section(d)
    except (IndexError, ValueError, struct.error) as ex:
        m["error"] = str(ex)
        return m
    out = bytearray(b"\x00asm\x01\x00\x00\x00")
    for sid in sorted(secs):
        out += bytes([sid]) + _ev(len(secs[sid])) + secs[sid]
    m["wasm"] = bytes(out)
    return m


def wasm_text(m):
    if m.get("error"):
        return f"wasm reassembly error: {m['error']}"
    secs = " ".join(f"{k}:{v}" for k, v in sorted(m["sections"].items()))
    c = m["code"]
    lines = [f"sections {secs}",
             f"code: {c['bodies']} bodies, framing tiles "
             f"{'exactly' if c['tiles'] else 'INEXACTLY'} (body encoding is non-stock)",
             f"imports ({len(m['imports'])}): "
             + ", ".join(n for n, _, _ in m["imports"]),
             f"exports ({len(m['exports'])}): "
             + ", ".join(f"{n}[{k} {i}]" for n, k, i in m["exports"])]
    if m["decoded_code"] is not None:
        decoys = sum(f["skipped"] for f in m["decoded_code"])
        lines.append(f"Navi Code decoder: {len(m['decoded_code'])} / {c['bodies']} bodies · {decoys} decoy indices")
    if m["strings"]:
        lines.append("data strings: " + ", ".join(repr(s) for s in m["strings"]))
    return "\n".join(lines)


# ---------------------------------------------------------------- top level

def read(path):
    """-> dict describing one container. Errors are captured, not raised."""
    buf = open(path, "rb").read()
    magic, ver, tbl, cnt = struct.unpack_from("<4I", buf)
    rec = {
        "path": path, "name": os.path.basename(path), "size": len(buf),
        "magic": magic, "version": ver, "table": tbl, "count": cnt,
        "reserved": struct.unpack_from("<2I", buf, 16),
        "entries": [], "error": None,
    }
    try:
        ents = entries(buf)
    except ValueError as e:
        rec["error"] = str(e)
        return rec
    for i, (kind, off, ln) in enumerate(ents):
        eb = tbl + 24 * i
        f0, f10, f14 = (struct.unpack_from("<I", buf, eb)[0],
                        struct.unpack_from("<I", buf, eb + 16)[0],
                        struct.unpack_from("<I", buf, eb + 20)[0])
        src = buf[off:off + ln]
        e = {"i": i, "kind": kind, "off": off, "len": ln, "raw": src,
             "f0": f0, "f10": f10, "f14": f14,
             "slack": len(buf) - (off + ln), "err": None}
        try:
            hlen, hdr, body = decode_auto(src)
            e["hdr_len"] = hlen
            e["hdr_ok"] = hdr is not None
            e["hdr"] = hdr
            e["body"] = body
            e["tree"] = pb_parse(body)
            plugin = _plugin_blob(e["tree"])
            if plugin is not None:
                e["plugin"] = plugin_parse(plugin)
                e["wasm"] = wasm_module(e["plugin"])
        except (ValueError, struct.error) as ex:
            e["err"] = str(ex)
            e["body"] = b""
            e["tree"] = []
        rec["entries"].append(e)
    return rec


def blobs(rec):
    """-> [(relative_path, bytes)] for every payload worth writing out.

    Paths are grouped one directory per layer, so 38 containers do not land as one
    flat pile: body/ (de-obfuscated entry) -> zip/ -> plugin/ -> wasm/.
    """
    out = []
    stem = os.path.splitext(rec["name"])[0]
    for e in rec["entries"]:
        if not e.get("body"):
            continue
        tag = f"{stem}.e{e['i']}"
        out.append((f"body/{tag}.bin", e["body"]))

        def walk(nodes):
            for n in nodes:
                if n["t"] == "zip":
                    out.append((f"zip/{tag}.zip", n["v"]))
                    try:
                        with zipfile.ZipFile(io.BytesIO(n["v"])) as z:
                            for nm in z.namelist():
                                out.append((f"plugin/{tag}.{nm}", z.read(nm)))
                    except zipfile.BadZipFile:
                        pass
                elif n["t"] == "msg":
                    walk(n["v"])
        walk(e["tree"])
        if e.get("wasm", {}).get("wasm"):
            out.append((f"wasm/{tag}.wasm", e["wasm"]["wasm"]))
        for index, function in enumerate(e.get("wasm", {}).get("decoded_code") or []):
            out.append((f"listing/{tag}/function_{index:03}.txt", code_listing(function, index).encode()))
    return out


# ---------------------------------------------------------------- html report

_CSS = """
:root{--bg:#fbfbfa;--fg:#1c1b19;--dim:#6b6862;--line:#e2e0dc;--card:#fff;
--acc:#b4541f;--ok:#2f7d4f;--warn:#a8791b;--code:#f4f2ef}
@media(prefers-color-scheme:dark){:root{--bg:#151513;--fg:#e8e6e1;--dim:#918d85;
--line:#2e2d2a;--card:#1d1c1a;--acc:#e08a52;--ok:#6cc08a;--warn:#d8ab55;--code:#232220}}
:root[data-theme=light]{--bg:#fbfbfa;--fg:#1c1b19;--dim:#6b6862;--line:#e2e0dc;
--card:#fff;--acc:#b4541f;--ok:#2f7d4f;--warn:#a8791b;--code:#f4f2ef}
:root[data-theme=dark]{--bg:#151513;--fg:#e8e6e1;--dim:#918d85;--line:#2e2d2a;
--card:#1d1c1a;--acc:#e08a52;--ok:#6cc08a;--warn:#d8ab55;--code:#232220}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--fg);font:15px/1.55 ui-sans-serif,-apple-system,
"Segoe UI",system-ui,sans-serif;padding:32px 20px 80px}
.wrap{max-width:1000px;margin:0 auto}
h1{font-size:26px;margin:0 0 4px;letter-spacing:-.02em}
.sub{color:var(--dim);margin:0 0 28px;font-size:14px}
.legend{background:var(--card);border:1px solid var(--line);border-radius:10px;
padding:16px 18px;margin-bottom:28px;font-size:13.5px}
.legend b{color:var(--acc)}
.legend code{background:var(--code);padding:1px 5px;border-radius:4px;font-size:12.5px}
.bar{display:flex;height:26px;border-radius:5px;overflow:hidden;margin:10px 0 6px;
border:1px solid var(--line)}
.bar div{display:flex;align-items:center;justify-content:center;font:600 10.5px/1
ui-monospace,monospace;color:#fff;white-space:nowrap;overflow:hidden}
.s-hdr{background:#6b7f9e}.s-ent{background:var(--acc)}.s-pay{background:#5f8f6e}
.s-pad{background:#9a9691}
details{background:var(--card);border:1px solid var(--line);border-radius:10px;
margin-bottom:10px;overflow:hidden}
summary{cursor:pointer;padding:12px 16px;font-weight:600;display:flex;gap:10px;
align-items:baseline;flex-wrap:wrap;list-style:none}
summary::-webkit-details-marker{display:none}
summary::before{content:"\\25B8";color:var(--dim);font-size:11px;transition:transform .12s}
details[open] summary::before{transform:rotate(90deg)}
summary .nm{font-family:ui-monospace,monospace}
summary .tag{font:500 11.5px/1.6 ui-sans-serif;color:var(--dim);
border:1px solid var(--line);border-radius:20px;padding:0 8px}
summary .tag.k{color:var(--acc);border-color:var(--acc)}
.body{padding:0 16px 16px;border-top:1px solid var(--line)}
table{border-collapse:collapse;width:100%;font:12.5px/1.5 ui-monospace,monospace;margin:12px 0}
th,td{text-align:left;padding:4px 10px 4px 0;border-bottom:1px solid var(--line)}
th{color:var(--dim);font-weight:500}
td.n{color:var(--dim)}
.ok{color:var(--ok)}.warn{color:var(--warn)}
pre{background:var(--code);border-radius:8px;padding:12px 14px;overflow-x:auto;
font:12.5px/1.5 ui-monospace,monospace;margin:8px 0}
h4{margin:18px 0 2px;font-size:12px;text-transform:uppercase;letter-spacing:.07em;color:var(--dim)}
.err{color:var(--acc);font-weight:600}
"""

_HEAD = """<div class="legend">
<b>How a .ccf is read.</b> The native reader never checks the <code>0xDEAD0CCF</code> magic
or the version &mdash; it jumps straight to the entry table at <code>+0x08</code>
(<code>sub_3140FF0</code>), picks the entry whose <code>u16</code> at <code>entry+0x04</code>
matches the requested <b>kind</b> (<code>sub_313A3EC</code>), then takes offset/length from
<code>entry+0x08</code>/<code>+0x0C</code> with a single bounds check
(<code>sub_313D8F4</code>). Entry data is de-obfuscated by <code>sub_2FEDD38</code>:
an optional 8-byte header XOR-folded against key <code>AB BC CD DE</code> and validated as
<code>0xDEADBEEF</code>+v1, then a chained XOR over the body seeded with the buffer's last
byte. No encryption is involved &mdash; the high entropy comes from the deflate stream inside.
</div>"""


def _bar(rec):
    tot = max(rec["size"], 1)
    segs = [(24, "s-hdr", "hdr 24")]
    for e in rec["entries"]:
        segs.append((24, "s-ent", "entry 24"))
        segs.append((e["len"], "s-pay", f"payload {e['len']}"))
        if e["slack"]:
            segs.append((e["slack"], "s-pad", f"pad {e['slack']}"))
    cells = "".join(
        f'<div class="{c}" style="width:{max(w / tot * 100, 0.6):.3f}%" title="{html.escape(t)}">'
        f'{html.escape(t) if w / tot > 0.13 else ""}</div>' for w, c, t in segs)
    return f'<div class="bar">{cells}</div>'


def _hex(data, limit=256):
    lines = []
    for o in range(0, min(len(data), limit), 16):
        chunk = data[o:o + 16]
        h = " ".join(f"{b:02x}" for b in chunk).ljust(47)
        a = "".join(chr(b) if 32 <= b < 127 else "." for b in chunk)
        lines.append(f"{o:08x}  {h}  |{a}|")
    if len(data) > limit:
        lines.append(f"... {len(data) - limit} more bytes")
    return "\n".join(lines)


def html_report(recs, title="Navi .ccf containers"):
    parts = [f"<title>{html.escape(title)}</title><style>{_CSS}</style>",
             f'<div class="wrap"><h1>{html.escape(title)}</h1>',
             f'<p class="sub">{len(recs)} container'
             f'{"s" if len(recs) != 1 else ""} &middot; decoded with the transform from '
             f'MLBB 2.1.88 <code>sub_2FEDD38</code></p>', _HEAD]

    for rec in recs:
        kinds = " ".join(
            f'<span class="tag k">kind {e["kind"]}'
            f'{" &middot; " + KIND_NAMES[e["kind"]] if e["kind"] in KIND_NAMES else ""}</span>'
            for e in rec["entries"])
        parts.append(
            f'<details><summary><span class="nm">{html.escape(rec["name"])}</span>'
            f'<span class="tag">{rec["size"]:,} B</span>'
            f'<span class="tag">v{rec["version"] >> 16}.{rec["version"] & 0xFFFF}</span>'
            f'{kinds}</summary><div class="body">')
        parts.append(_bar(rec))
        ok = "ok" if rec["magic"] == 0xDEAD0CCF else "err"
        parts.append(
            "<h4>container header</h4><table>"
            f'<tr><th>0x00 magic</th><td class="{ok}">0x{rec["magic"]:08X}</td>'
            f'<td class="n">not checked by the reader</td></tr>'
            f'<tr><th>0x04 version</th><td>0x{rec["version"]:08X}</td>'
            f'<td class="n">not checked by the reader</td></tr>'
            f'<tr><th>0x08 table</th><td>{rec["table"]}</td>'
            f'<td class="n">entry-table offset</td></tr>'
            f'<tr><th>0x0C count</th><td>{rec["count"]}</td>'
            f'<td class="n">entries, 24 bytes each</td></tr>'
            f'<tr><th>0x10 reserved</th><td>{rec["reserved"][0]}, {rec["reserved"][1]}</td>'
            f'<td class="n">zero in every sample</td></tr></table>')
        if rec["error"]:
            parts.append(f'<p class="err">{html.escape(rec["error"])}</p>')

        for e in rec["entries"]:
            slack = (f'<span class="warn">{e["slack"]} pad byte'
                     f'{"s" if e["slack"] != 1 else ""}</span>' if e["slack"] else "none")
            hdr = ("<span class='ok'>0xDEADBEEF v1, 8-byte header</span>"
                   if e.get("hdr_ok") else "<span class='n'>none (body starts at 0)</span>")
            parts.append(
                f'<h4>entry {e["i"]}</h4><table>'
                f'<tr><th>+0x04 kind</th><td>{e["kind"]}</td><td class="n">'
                f'{KIND_NAMES.get(e["kind"], "unknown")}</td></tr>'
                f'<tr><th>+0x08 offset</th><td>0x{e["off"]:X}</td><td class="n"></td></tr>'
                f'<tr><th>+0x0C length</th><td>0x{e["len"]:X} ({e["len"]:,})</td>'
                f'<td class="n">authoritative</td></tr>'
                f'<tr><th>+0x00</th><td>{e["f0"]}</td><td class="n">never read</td></tr>'
                f'<tr><th>+0x10 / +0x14</th><td>{e["f10"]} / {e["f14"]}</td>'
                f'<td class="n">never read; alignment is the best guess</td></tr>'
                f'<tr><th>trailing</th><td>{slack}</td>'
                f'<td class="n">file size rounds up to a multiple of 4</td></tr>'
                f'<tr><th>inner header</th><td colspan="2">{hdr}</td></tr></table>')
            if e["err"]:
                parts.append(f'<p class="err">{html.escape(e["err"])}</p>')
                continue
            parts.append("<h4>decoded protobuf</h4><pre>"
                         + html.escape("\n".join(pb_text(e["tree"])) or "(no fields parsed)")
                         + "</pre>")
            if "plugin" in e:
                parts.append("<h4>decoded plugin structure</h4><pre>"
                             + html.escape(plugin_text(e["plugin"])) + "</pre>")
            if e.get("plugin"):
                parts.append("<h4>plugin container</h4><pre>"
                             + html.escape(plugin_text(e["plugin"])) + "</pre>")
            if e.get("wasm"):
                parts.append("<h4>webassembly module</h4><pre>"
                             + html.escape(wasm_text(e["wasm"])) + "</pre>")
            parts.append(f'<h4>decoded body &mdash; first bytes</h4><pre>'
                         f'{html.escape(_hex(e["body"]))}</pre>')
        parts.append("</div></details>")
    parts.append("</div>")
    return "\n".join(parts)


# ---------------------------------------------------------------- selfcheck

def _ev(n):
    o = bytearray()
    while True:
        x = n & 0x7F
        n >>= 7
        o.append(x | 0x80 if n else x)
        if not n:
            return bytes(o)


def _encode(plain):
    """Inverse of decode(src, 0). Used by the selfcheck; also documents the encoder.

    decode folds seed=src[-1] into out[0] and out[1] only, so relative to a plain
    chained XOR those two bytes carry an extra seed. src[-1] is the cumulative XOR of
    the pre-image, and the two seed terms cancel in it -- so the seed is just the XOR
    of every plaintext byte, and there is no circular dependency.
    """
    if len(plain) < 2:
        raise ValueError("need at least 2 bytes")
    seed = 0
    for x in plain:
        seed ^= x
    pre = bytearray(plain)
    pre[0] ^= seed
    pre[1] ^= seed
    enc = bytearray(len(pre))
    prev = 0
    for i, x in enumerate(pre):
        prev = enc[i] = x ^ prev
    assert enc[-1] == seed
    return bytes(enc)


def _selfcheck():
    inner = io.BytesIO()
    with zipfile.ZipFile(inner, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("x.plugin", b"payload" * 200)
    zb = inner.getvalue()
    msg = (b"\x08" + _ev(66056) + b"\x10\x01" + b"\x1a\x05" + b"x.plu"
           + b"\x22" + _ev(len(zb)) + zb)
    body = b"\x0a" + _ev(len(msg)) + msg           # the real kind-6 shape
    enc = _encode(body)
    assert decode(enc, 0)[1] == body, "chained-XOR round-trip"

    hdr = struct.pack("<IIII8x", 0xDEAD0CCF, 0x00010000, 0x18, 1)
    entry = struct.pack("<IHHIIII", 0, 6, 0, 0x30, len(enc), 4, 4)
    assert len(hdr + entry) == 0x30, "header+entry must be 48 bytes"
    ccf = hdr + entry + enc

    assert entries(ccf) == [(6, 0x30, len(enc))]
    rec = read_bytes(ccf, "test.ccf")
    e = rec["entries"][0]
    assert e["hdr_len"] == 0 and not e["hdr_ok"]
    tree = e["tree"]
    assert len(tree) == 1 and tree[0]["f"] == 1 and tree[0]["t"] == "msg"
    kids = {n["f"]: n["v"] for n in tree[0]["v"]}
    assert kids[1] == 66056 and kids[2] == 1 and kids[3] == "x.plu" and kids[4] == zb
    assert [n for n, _, _ in zip_entries(kids[4])] == ["x.plugin"]

    inner_plugin = PLUGIN_INNER_MAGIC + struct.pack("<I", 1) + b"\x0B\xA5\x03" + bytes(x ^ 0xA5 for x in b"abc")
    plugin = PLUGIN_MAGIC + struct.pack("<I", 0x10000000) + b"\x41" + struct.pack("<I", len(inner_plugin)) + inner_plugin
    parsed = plugin_parse(plugin)
    assert not parsed["error"] and parsed["records"][0]["data"] == b"abc"

    # header path: 0xDEADBEEF header must validate and be stripped
    src = bytearray(b"\x00" * 8) + bytearray(enc)
    want = struct.pack("<II", 0xDEADBEEF, 1)
    for i in range(8):
        src[i] = want[i] ^ src[8 + i] ^ HDR_KEY[i & 3]
    hlen, h, b2 = decode_auto(bytes(src))
    assert hlen == 8 and struct.unpack("<II", h) == (0xDEADBEEF, 1)

    for bad in (b"\x00" * 20, struct.pack("<IIII8x", 0xDEAD0CCF, 1, 26, 1)):
        try:
            entries(bad)
        except ValueError:
            pass
        else:
            raise AssertionError("bad container accepted")
    assert pb_parse(b"\xff\xff\xff\xff") == [], "junk must not raise"

    # descriptor normalisation: 0xF0|kind -> kind, everything else byte-identical
    body = b"\x02" + b"\x03env\x04ping\xf0\x07" + b"\x03env\x04pong\xf3\x01"
    fixed, items = _norm_desc(body, 2)
    assert items == [(["env", "ping"], 0, 7), (["env", "pong"], 3, 1)]
    assert fixed == body.replace(b"\xf0\x07", b"\x00\x07").replace(b"\xf3\x01", b"\x03\x01")
    assert len(fixed) == len(body)
    try:
        _norm_desc(body + b"\x99", 2)
    except ValueError:
        pass
    else:
        raise AssertionError("trailing bytes must be rejected")
    assert sorted(WASM_SECTION.values()) == [1, 2, 3, 4, 5, 6, 7, 9, 10, 11]

    # One Code body: no locals, one hoisted opcode (37), one immediate operand.
    payload = b"\x01\x00\x00\x00\x00\x01\x01\x07"  # stream count, index, descriptor, value
    code_body = (b"\x00\xA5\x00" + bytes(x ^ 0xA5 for x in (1, 0, 0, 0))
                 + bytes([37 ^ 0xA5, 0x5A, len(payload)])
                 + bytes(x ^ 0x5A for x in payload))
    checked = decode_code_section(b"\x01" + _ev(len(code_body)) + code_body)
    assert checked[0]["instructions"][0]["opcode"] == 37
    print("selfcheck ok")


def read_bytes(buf, name="<bytes>"):
    import tempfile
    fd, p = tempfile.mkstemp(suffix=".ccf")
    try:
        os.write(fd, buf)
        os.close(fd)
        rec = read(p)
    finally:
        os.unlink(p)
    rec["name"] = name
    return rec


# ---------------------------------------------------------------- cli

def main(argv):
    out_html = extract_dir = listing_dir = None
    paths = []
    it = iter(argv)
    for a in it:
        if a == "--html":
            out_html = next(it)
        elif a == "--extract":
            extract_dir = next(it)
        elif a == "--listing":
            listing_dir = next(it)
        else:
            paths += sorted(glob.glob(a)) or [a]

    if not paths:
        _selfcheck()
        print("\nusage: ccf.py <files.ccf> [--html report.html] [--extract dir/]")
        return

    recs = [read(p) for p in paths]

    if extract_dir:
        os.makedirs(extract_dir, exist_ok=True)
        n = 0
        for rec in recs:
            for name, data in blobs(rec):
                p = os.path.join(extract_dir, name)
                os.makedirs(os.path.dirname(p), exist_ok=True)
                with open(p, "wb") as f:
                    f.write(data)
                n += 1
        print(f"extracted {n} files to {extract_dir}/")

    if out_html:
        with open(out_html, "w") as f:
            f.write(html_report(recs))
        print(f"wrote {out_html}")

    if listing_dir:
        n = 0
        for rec in recs:
            stem = os.path.splitext(rec["name"])[0]
            for entry in rec["entries"]:
                for index, function in enumerate(entry.get("wasm", {}).get("decoded_code") or []):
                    path = os.path.join(listing_dir, f"{stem}.e{entry['i']}", f"function_{index:03}.txt")
                    os.makedirs(os.path.dirname(path), exist_ok=True)
                    with open(path, "w") as f:
                        f.write(code_listing(function, index))
                    n += 1
        print(f"wrote {n} function listings to {listing_dir}/")

    if not (extract_dir or out_html or listing_dir):
        for rec in recs:
            print(f"\n{rec['name']}  {rec['size']} bytes  "
                  f"v{rec['version'] >> 16}.{rec['version'] & 0xFFFF}"
                  f"  magic {'ok' if rec['magic'] == 0xDEAD0CCF else 'BAD'}")
            if rec["error"]:
                print("  error:", rec["error"])
            for e in rec["entries"]:
                print(f"  entry {e['i']}: kind={e['kind']} "
                      f"({KIND_NAMES.get(e['kind'], '?')}) off=0x{e['off']:X} "
                      f"len=0x{e['len']:X} pad={e['slack']} "
                      f"hdr={'0xDEADBEEF v1' if e.get('hdr_ok') else 'none'}")
                for line in pb_text(e["tree"], 2):
                    print(line)
                if e.get("plugin"):
                    for line in plugin_text(e["plugin"]).splitlines():
                        print("    " + line)
                if e.get("wasm"):
                    for line in wasm_text(e["wasm"]).splitlines():
                        print("    " + line)


if __name__ == "__main__":
    main(sys.argv[1:])
