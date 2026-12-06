#include "scan.hpp"
#include <algorithm>
#include <cstdint>
#if defined(__SSE2__)
#include <emmintrin.h>
#if defined(__x86_64__) && (defined(__GNUC__) || defined(__clang__))
#include <immintrin.h>
#define MM_RUNTIME_AVX2 1
#endif
#elif defined(__aarch64__) && defined(__ARM_NEON)
#include <arm_neon.h>
#endif

#ifdef MM_HAS_ASM
extern "C" std::size_t mm_count_lf_asm(const char*, std::size_t) noexcept;
#endif

namespace mm {
bool asm_available() noexcept {
#ifdef MM_HAS_ASM
    return true;
#else
    return false;
#endif
}

#ifdef MM_RUNTIME_AVX2
static bool cpu_has_avx2() noexcept {
    static const bool available = __builtin_cpu_supports("avx2") != 0;
    return available;
}

__attribute__((target("avx2")))
static std::size_t ascii_prefix_avx2(std::string_view data) noexcept {
    std::size_t i = 0;
    for (; data.size() - i >= 32; i += 32) {
        const auto v = _mm256_loadu_si256(reinterpret_cast<const __m256i*>(data.data() + i));
        if (_mm256_movemask_epi8(v) != 0) break;
    }
    return i;
}
#endif

static bool utf8_valid(std::string_view data) noexcept {
    const auto at = [&](std::size_t i) { return static_cast<unsigned char>(data[i]); };
    std::size_t i = 0;
#ifdef MM_RUNTIME_AVX2
    if (data.size() >= 32 && cpu_has_avx2()) i = ascii_prefix_avx2(data);
#endif
    for (; i < data.size();) {
        // Skip complete ASCII blocks only at a UTF-8 code point boundary.
#if defined(__SSE2__)
        if (data.size() - i >= 16) {
            const auto v = _mm_loadu_si128(reinterpret_cast<const __m128i*>(data.data() + i));
            if (_mm_movemask_epi8(v) == 0) { i += 16; continue; }
        }
#elif defined(__aarch64__) && defined(__ARM_NEON)
        if (data.size() - i >= 16) {
            const auto v = vld1q_u8(reinterpret_cast<const uint8_t*>(data.data() + i));
            if (vmaxvq_u8(v) < 0x80) { i += 16; continue; }
        }
#endif
        auto first = at(i++);
        if (first < 0x80) continue;
        unsigned rest = 0;
        unsigned low = 0x80, high = 0xbf;
        if (first >= 0xc2 && first <= 0xdf) rest = 1;
        else if (first >= 0xe0 && first <= 0xef) {
            rest = 2;
            if (first == 0xe0) low = 0xa0;
            if (first == 0xed) high = 0x9f;
        } else if (first >= 0xf0 && first <= 0xf4) {
            rest = 3;
            if (first == 0xf0) low = 0x90;
            if (first == 0xf4) high = 0x8f;
        } else return false;
        if (rest > data.size() - i || at(i) < low || at(i) > high) return false;
        ++i;
        for (unsigned j = 1; j < rest; ++j, ++i)
            if (at(i) < 0x80 || at(i) > 0xbf) return false;
    }
    return true;
}

#ifdef MM_RUNTIME_AVX2
// Keep AVX2 instructions inside a target-specific function, not the baseline binary.
__attribute__((target("avx2")))
static std::size_t count_lf_avx2(std::string_view input) noexcept {
    const auto lf = _mm256_set1_epi8('\n');
    std::size_t i = 0, count = 0;
    for (; input.size() - i >= 32; i += 32) {
        const auto v = _mm256_loadu_si256(reinterpret_cast<const __m256i*>(input.data() + i));
        unsigned mask = static_cast<unsigned>(_mm256_movemask_epi8(_mm256_cmpeq_epi8(v, lf)));
        while (mask) { mask &= mask - 1; ++count; }
    }
    for (; i < input.size(); ++i) count += input[i] == '\n';
    return count;
}
#endif

// The baseline SIMD follows the compiler target; AVX2 requires runtime detection.
static std::size_t count_lf(std::string_view input) noexcept {
#ifdef MM_RUNTIME_AVX2
    if (input.size() >= 32 && cpu_has_avx2()) return count_lf_avx2(input);
#endif
    std::size_t i = 0, count = 0;
#if defined(__SSE2__)
    const auto lf = _mm_set1_epi8('\n');
    for (; input.size() - i >= 16; i += 16) {
        const auto v = _mm_loadu_si128(reinterpret_cast<const __m128i*>(input.data() + i));
        unsigned mask = static_cast<unsigned>(_mm_movemask_epi8(_mm_cmpeq_epi8(v, lf)));
        while (mask) { mask &= mask - 1; ++count; }
    }
#elif defined(__aarch64__) && defined(__ARM_NEON)
    const auto lf = vdupq_n_u8('\n');
    for (; input.size() - i >= 16; i += 16) {
        const auto v = vld1q_u8(reinterpret_cast<const uint8_t*>(input.data() + i));
        count += vaddvq_u8(vshrq_n_u8(vceqq_u8(v, lf), 7));
    }
#endif
    for (; i < input.size(); ++i) count += input[i] == '\n';
    return count;
}

Result scan(std::string_view input, bool use_asm) noexcept {
    if (input.size() > max_bytes) return {Error::too_large, 0, 0};
    if (!utf8_valid(input)) return {Error::invalid_utf8, 0, 0};
    if (use_asm) {
#ifdef MM_HAS_ASM
        return {Error::ok, input.size(), mm_count_lf_asm(input.data(), input.size())};
#else
        return {Error::unavailable, 0, 0};
#endif
    }
    return {Error::ok, input.size(), count_lf(input)};
}
}
