// dy_229.h — byte-exact C++ reimplementation of TikTok metasec Navi module
// `dy_229`: the custom 160-bit ARX content hash (body4) + its `entry` wrapper (body3).
// Authorized interoperability / defensive RE.
//
// Pure offline reconstruction from the staged Navi bytecode (voice_plugin.plugin,
// magic 00 90 67 37), the Navi disassembler (tools/navi) and the Navi interpreter
// (tools/navi/navi_vm.py, the ground truth).  No device, no IDA.  See docs/19.
//
//   CONFIRMED (from the bytecode, and now VALIDATED byte-exact against navi_vm.py):
//     * custom 160-bit IV  F9436C19 AD11F245 9412DF88 8459B1C0 2E4EAD43.
//     * Merkle-Damgard, 64-byte (8x i64, permuted) block, 160-bit state (5x u32),
//       20-byte big-endian digest, UNKEYED / deterministic.
//     * `entry`: body4(bufA)->slotA, body4(bufB)->slotB, then a compact tag in a
//       malloc'd buffer (the real layout — NOT the simple XOR-fold docs/19 §7 guessed).
//
//   HOW IT IS BYTE-EXACT (docs/19 §7):
//     * body4's per-step schedule is an 8798-instruction fully-unrolled custom ARX with a
//       large message-schedule expansion and byteswap-heavy mixing; it does NOT reduce to a
//       clean hand-written round loop.  dy_229.cpp therefore implements body3/body4 as a
//       FAITHFUL 1:1 TRANSPILE of the verified bytecode (each C++ line mirrors one navi_vm.py
//       opcode), which matches the interpreter byte-for-byte on every vector.
//
// No external dependencies.  Build: c++ -std=c++17 -O2 -Wall dy_229.cpp -o dy229
#ifndef DY229_H
#define DY229_H

#include <cstddef>
#include <cstdint>
#include <array>
#include <vector>

namespace dy229 {

// ---- CONFIRMED 160-bit custom IV (body4 prologue) -----------------------------
constexpr std::array<uint32_t, 5> IV = {
    0xF9436C19u, 0xAD11F245u, 0x9412DF88u, 0x8459B1C0u, 0x2E4EAD43u};

// ---- the ARX-160 content hash (body4) -----------------------------------------
// dy229_hash(buf, len) -> 20-byte big-endian digest.  Byte-exact vs navi_vm.py.
std::array<uint8_t, 20> dy229_hash(const uint8_t* buf, size_t len);

// ---- the `entry` wrapper (body3) ----------------------------------------------
// Mirrors entry(desc): body4(bufA)->slotA, body4(bufB)->slotB, build the tag, return it.
//   a = buffer at desc+112 (len @ +120),  b = buffer at desc+16 (len @ +24).
std::vector<uint8_t> dy229_entry(const uint8_t* a, size_t na,
                                 const uint8_t* b, size_t nb);

// Richer result: the two ARX-160 digests + the raw returned tag buffer (byte-exact).
struct Dy229Result {
    std::array<uint8_t, 20> digest_a{};  // ARX-160 of buffer A (desc+112)
    std::array<uint8_t, 20> digest_b{};  // ARX-160 of buffer B (desc+16)
    std::vector<uint8_t> tag;            // the buffer entry() returns (as laid out by body3)
};
Dy229Result dy229_entry_full(const uint8_t* a, size_t na,
                             const uint8_t* b, size_t nb);

} // namespace dy229

#endif // DY229_H
