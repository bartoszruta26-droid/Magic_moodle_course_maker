#include "ffi.h"
#include "scan.hpp"

extern "C" uint32_t mm_cpp_scan_abi_version(void) noexcept { return 1; }
extern "C" int32_t mm_cpp_scan_asm_available(void) noexcept { return mm::asm_available() ? 1 : 0; }
extern "C" int64_t mm_cpp_scan_v1(const unsigned char* data, size_t len, int32_t use_asm) noexcept {
    if (len > mm::max_bytes) return -4;
    if ((len && !data) || (use_asm != 0 && use_asm != 1)) return -7;
    const auto view = len ? std::string_view(reinterpret_cast<const char*>(data), len) : std::string_view{};
    const auto result = mm::scan(view, use_asm == 1);
    switch (result.error) {
        case mm::Error::ok: return static_cast<int64_t>(result.newlines);
        case mm::Error::too_large: return -4;
        case mm::Error::invalid_utf8: return -5;
        case mm::Error::unavailable: return -6;
    }
    return -7;
}
