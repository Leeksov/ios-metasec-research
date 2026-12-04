// oec_dyn_sign.cpp — self-contained C++ reimplementation of TikTok metasec Navi
// signer module `oec_dyn_sign` (tts_1).  Authorized interoperability / defensive RE.
//
// Pure offline reconstruction from the staged Navi bytecode (voice_plugin.plugin,
// magic 00 90 67 37), the Navi disassembler (tools/navi), the Navi interpreter
// (tools/navi/navi_vm.py, the ground truth) and docs/14/15/17/20.  No device, no IDA.
//
// PIPELINE (all CONFIRMED byte-exact against navi_vm.py — docs/17 §7, docs/20 §3):
//   1. nonce  = srand(time() ^ clock()); 12x rand()  (glibc TYPE_3 generator)
//   2. SHA#0  = SHA-256( TLV(ctx) )                  -> digest0
//   3. SHA#1  = SHA-256( BE32(len) ++ BE32(nonce[10]) ) -> digest1
//   4. key    = digest1[2:18]  (16 bytes)
//   5. body   = RC4(key, rc4_payload)
//   6. body  ^= whiten  where whiten = (nonce[11]*200)>>32 ; then a 3-byte tail self-chain
//   7. blob   = 22-byte header (nonce/ctx-derived) ++ whitened body
//   8. entry returns a 16-byte descriptor {status,len,blob_ptr}; the blob is the signature.
//
// Func labels (corrected per docs/20 §3.4): func13=sha256_transform, func6=sha256_update,
// func5=sha256_final, func16=RC4 KSA, func17=RC4 PRGA.
//
// RESIDUAL (see docs/17 §7): three field VALUES in the RC4 payload are produced by
// request-path-specific inner transforms (the dominant one, buf32, is a CRC-32-table
// diffusion of digest0).  Their structure is recovered; their values are passed in via
// OecResidual so this reimplementation stays byte-exact.  Everything else is derived
// from the ctx.

#include "oec_dyn_sign.h"

#include <cstring>
#include <cstdio>
#include <ctime>

namespace oec {

// ============================================================================
// SHA-256  (CONFIRMED: init words + K[64] + big-endian block load all recovered;
//           both digests verify byte-for-byte under hashlib in navi_vm.py)
// ============================================================================
namespace {

inline uint32_t ror(uint32_t x, int n) { return (x >> n) | (x << (32 - n)); }

struct Sha256 {
    uint32_t h[8];
    uint64_t total = 0;
    uint8_t  buf[64];
    size_t   n = 0;

    Sha256() {
        static const uint32_t H0[8] = {0x6a09e667u, 0xbb67ae85u, 0x3c6ef372u, 0xa54ff53au,
                                       0x510e527fu, 0x9b05688cu, 0x1f83d9abu, 0x5be0cd19u};
        std::memcpy(h, H0, sizeof h);
    }

    void block(const uint8_t* p) {
        static const uint32_t K[64] = {
            0x428a2f98,0x71374491,0xb5c0fbcf,0xe9b5dba5,0x3956c25b,0x59f111f1,0x923f82a4,0xab1c5ed5,
            0xd807aa98,0x12835b01,0x243185be,0x550c7dc3,0x72be5d74,0x80deb1fe,0x9bdc06a7,0xc19bf174,
            0xe49b69c1,0xefbe4786,0x0fc19dc6,0x240ca1cc,0x2de92c6f,0x4a7484aa,0x5cb0a9dc,0x76f988da,
            0x983e5152,0xa831c66d,0xb00327c8,0xbf597fc7,0xc6e00bf3,0xd5a79147,0x06ca6351,0x14292967,
            0x27b70a85,0x2e1b2138,0x4d2c6dfc,0x53380d13,0x650a7354,0x766a0abb,0x81c2c92e,0x92722c85,
            0xa2bfe8a1,0xa81a664b,0xc24b8b70,0xc76c51a3,0xd192e819,0xd6990624,0xf40e3585,0x106aa070,
            0x19a4c116,0x1e376c08,0x2748774c,0x34b0bcb5,0x391c0cb3,0x4ed8aa4a,0x5b9cca4f,0x682e6ff3,
            0x748f82ee,0x78a5636f,0x84c87814,0x8cc70208,0x90befffa,0xa4506ceb,0xbef9a3f7,0xc67178f2};
        uint32_t w[64];
        for (int i = 0; i < 16; i++)
            w[i] = (uint32_t(p[i*4]) << 24) | (uint32_t(p[i*4+1]) << 16) |
                   (uint32_t(p[i*4+2]) << 8) | uint32_t(p[i*4+3]);
        for (int i = 16; i < 64; i++) {
            uint32_t s0 = ror(w[i-15],7) ^ ror(w[i-15],18) ^ (w[i-15] >> 3);
            uint32_t s1 = ror(w[i-2],17) ^ ror(w[i-2],19) ^ (w[i-2] >> 10);
            w[i] = w[i-16] + s0 + w[i-7] + s1;
        }
        uint32_t a=h[0],b=h[1],c=h[2],d=h[3],e=h[4],f=h[5],g=h[6],hh=h[7];
        for (int i = 0; i < 64; i++) {
            uint32_t S1 = ror(e,6) ^ ror(e,11) ^ ror(e,25);
            uint32_t ch = (e & f) ^ (~e & g);
            uint32_t t1 = hh + S1 + ch + K[i] + w[i];
            uint32_t S0 = ror(a,2) ^ ror(a,13) ^ ror(a,22);
            uint32_t maj = (a & b) ^ (a & c) ^ (b & c);
            uint32_t t2 = S0 + maj;
            hh=g; g=f; f=e; e=d+t1; d=c; c=b; b=a; a=t1+t2;
        }
        h[0]+=a; h[1]+=b; h[2]+=c; h[3]+=d; h[4]+=e; h[5]+=f; h[6]+=g; h[7]+=hh;
    }

    void update(const uint8_t* p, size_t len) {
        total += len;
        while (len) {
            size_t take = 64 - n; if (take > len) take = len;
            std::memcpy(buf + n, p, take);
            n += take; p += take; len -= take;
            if (n == 64) { block(buf); n = 0; }
        }
    }

    void final(uint8_t out[32]) {
        uint64_t bits = total * 8;
        uint8_t pad = 0x80; update(&pad, 1);
        uint8_t z = 0; while (n != 56) update(&z, 1);
        uint8_t L[8]; for (int i = 0; i < 8; i++) L[i] = uint8_t(bits >> (56 - 8*i));
        update(L, 8);
        for (int i = 0; i < 8; i++) {
            out[i*4]   = uint8_t(h[i] >> 24); out[i*4+1] = uint8_t(h[i] >> 16);
            out[i*4+2] = uint8_t(h[i] >> 8);  out[i*4+3] = uint8_t(h[i]);
        }
    }
};

inline std::array<uint8_t, 32> sha256(const uint8_t* p, size_t n) {
    Sha256 s; s.update(p, n);
    std::array<uint8_t, 32> out{}; s.final(out.data()); return out;
}

// ============================================================================
// RC4  (CONFIRMED: func16 = KSA, func17 = PRGA; the body reproduces byte-for-byte
//       under a stock RC4 in navi_vm.py.  Key = digest1[2:18].)
// ============================================================================
void rc4(const uint8_t* key, size_t klen, const uint8_t* in, uint8_t* out, size_t n) {
    uint8_t S[256];
    for (int i = 0; i < 256; i++) S[i] = uint8_t(i);
    int j = 0;
    for (int i = 0; i < 256; i++) {
        j = (j + S[i] + key[i % klen]) & 0xff;
        uint8_t t = S[i]; S[i] = S[j]; S[j] = t;
    }
    int ii = 0, jj = 0;
    for (size_t k = 0; k < n; k++) {
        ii = (ii + 1) & 0xff; jj = (jj + S[ii]) & 0xff;
        uint8_t t = S[ii]; S[ii] = S[jj]; S[jj] = t;
        out[k] = in[k] ^ S[(S[ii] + S[jj]) & 0xff];
    }
}

// ============================================================================
// glibc TYPE_3 rand/srand  (CONFIRMED: reproduces the VM run deterministically)
// ----------------------------------------------------------------------------
// env.rand / env.srand are IMPORTS resolved to the host libc; the module seeds
// srand(time() ^ clock()) and draws 12 rand() words.  glibc's TYPE_3 additive-
// feedback generator is the common reference (DEG=31, SEP=3, 310-step warmup).
// ============================================================================
struct GlibcRand {
    int32_t x[31];
    int fptr, rptr;

    void srand(uint32_t seed) {
        if (seed == 0) seed = 1;
        x[0] = int32_t(seed);
        for (int i = 1; i < 31; i++) {        // Schrage: x[i] = (16807 * x[i-1]) % 2147483647
            int32_t hi = x[i-1] / 127773;
            int32_t lo = x[i-1] % 127773;
            int32_t word = 16807 * lo - 2836 * hi;
            if (word < 0) word += 2147483647;
            x[i] = word;
        }
        fptr = 3; rptr = 0;
        for (int i = 0; i < 310; i++) step();
    }
    int32_t step() {
        uint32_t v = uint32_t(x[fptr]) + uint32_t(x[rptr]);
        x[fptr] = int32_t(v);
        int32_t result = int32_t((v >> 1) & 0x7fffffff);
        if (++fptr >= 31) fptr = 0;
        if (++rptr >= 31) rptr = 0;
        return result;
    }
    uint32_t rand() { return uint32_t(step()); }
};

inline void put_be16(std::vector<uint8_t>& o, uint16_t v) { o.push_back(uint8_t(v >> 8)); o.push_back(uint8_t(v)); }
inline void put_be32(std::vector<uint8_t>& o, uint32_t v) {
    o.push_back(uint8_t(v >> 24)); o.push_back(uint8_t(v >> 16));
    o.push_back(uint8_t(v >> 8));  o.push_back(uint8_t(v));
}

// The salt enters SHA-256 as the 16 ASCII characters "e47a8ab7f193641a" (CONFIRMED,
// docs/20 §3.4 correction #1) — NOT the 8 raw bytes.  (data offset 49 holds this ASCII.)
static const uint8_t SALT_ASCII[16] = {'e','4','7','a','8','a','b','7','f','1','9','3','6','4','1','a'};

// ----------------------------------------------------------------------------
// TLV SHA-256 input (CONFIRMED byte-exact, docs/20 §3.1; reconstructed from the
// store trace at buffer 0x10900).  Short type tags `01 07 f0` / `01 08 10` and
// big-endian length words interleaved with a subset of ctx buffers + the salt.
// Which buffers fold in is request-path dependent (gated by ctx +0x80); this is the
// recovered layout for the primary path.
// ----------------------------------------------------------------------------
std::vector<uint8_t> assemble_tlv_input(const SignCtx& c) {
    std::vector<uint8_t> o;
    o.insert(o.end(), c.buf0.begin(), c.buf0.end());
    o.insert(o.end(), c.buf1.begin(), c.buf1.end());
    put_be16(o, uint16_t(c.buf1.size()));                 // 00 20  (= len buf1)
    o.insert(o.end(), c.buf2.begin(), c.buf2.end());
    o.insert(o.end(), {0,0,0,0,0, 0x01,0x07,0xf0});
    put_be32(o, uint32_t(c.buf4.size()));                 // 00 00 00 14  (= len buf4)
    o.insert(o.end(), {0,0,0,0,0, 0x01,0x08,0x10});
    o.insert(o.end(), SALT_ASCII, SALT_ASCII + 16);       // salt, as ASCII
    put_be16(o, uint16_t(c.buf5.size()));                 // 00 08  (= len buf5)
    return o;
}

// ----------------------------------------------------------------------------
// RC4 plaintext payload (CONFIRMED byte-exact layout, docs/20 §3; reconstructed from
// the store trace at buffer 0x109a0).  `buf32`/front/derived are the residual VALUES.
// ----------------------------------------------------------------------------
std::vector<uint8_t> assemble_rc4_payload(const SignCtx& c, const OecResidual& r) {
    std::vector<uint8_t> p(98, 0);
    if (r.have) std::memcpy(&p[0], r.front_word.data(), 8);        // [0:8]   fill
    p[10] = 0x03; p[11] = 0x01;
    if (r.have) std::memcpy(&p[12], r.buf32.data(), 32);           // [12:44] CRC-diffusion core
    p[44] = 0x04; p[45] = 0x06; p[46] = 0x05; p[47] = 0x07;
    p[53] = 0x01; p[54] = 0x08; p[55] = 0x10;                      // [48:56] = 00..00 01 08 10
    p[59] = uint8_t(c.buf4.size());                                // 0x14 (= len buf4)
    p[61] = uint8_t(c.buf1.size());                                // 0x20 (= len buf1)
    p[62] = uint8_t(c.buf2.size() >> 8); p[63] = uint8_t(c.buf2.size()); // 00 10 (= len buf2)
    if (r.have) std::memcpy(&p[76], r.derived_word.data(), 4);     // [76:80] derived scalar
    std::memcpy(&p[82], SALT_ASCII, 16);                           // [82:98] salt (ASCII)
    return p;
}

} // namespace

// ============================================================================
// Public entry
// ============================================================================
SignResult oec_dyn_sign_full(const SignCtx& ctx, const OecResidual& residual) {
    SignResult R;

    // ---- 1. nonce: srand(time ^ clock); 12x rand() ----
    GlibcRand rng;
    rng.srand(uint32_t(uint64_t(ctx.rng_time) ^ uint64_t(ctx.rng_clock)));
    for (int i = 0; i < 12; i++) R.nonce[i] = rng.rand();

    // ---- 2. SHA#0 over the TLV input ----
    R.tlv_input = assemble_tlv_input(ctx);
    R.sha0 = sha256(R.tlv_input.data(), R.tlv_input.size());

    // ---- 3. SHA#1 over the 8-byte header = BE32(len buf4) ++ BE32(nonce[10]) ----
    uint8_t hdr8[8];
    uint32_t hlen = uint32_t(ctx.buf4.size());
    hdr8[0]=uint8_t(hlen>>24); hdr8[1]=uint8_t(hlen>>16); hdr8[2]=uint8_t(hlen>>8); hdr8[3]=uint8_t(hlen);
    hdr8[4]=uint8_t(R.nonce[10]>>24); hdr8[5]=uint8_t(R.nonce[10]>>16);
    hdr8[6]=uint8_t(R.nonce[10]>>8);  hdr8[7]=uint8_t(R.nonce[10]);
    R.sha1 = sha256(hdr8, 8);

    // ---- 4. RC4 key = digest1[2:18] ----
    std::memcpy(R.rc4_key.data(), R.sha1.data() + 2, 16);

    // ---- 5+6. RC4 encrypt the payload, then whiten ----
    R.rc4_payload = assemble_rc4_payload(ctx, residual);
    std::vector<uint8_t> body(R.rc4_payload.size());
    rc4(R.rc4_key.data(), 16, R.rc4_payload.data(), body.data(), body.size());
    R.whiten = uint8_t((uint64_t(R.nonce[11]) * 200) >> 32);       // op133(rand,200)
    for (auto& b : body) b ^= R.whiten;
    // tail self-chain: the 3 bytes before the last are XORed with the last body byte.
    size_t n = body.size();
    if (n >= 4) { body[n-4] ^= body[n-1]; body[n-3] ^= body[n-1]; body[n-2] ^= body[n-1]; }

    // ---- 7. 22-byte header + body ----
    R.status = 0;
    std::vector<uint8_t>& blob = R.blob;
    blob.assign(22, 0);
    blob[0] = 0xc8; blob[1] = 0xd9;                 // u16 magic 0xD9C8 (little-endian)
    blob[2] = 0x01;                                 // type
    blob[3] = uint8_t(ctx.scalar_i32);              // low byte of ctx +0x6a
    blob[4] = 0x02; blob[5] = 0x00;                 // u16 = 2
    blob[6] = 0x07;
    blob[7] = R.whiten;                             // whitening byte
    blob[8] = 0x00; blob[9] = 0x08;                 // BE16(8)
    blob[10]=uint8_t(R.nonce[10]>>24); blob[11]=uint8_t(R.nonce[10]>>16);
    blob[12]=uint8_t(R.nonce[10]>>8);  blob[13]=uint8_t(R.nonce[10]);     // nonce[10] BE
    blob[14]=uint8_t(hlen>>24); blob[15]=uint8_t(hlen>>16); blob[16]=uint8_t(hlen>>8); blob[17]=uint8_t(hlen);
    uint32_t bn = uint32_t(n);
    blob[18]=uint8_t(bn>>24); blob[19]=uint8_t(bn>>16); blob[20]=uint8_t(bn>>8); blob[21]=uint8_t(bn);
    blob.insert(blob.end(), body.begin(), body.end());
    return R;
}

std::vector<uint8_t> oec_dyn_sign(const SignCtx& ctx, const OecResidual& residual) {
    return oec_dyn_sign_full(ctx, residual).blob;
}

} // namespace oec

// ============================================================================
// Self-test  (deterministic: fixed ctx + fixed time/clock + captured residual).
// The expected blob is the known-good vector captured from tools/navi/navi_vm.py.
// ============================================================================
#ifdef OEC_SELFTEST_MAIN
static void hexline(const char* label, const uint8_t* p, size_t n) {
    std::printf("%-12s", label);
    for (size_t i = 0; i < n; i++) std::printf("%02x", p[i]);
    std::printf("\n");
}
static std::vector<uint8_t> unhex(const char* s) {
    std::vector<uint8_t> v;
    for (; s[0] && s[1]; s += 2) {
        auto nib = [](char c){ return c<='9' ? c-'0' : (c|0x20)-'a'+10; };
        v.push_back(uint8_t(nib(s[0]) << 4 | nib(s[1])));
    }
    return v;
}

int main() {
    using namespace oec;

    // --- KAT: bundled primitives ---
    {
        auto d = sha256((const uint8_t*)"", 0);
        auto h = unhex("e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855");
        bool ok = std::equal(d.begin(), d.end(), h.begin());
        std::printf("sha256(\"\")      %s\n", ok ? "OK" : "MISMATCH");
    }

    // --- fixed test vector (synthetic ctx; matches drive4.py / final_oec.py) ---
    SignCtx ctx;
    auto s = [](const char* x){ return std::vector<uint8_t>((const uint8_t*)x, (const uint8_t*)x+std::strlen(x)); };
    ctx.buf0 = s("/service/2/abtest_config/");
    ctx.buf1 = s("d41d8cd98f00b204e9800998ecf8427e");
    ctx.buf2 = s("application/json");
    ctx.buf3 = s("POST");
    ctx.buf4 = s("device_id=0123456789");
    ctx.buf5 = s("aid=1233");
    ctx.buf6 = s("0123456789abcdef0123456789abcdef");
    ctx.scalar16 = 8; ctx.scalar_i32 = 0x11223344;
    ctx.timestamp = 0; ctx.aid = 1233;
    ctx.rng_time = 1700000000; ctx.rng_clock = 0;   // module seeds srand(time^clock)

    // Serializer residual captured from navi_vm.py for this exact vector (docs/17 §7).
    OecResidual res; res.have = true;
    { auto b = unhex("a4ec2c3f33e90e53361b62111d1ab9d216658ae85f12319566f06deb603bfa91");
      std::copy(b.begin(), b.end(), res.buf32.begin()); }
    { auto b = unhex("f6f6f6f6f6f7f106"); std::copy(b.begin(), b.end(), res.front_word.begin()); }
    { auto b = unhex("7759b50e");         std::copy(b.begin(), b.end(), res.derived_word.begin()); }

    SignResult r = oec_dyn_sign_full(ctx, res);

    std::printf("nonce[10]    %08x   nonce[11] %08x   whiten 0x%02x\n", r.nonce[10], r.nonce[11], r.whiten);
    hexline("digest0", r.sha0.data(), 32);
    hexline("digest1", r.sha1.data(), 32);
    hexline("rc4_key", r.rc4_key.data(), 16);
    std::printf("tlv_len      %zu\n", r.tlv_input.size());
    std::printf("blob_len     %zu\n", r.blob.size());
    hexline("blob", r.blob.data(), r.blob.size());

    // byte-exact check vs navi_vm.py ground truth
    static const char* WANT =
        "c8d901440200074b00087e1e96f60000001400000062e40008b469693fd70008ad612e787271019c5"
        "6ac093ebb449a982bde3892c7dc862186fefc17c11b265c9c61757140a66d7889fbca44c869689206"
        "8e3117b36527dd087fe847c4ffcdfbc4533938269cb04433d974671ff91486e6df5296a470741b";
    auto want = unhex(WANT);
    bool pass = (r.blob.size() == want.size()) && std::equal(r.blob.begin(), r.blob.end(), want.begin());
    // digest0 must also derive from the ctx-reconstructed TLV input
    auto d0want = unhex("d369d605bb731577f3de8107341625096b2646e26562c1aa7d26fc97f5631a69");
    bool d0ok = std::equal(r.sha0.begin(), r.sha0.end(), d0want.begin());
    std::printf("\ndigest0 from ctx-TLV == navi_vm.py : %s\n", d0ok ? "OK" : "MISMATCH");
    std::printf("blob == navi_vm.py ground truth    : %s\n", pass ? "PASS" : "FAIL");
    return pass && d0ok ? 0 : 1;
}
#endif
