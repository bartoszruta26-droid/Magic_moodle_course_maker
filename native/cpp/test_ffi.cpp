#include "ffi.h"
#include "scan.hpp"
#include <string>
int main() {
    if (mm_cpp_scan_abi_version() != 1) return 1;
    if (mm_cpp_scan_v1(nullptr, 0, 0) != 0) return 2;
    if (mm_cpp_scan_v1(nullptr, 1, 0) != -7) return 3;
    if (mm_cpp_scan_v1(nullptr, mm::max_bytes + 1, 0) != -4) return 4;
    if (mm_cpp_scan_v1(nullptr, 0, 2) != -7) return 5;
    const unsigned char invalid[] = {0xff};
    if (mm_cpp_scan_v1(invalid, 1, 0) != -5) return 6;
    const unsigned char input[] = {'a', 0, '\n', 'b', '\n'};
    if (mm_cpp_scan_v1(input, sizeof(input), 0) != 2) return 7;
    if (mm_cpp_scan_v1(input, sizeof(input), 1) != (mm_cpp_scan_asm_available() ? 2 : -6)) return 8;
    const std::string max(mm::max_bytes, '\n');
    if (mm_cpp_scan_v1(reinterpret_cast<const unsigned char*>(max.data()), max.size(), 0) != static_cast<int64_t>(max.size())) return 9;
    return 0;
}
