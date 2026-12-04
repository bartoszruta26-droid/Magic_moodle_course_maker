#include "scan.hpp"
#include <algorithm>
#include <cstdint>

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

static bool utf8_valid(std::string_view data) noexcept {
    const auto at = [&](std::size_t i) { return static_cast<unsigned char>(data[i]); };
    for (std::size_t i = 0; i < data.size();) {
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
    return {Error::ok, input.size(), static_cast<std::size_t>(std::count(input.begin(), input.end(), '\n'))};
}
}
