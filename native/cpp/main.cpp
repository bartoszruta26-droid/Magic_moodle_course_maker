#include "scan.hpp"
#include <array>
#include <iostream>
#include <string>
int main(int argc, char** argv) {
    if (argc != 2 || (std::string_view(argv[1]) != "--scan-v1" &&
                      std::string_view(argv[1]) != "--scan-v1-asm")) {
        std::cerr << "invalid_argument\n"; return 2;
    }
    const bool use_asm = std::string_view(argv[1]) == "--scan-v1-asm";
    std::string input;
    std::array<char, 65536> buffer{};
    while (std::cin) {
        std::cin.read(buffer.data(), buffer.size());
        auto n = static_cast<std::size_t>(std::cin.gcount());
        if (n > mm::max_bytes - input.size()) {
            std::cerr << "too_large\n"; return 4;
        }
        input.append(buffer.data(), n);
    }
    if (std::cin.bad() || !std::cin.eof()) { std::cerr << "io_error\n"; return 3; }
    const auto result = mm::scan(input, use_asm);
    if (result.error == mm::Error::invalid_utf8) { std::cerr << "invalid_utf8\n"; return 5; }
    if (result.error == mm::Error::unavailable) { std::cerr << "unavailable\n"; return 6; }
    if (result.error != mm::Error::ok) return 4;
    std::cout << "{\"abi\":1,\"bytes\":" << result.bytes << ",\"newlines\":" << result.newlines << "}\n";
}
