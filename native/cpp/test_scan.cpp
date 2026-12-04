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
    return 0;
}
