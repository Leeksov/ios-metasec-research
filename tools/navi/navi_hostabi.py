#!/usr/bin/env python3
"""Resolve the Navi `env.testFunNN` host bridge to native handlers and system symbols.

Pipeline
  1. InitFunc_64_0 @0x31BC994 builds 168 stack records { void *callback; std::string
     name } (32 bytes each); sub_2FB4DC0 -- a vector copy-ctor over 32-byte elements --
     copies them into the per-instance fallback registry. navi_abi.recover_callbacks()
     derives the callback + store site of every entry straight from the binary and is
     cross-checked against the hand-transcribed navi_abi_records.RECORDS: 168/168 agree.
  2. Store site i bounds entry i, so entry i's name blob and LCG seed both live in
     (store[i-1], store[i]] -- exact segmentation, no proximity guessing.
  3. Names are LCG-XOR obfuscated (k = 134775813*k + 1); 56 decode directly from seeds
     found in their own segment.
  4. The registry is densely ordered by name number (entry 0 = testFun1, 7 = testFun8,
     9 = testFun10, ...). Where the entry count between two decoded anchors equals the
     gap in their numbers, the intervening names are forced, not guessed.
  5. GOT callbacks are dyld-bound system symbols, named from the IDA database.

Result: testFun53/54/55 are _dyld_image_count / _dyld_get_image_header /
_dyld_get_image_name -- loaded-image enumeration. Two entries (105, 110) genuinely bind
the same GOT slot, object_getClass; the derived table reproduces that repeat exactly, so
it is real aliasing rather than a transcription error.
"""
import collections

import navi_abi as A
from navi_abi_records import RECORDS as _TRANSCRIBED


def records():
    """Callback records derived from the binary, cross-checked against the transcript.

    A.recover_callbacks() walks InitFunc_64_0's stores into the 168 x 32-byte stack
    record array and reports (store_pc, callback | GOT slot) per entry. It agrees with
    the hand-transcribed table on all 168 entries, so either source is sound; deriving
    removes the transcription dependency.
    """
    got = A.recover_callbacks()
    out = [(r["index"], r["callback"] if r["callback"] is not None
            else ("GOT", r["got"]), r["store_pc"]) for r in got]
    assert out == _TRANSCRIBED, "derived records disagree with the transcript"
    return out


RECORDS = records()

# GOT slot -> dyld-bound symbol (from the IDA name table)
GOT = {
    0x00DE4760: "_dyld_get_image_header", 0x00DE4768: "_dyld_get_image_name",
    0x00DE4770: "_dyld_get_image_vmaddr_slide", 0x00DE4778: "_dyld_image_count",
    0x00DE4870: "bind", 0x00DE48D0: "close", 0x00DE48D8: "closedir",
    0x00DE4928: "creat", 0x00DE49E0: "faccessat", 0x00DE49E8: "fchownat",
    0x00DE49F8: "fcntl", 0x00DE4A88: "ffsctl", 0x00DE4AA8: "fileno",
    0x00DE4B80: "fsctl", 0x00DE4BC0: "getenv", 0x00DE4BC8: "getpagesize",
    0x00DE4BD0: "getpgid", 0x00DE4BE8: "getsid", 0x00DE4CA8: "linkat",
    0x00DE4DB0: "mach_host_self", 0x00DE4DB8: "mach_make_memory_entry_64",
    0x00DE4DC8: "mach_thread_self", 0x00DE4DD0: "madvise", 0x00DE4E20: "mincore",
    0x00DE4E30: "mmap", 0x00DE4E50: "mprotect", 0x00DE4EC0: "open",
    0x00DE4EC8: "openat", 0x00DE4ED0: "opendir", 0x00DE4F48: "read",
    0x00DE4F50: "readdir", 0x00DE4F58: "readlink", 0x00DE4F60: "readlinkat",
    0x00DE50A0: "socket", 0x00DE50D8: "stat", 0x00DE51E0: "symlink",
    0x00DE51E8: "symlinkat", 0x00DE51F0: "syscall", 0x00DE51F8: "sysconf",
    0x00DE5200: "sysctl", 0x00DE5238: "task_info", 0x00DE5298: "unlinkat",
    0x00DE52A0: "usleep", 0x00DE52A8: "vm_allocate", 0x00DE52B0: "vm_behavior_set",
    0x00DE52B8: "vm_copy", 0x00DE52C0: "vm_deallocate",
    0x00DE52D0: "vm_machine_attribute", 0x00DE52D8: "vm_map_page_query",
    0x00DE52E0: "vm_msync", 0x00DE52F8: "vm_protect",
    0x00DE5300: "vm_purgable_control", 0x00DE5308: "vm_read",
    0x00DE5310: "vm_read_list", 0x00DE5318: "vm_read_overwrite",
    0x00DE5320: "vm_region_64", 0x00DE5328: "vm_region_recurse_64",
    0x00DE5330: "vm_remap", 0x00DE5338: "vm_write",
    0x00DE5E78: "class_getClassMethod", 0x00DE5E80: "class_getInstanceMethod",
    0x00DE5E88: "class_getMethodImplementation", 0x00DE5E90: "class_getName",
    0x00DE5E98: "class_getProperty", 0x00DE5EA0: "class_getSuperclass",
    0x00DE5EA8: "method_getImplementation", 0x00DE5EB0: "method_getName",
    0x00DE5EB8: "objc_getClass", 0x00DE5EC0: "objc_getClassList",
    0x00DE5EC8: "objc_getMetaClass", 0x00DE5ED0: "objc_getRequiredClass",
    0x00DE5EE0: "objc_msgSend", 0x00DE5F08: "object_getClass",
    0x00DE5F10: "object_isClass", 0x00DE5F18: "sel_registerName",
}


def resolve():
    pcrel, imms, _ = A.scan(A.INIT_VA, A.INIT_SIZE)
    nrefs = sorted((pc, t) for pc, t in pcrel.items() if A.NAME_LO <= t < A.NAME_HI)
    ilist = sorted(imms)
    bounds = [A.INIT_VA] + [r[2] for r in RECORDS]

    ent = []
    for i, (idx, cb, store) in enumerate(RECORDS):
        lo = bounds[i]
        blobs = [t for pc, t in nrefs if lo < pc <= store]
        ent.append({"i": idx, "cb": cb, "blob": min(blobs) if blobs else None,
                    "seeds": sorted({v for pc, v in ilist if lo < pc <= store}),
                    "name": None, "how": "-"})
    starts = [e["blob"] for e in ent]
    if not all(starts[i] < starts[i + 1] for i in range(len(starts) - 1)):
        raise SystemExit("blob starts are not monotonic -- scan() regression")
    span = [starts[i + 1] - starts[i] for i in range(len(starts) - 1)] + [12]

    for e, n in zip(ent, span):
        for seed in e["seeds"]:
            for ln in (n, n - 1, n + 1):
                if ln < 2:
                    continue
                d = A.decode(e["blob"], seed, ln)
                if b"\0" in d:
                    s = d[: d.index(b"\0")]
                    if s[:7] in (b"testFun", b"deadFun") and s[7:].isdigit():
                        e["name"], e["how"] = s.decode(), "decoded"
                        break
            if e["name"]:
                break

    anchors = [(i, e["name"]) for i, e in enumerate(ent) if e["name"]]
    for (ia, na), (ib, nb) in zip(anchors, anchors[1:]):
        if na[:7] != nb[:7]:
            continue
        va, vb = int(na[7:]), int(nb[7:])
        if (ib - ia) == (vb - va):                 # forced, not guessed
            for k in range(ia + 1, ib):
                ent[k]["name"] = f"{na[:7]}{va + (k - ia)}"
                ent[k]["how"] = "forced"
    return ent


def target(e):
    cb = e["cb"]
    if isinstance(cb, tuple):
        sym = GOT.get(cb[1])
        return (f"{sym}()" if sym else f"GOT[{cb[1]:#x}] (unnamed)"), "system"
    return f"{cb:#010x}", "native"


if __name__ == "__main__":
    ent = resolve()
    named = [e for e in ent if e["name"]]
    print(f"registry entries : {len(ent)}")
    print(f"  names decoded  : {sum(1 for e in ent if e['how'] == 'decoded')}")
    print(f"  names forced   : {sum(1 for e in ent if e['how'] == 'forced')}")
    print(f"  total named    : {len(named)}")
    kinds = collections.Counter(target(e)[1] for e in ent)
    print(f"  callbacks      : {dict(kinds)}")
    print()
    print(f"{'#':>4} {'name':<13} {'kind':<7} target")
    for e in ent:
        t, k = target(e)
        print(f"{e['i']:>4} {e['name'] or '?':<13} {k:<7} {t}")
