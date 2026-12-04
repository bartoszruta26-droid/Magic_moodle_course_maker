#pragma once
#include <cstddef>
#include <string_view>
namespace mm {
constexpr std::size_t max_bytes = 16 * 1024 * 1024;
enum class Error { ok, too_large, invalid_utf8, unavailable };
struct Result { Error error; std::size_t bytes; std::size_t newlines; };
bool asm_available() noexcept;
Result scan(std::string_view input, bool use_asm = false) noexcept;
}
