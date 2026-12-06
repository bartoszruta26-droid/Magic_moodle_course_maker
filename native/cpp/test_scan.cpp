#include "scan.hpp"
#include <iostream>
#include <string>
#include <vector>
int main() {
    const std::vector<std::string> valid = {"", "ABC\r\n\n", u8"Żółć😀\n", std::string(4097, '\n')};
    for (const auto& value : valid) {
        auto a = mm::scan(value);
        if (a.error != mm::Error::ok || a.bytes != value.size()) return 1;
        std::size_t expected = 0;
        for (char c : value) if (c == '\n') ++expected;
        if (a.newlines != expected) return 2;
        if (mm::asm_available()) {
            auto b = mm::scan(value, true);
            if (b.error != mm::Error::ok || b.bytes != a.bytes || b.newlines != a.newlines) return 3;
        }
    }
    for (const auto& value : {std::string("\xff"), std::string("\xc0\x80"), std::string("\xed\xa0\x80"), std::string("\xf4\x90\x80\x80"), std::string("\xe2\x82")})
        if (mm::scan(value).error != mm::Error::invalid_utf8) return 4;
    if (mm::scan(std::string(mm::max_bytes + 1, 'a')).error != mm::Error::too_large) return 5;
    if (!mm::asm_available() && mm::scan("a", true).error != mm::Error::unavailable) return 6;
    // Exercise buffer offsets and lengths around common SIMD boundaries,
    // including NUL bytes and the scalar tail.
    for (std::size_t offset = 0; offset < 32; ++offset) {
        for (std::size_t length = 0; length <= 129; ++length) {
            std::string buffer(offset + length + 32, 'x');
            std::size_t expected = 0;
            for (std::size_t i = 0; i < length; ++i) {
                if (i % 7 == 0) {
                    buffer[offset + i] = '\n';
                    ++expected;
                } else if (i % 11 == 0) {
                    buffer[offset + i] = '\0';
                }
            }
            const std::string_view view(buffer.data() + offset, length);
            const auto scalar = mm::scan(view);
            if (scalar.error != mm::Error::ok || scalar.bytes != length || scalar.newlines != expected) return 7;
            if (mm::asm_available()) {
                const auto assembly = mm::scan(view, true);
                if (assembly.error != mm::Error::ok || assembly.bytes != length || assembly.newlines != expected) return 8;
            }
        }
    }
    const std::vector<std::string> boundaries = {
        "\x7f", "\xc2\x80", "\xdf\xbf", "\xe0\xa0\x80", "\xed\x9f\xbf",
        "\xee\x80\x80", "\xef\xbf\xbf", "\xf0\x90\x80\x80", "\xf4\x8f\xbf\xbf"
    };
    for (const auto& value : boundaries) {
        if (mm::scan(value).error != mm::Error::ok) return 9;
        if (mm::asm_available() && mm::scan(value, true).error != mm::Error::ok) return 10;
    }
    // All possible LF counts in a vector and a partial tail.
    for (std::size_t n = 0; n <= 33; ++n) {
        std::string input(33, 'x');
        for (std::size_t j = 0; j < n; ++j) input[j] = '\n';
        const auto result = mm::scan(input);
        if (result.error != mm::Error::ok || result.newlines != n) return 11;
    }
    return 0;
}
