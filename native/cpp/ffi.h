#pragma once
#include <stddef.h>
#include <stdint.h>
#ifdef __cplusplus
extern "C" {
#define MM_NOEXCEPT noexcept
#else
#define MM_NOEXCEPT
#endif
uint32_t mm_cpp_scan_abi_version(void) MM_NOEXCEPT;
int32_t mm_cpp_scan_asm_available(void) MM_NOEXCEPT;
/* Caller provides a readable immutable buffer of len bytes.
 * Success: LF count. Errors: -4 size, -5 UTF-8, -6 ASM unavailable,
 * -7 invalid arguments. No allocation ownership crosses the ABI. */
int64_t mm_cpp_scan_v1(const unsigned char* data, size_t len, int32_t use_asm) MM_NOEXCEPT;
#ifdef __cplusplus
}
#endif
#undef MM_NOEXCEPT
