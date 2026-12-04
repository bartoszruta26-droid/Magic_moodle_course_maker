#include <array>
#include <cstddef>
#include <cstdint>
extern "C" std::int64_t mm_gift_scan_v1(const std::uint8_t*,std::size_t,std::uint8_t*,std::size_t) noexcept;
int main() {
    const std::array<std::uint8_t,14> frame{'M','M','G','1',1,0,0,0,2,0,0,0,'{','}'};
    std::array<std::uint8_t,16> out{};
    out.fill(0xaa);
    const auto original=out;
    if(mm_gift_scan_v1(nullptr,8,out.data(),out.size())!=-1 || out!=original) return 1;
    if(mm_gift_scan_v1(frame.data(),frame.size()-1,out.data(),out.size())!=-2 || out!=original) return 2;
    if(mm_gift_scan_v1(frame.data(),frame.size(),out.data(),15)!=-3 || out!=original) return 3;
    if(mm_gift_scan_v1(frame.data(),frame.size(),out.data(),out.size())!=16) return 4;
    const std::array<std::uint8_t,16> expected{'M','M','R','1',1,0,0,0,0,0,0,0,1,0,0,0};
    return out==expected?0:5;
}
