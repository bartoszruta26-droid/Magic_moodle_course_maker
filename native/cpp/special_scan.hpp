#pragma once
#include <cstddef>
#include <string_view>
#if defined(__x86_64__) && (defined(__GNUC__) || defined(__clang__))
#include <emmintrin.h>
#define MM_HAS_SSE2 1
#endif

namespace mm {
inline std::size_t first_special_scalar(std::string_view text, std::size_t start) {
    for (auto i=start; i<text.size(); ++i)
        if (text[i]=='\\' || text[i]=='{' || text[i]=='}') return i;
    return text.size();
}
#ifdef MM_HAS_SSE2
inline std::size_t first_special_intrinsics(std::string_view text, std::size_t start) {
    const auto slash=_mm_set1_epi8('\\'), left=_mm_set1_epi8('{'), right=_mm_set1_epi8('}');
    auto i=start;
    for (; i<=text.size() && text.size()-i>=16; i+=16) {
        const auto block=_mm_loadu_si128(reinterpret_cast<const __m128i*>(text.data()+i));
        const auto matches=_mm_or_si128(_mm_or_si128(_mm_cmpeq_epi8(block,slash),
                                                    _mm_cmpeq_epi8(block,left)),
                                       _mm_cmpeq_epi8(block,right));
        const auto mask=static_cast<unsigned>(_mm_movemask_epi8(matches));
        if(mask) return i+static_cast<unsigned>(__builtin_ctz(mask));
    }
    return first_special_scalar(text,i);
}
inline std::size_t first_special_asm(std::string_view text, std::size_t start) {
    const auto slash=_mm_set1_epi8('\\'), left=_mm_set1_epi8('{'), right=_mm_set1_epi8('}');
    auto i=start;
    for (; i<=text.size() && text.size()-i>=16; i+=16) {
        unsigned mask;
        // x86-64 guarantees SSE2. The caller proves that all 16 bytes are in bounds.
        asm volatile(
            "movdqu (%[p]), %%xmm0\n\t"
            "movdqa %%xmm0, %%xmm1\n\t"
            "movdqa %%xmm0, %%xmm2\n\t"
            "pcmpeqb %[slash], %%xmm0\n\t"
            "pcmpeqb %[left], %%xmm1\n\t"
            "pcmpeqb %[right], %%xmm2\n\t"
            "por %%xmm1, %%xmm0\n\t"
            "por %%xmm2, %%xmm0\n\t"
            "pmovmskb %%xmm0, %[mask]"
            : [mask] "=r"(mask)
            : [p] "r"(text.data()+i), [slash] "x"(slash), [left] "x"(left), [right] "x"(right)
            : "xmm0", "xmm1", "xmm2", "memory");
        if(mask) return i+static_cast<unsigned>(__builtin_ctz(mask));
    }
    return first_special_scalar(text,i);
}
#endif
inline std::size_t first_special(std::string_view text, std::size_t start) {
#if defined(MM_SCAN_ASM) && defined(MM_HAS_SSE2)
    return first_special_asm(text,start);
#elif defined(MM_SCAN_INTRINSICS) && defined(MM_HAS_SSE2)
    return first_special_intrinsics(text,start);
#else
    return first_special_scalar(text,start);
#endif
}
}
