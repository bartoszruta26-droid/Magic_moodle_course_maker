#include "scan.hpp"
#include <iostream>
#include <string>
#include <vector>
#ifdef __linux__
#include <sys/mman.h>
#include <unistd.h>
#endif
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
    for (std::size_t offset = 0; offset < 64; ++offset) {
        for (std::size_t length = 0; length <= 257; ++length) {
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
    for (std::size_t n = 0; n <= 65; ++n) {
        std::string input(65, 'x');
        for (std::size_t j = 0; j < n; ++j) input[j] = '\n';
        const auto result = mm::scan(input);
        if (result.error != mm::Error::ok || result.newlines != n) return 11;
    }
    // UTF-8 lead and continuation bytes spanning ASCII fast-path boundaries.
    for (std::size_t offset = 0; offset < 64; ++offset) {
        const std::string prefix(offset, 'a');
        const std::string suffix(64, 'b');
        for (const auto& codepoint : boundaries) {
            const auto value = prefix + codepoint + suffix;
            if (mm::scan(value).error != mm::Error::ok) return 12;
        }
        for (const auto& bad : {std::string("\x80"), std::string("\xc0\x80"),
                                std::string("\xe2\x82"), std::string("\xf4\x90\x80\x80")}) {
            if (mm::scan(prefix + bad + suffix).error != mm::Error::invalid_utf8) return 13;
        }
    }
    // Long ASCII prefixes ending at vector boundaries must not hide invalid UTF-8.
    for (std::size_t offset = 0; offset <= 129; ++offset) {
        const std::string prefix(4096 + offset, 'a');
        const auto good = mm::scan(prefix + "\xf0\x9f\x98\x80\n");
        if (good.error != mm::Error::ok || good.newlines != 1) return 14;
        for (const auto& bad : {std::string("\x80"), std::string("\xf0\x9f"), std::string("\xed\xa0\x80")}) {
            if (mm::scan(prefix + bad).error != mm::Error::invalid_utf8) return 15;
        }
    }
#ifdef __linux__
    // Guard pages catch out-of-range reads even in uninstrumented assembly.
    const long page = sysconf(_SC_PAGESIZE);
    if (page < 1024) return 16;
    const auto size = static_cast<std::size_t>(page);
    void* mapping = mmap(nullptr, size * 3, PROT_NONE,
                         MAP_PRIVATE | MAP_ANONYMOUS, -1, 0);
    if (mapping == MAP_FAILED) return 17;
    auto* data = static_cast<char*>(mapping) + size;
    if (mprotect(data, size, PROT_READ | PROT_WRITE) != 0) {
        munmap(mapping, size * 3);
        return 18;
    }
    int guard_error = 0;
    for (std::size_t length = 0; length <= 257 && !guard_error; ++length) {
        for (char* start : {data, data + size - length}) {
            std::size_t expected = 0;
            for (std::size_t j = 0; j < length; ++j) {
                start[j] = j % 3 == 0 ? '\n' : 'a';
                expected += start[j] == '\n';
            }
            const std::string_view view(start, length);
            const auto result = mm::scan(view);
            if (result.error != mm::Error::ok || result.newlines != expected ||
                result.bytes != length) guard_error = 19;
            if (mm::asm_available()) {
                const auto assembly = mm::scan(view, true);
                if (assembly.error != mm::Error::ok || assembly.newlines != expected ||
                    assembly.bytes != length) guard_error = 20;
            }
        }
    }
    if (munmap(mapping, size * 3) != 0) return 21;
    if (guard_error) return guard_error;
#endif
    return 0;
}
