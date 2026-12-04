// oec_dyn_sign.h — self-contained C++ reimplementation of TikTok metasec Navi
// signer module `oec_dyn_sign` (tts_1).  Interoperability / defensive RE.
//
// The module transform reimplemented here is  ctx -> signature blob.  The ctx-POPULATION
// (which request field fills each slot, behind the native Rust +0x68 vtable feed) is a
// SEPARATELY-OPEN piece documented in docs/14-tiktok-sign-ctx.md: this code takes the
// ctx as its interface; the caller fills it.  See docs/17-oec-dyn-sign-logic.md for the
// full CONFIRMED / INFERRED / OPEN breakdown.
//
// VALIDATION: the whole pipeline below is byte-exact against the Navi interpreter
// `tools/navi/navi_vm.py` (the ground truth) for a fixed ctx + fixed (time,clock) — see
// the self-test in oec_dyn_sign.cpp (OEC_SELFTEST_MAIN) and docs/17 §7 for the vector.
//
// No external dependencies.  Build: c++ -std=c++17 -O2 -Wall oec_dyn_sign.cpp -o oec
#ifndef OEC_DYN_SIGN_H
#define OEC_DYN_SIGN_H

#include <cstdint>
#include <array>
#include <vector>
#include <string>

namespace oec {

// ---- SignCtx: 1:1 mirror of the Navi `entry(ctx*)` ctx struct -----------------
// Offsets/widths/read-order are CONFIRMED from the bytecode (docs/15 §3, verified).
// The 7 string buffers are ptr/len pairs in the native struct; here each carries its
// own bytes and the length is the buffer size.  `+0x40/+0x48` are never read.
struct SignCtx {
    std::vector<uint8_t> buf0;   // ctx +0x00 ptr / +0x08 u32 len  (URL path+query)
    std::vector<uint8_t> buf1;   // ctx +0x10 ptr / +0x18 u32 len  (X-SS-STUB body digest)
    std::vector<uint8_t> buf2;   // ctx +0x20 ptr / +0x28 u32 len  (content-type)
    std::vector<uint8_t> buf3;   // ctx +0x30 ptr / +0x38 u32 len  (method)
    std::vector<uint8_t> buf4;   // ctx +0x50 ptr / +0x58 u32 len  (device/common-param)
    std::vector<uint8_t> buf5;   // ctx +0x60 ptr / length = u16 @ +0x68
    std::vector<uint8_t> buf6;   // ctx +0x70 ptr / +0x78 u32 len  (sec-device-id)
    uint16_t scalar16 = 0;       // ctx +0x68 u16  (also the length of buf5)
    int32_t  scalar_i32 = 0;     // ctx +0x6a i32  (read late; low byte -> blob header [3])
    int64_t  timestamp = 0;      // ctx +0x80 i64  (unix seconds; gates the request path)
    uint32_t aid = 0;            // ctx +0x88 u32  (app-id / flags)

    // RNG seed inputs.  CONFIRMED: the module seeds `srand(time() ^ clock())` and then
    // draws the nonce with 12 rand() words.  So the nonce (and the whitening byte) are a
    // function of (time, clock), NOT of any external seed.  Supply the captured values to
    // reproduce a specific signature; use the real time()/clock() to mint a fresh one.
    int64_t  rng_time  = 0;
    int64_t  rng_clock = 0;
};

// ---- Serializer residual (request-path-specific; see docs/17 §7 "residual") ---------
// The 1851-instruction `entry` body assembles two plaintext serializer buffers — the
// SHA-256 input (TLV framed) and the RC4 payload — whose *structure* is fully recovered
// and reconstructed from the ctx (docs/17 §4).  Three field VALUES inside the RC4 payload
// are produced by request-path-specific inner transforms that are characterized but not
// reimplemented here (the dominant one, `buf32`, is a CRC-32-table-driven diffusion of
// digest0 using the table at membase+0x50 — mechanism in docs/17 §4.1).  They are passed
// in so the reimplementation stays byte-exact; the self-test supplies the captured values.
struct OecResidual {
    std::array<uint8_t, 32> buf32{};        // RC4-payload[12:44]: CRC-diffusion core of digest0
    std::array<uint8_t, 8>  front_word{};   // RC4-payload[0:8]   (nonce/path-derived fill)
    std::array<uint8_t, 4>  derived_word{}; // RC4-payload[76:80] (path-derived scalar)
    bool have = false;                       // false -> assemble_rc4_payload zero-fills these
};

// ---- Result ------------------------------------------------------------------
// `entry` returns a pointer to a 16-byte DESCRIPTOR  { u32 status; u32 len; u64 blob_ptr }
// (CONFIRMED). The real signature material is the variable-length `blob` the ptr targets;
// the native host reads it out of VM linear memory via exports sub0..3 and formats it into
// X-Gorgon / X-Argus.  `blob` below is that output, byte-exact vs navi_vm.py.
struct SignResult {
    std::array<uint32_t, 12> nonce{};   // the 12 rand() nonce words actually used
    std::array<uint8_t, 32> sha0{};     // SHA-256 over the TLV-framed input   (digest0)
    std::array<uint8_t, 32> sha1{};     // SHA-256 over the 8-byte header      (digest1)
    std::array<uint8_t, 16> rc4_key{};  // RC4 key = sha1[2:18]
    std::vector<uint8_t> tlv_input;     // the SHA-256 input bytes (TLV framed)
    std::vector<uint8_t> rc4_payload;   // the RC4 plaintext payload (before encryption)
    std::vector<uint8_t> blob;          // the output blob  (22-byte header + whitened body)
    uint8_t whiten = 0;                 // whitening byte = (nonce[11]*200)>>32  (blob[7])
    uint32_t status = 0;                // descriptor word 0 (0 = success)
};

// Full module transform.  Byte-exact vs navi_vm.py given the ctx, (rng_time, rng_clock),
// and the serializer residual.  See oec_dyn_sign.cpp self-test for the known-good vector.
SignResult oec_dyn_sign_full(const SignCtx& ctx, const OecResidual& residual = {});

// Convenience wrapper: returns just the output blob.
std::vector<uint8_t> oec_dyn_sign(const SignCtx& ctx, const OecResidual& residual = {});

} // namespace oec

#endif // OEC_DYN_SIGN_H
