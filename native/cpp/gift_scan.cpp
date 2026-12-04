// Experimental GIFT fragment scanner. Protocol MMG1/MMR1, no production dispatch.
#include "special_scan.hpp"
#include <array>
#include <string>
#include <cstdint>
#include <cstring>
#include <iostream>
#include <limits>
#include <stdexcept>
#include <string_view>
#include <utility>
#include <vector>

using Bytes = std::vector<std::uint8_t>;
constexpr std::size_t max_frame = 8 * 1024 * 1024;
constexpr std::size_t max_fragments = 100000;
constexpr std::uint32_t missing = std::numeric_limits<std::uint32_t>::max();

static bool valid_utf8(std::string_view input) {
    std::size_t i = 0;
    while (i < input.size()) {
        auto a = static_cast<unsigned char>(input[i++]);
        if (a < 0x80) continue;
        unsigned n = 0;
        std::uint32_t cp = 0, min = 0;
        if (a >= 0xc2 && a <= 0xdf) { n=1; cp=a&0x1f; min=0x80; }
        else if (a >= 0xe0 && a <= 0xef) { n=2; cp=a&0x0f; min=0x800; }
        else if (a >= 0xf0 && a <= 0xf4) { n=3; cp=a&0x07; min=0x10000; }
        else return false;
        if (n > input.size()-i) return false;
        while (n--) {
            auto b = static_cast<unsigned char>(input[i++]);
            if ((b&0xc0) != 0x80) return false;
            cp = (cp<<6) | (b&0x3f);
        }
        if (cp < min || cp > 0x10ffff || (cp>=0xd800 && cp<=0xdfff)) return false;
    }
    return true;
}

static std::pair<std::uint32_t,std::uint32_t> scan(std::string_view text) {
    std::size_t opening=0, depth=0;
    bool escaped=false;
    for (std::size_t i=0;i<text.size();++i) {
        if (escaped) { escaped=false; continue; }
        i=mm::first_special(text,i);
        if (i==text.size()) break;
        char ch=text[i];
        if (ch=='\\') escaped=true;
        else if (ch=='{') { if (depth==0) opening=i; ++depth; }
        else if (ch=='}' && depth && --depth==0) {
            return {static_cast<std::uint32_t>(opening),static_cast<std::uint32_t>(i)};
        }
    }
    return {missing,missing};
}

static std::uint32_t read32(const Bytes& data, std::size_t& pos) {
    if (pos > data.size() || data.size()-pos < 4) throw std::runtime_error("invalid frame");
    std::uint32_t value=0;
    for (unsigned i=0;i<4;++i) value |= static_cast<std::uint32_t>(data[pos++])<<(8*i);
    return value;
}
static void put32(Bytes& data,std::uint32_t value) {
    for (unsigned i=0;i<4;++i) data.push_back(static_cast<std::uint8_t>(value>>(8*i)));
}
static Bytes batch(const Bytes& data) {
    if (data.size()>max_frame || data.size()<8 ||
        data[0]!='M'||data[1]!='M'||data[2]!='G'||data[3]!='1')
        throw std::runtime_error("invalid frame");
    std::size_t pos=4;
    auto count=read32(data,pos);
    if (count>max_fragments) throw std::runtime_error("fragment limit");
    Bytes out{'M','M','R','1'};
    out.reserve(8+8*count); put32(out,count);
    for (std::uint32_t i=0;i<count;++i) {
        auto length=read32(data,pos);
        if (length>data.size()-pos) throw std::runtime_error("invalid length");
        std::string_view text(reinterpret_cast<const char*>(data.data()+pos),length);
        if (!valid_utf8(text)) throw std::runtime_error("invalid UTF-8");
        auto [opening,closing]=scan(text);
        put32(out,opening);put32(out,closing);
        pos+=length;
    }
    if (pos!=data.size()) throw std::runtime_error("trailing bytes");
    return out;
}
static bool self_test() {
    // All lengths, alignments, start offsets, and special-byte positions around SIMD tails.
    for (std::size_t length=0; length<=65; ++length) {
        for (std::size_t pad=0; pad<16; ++pad) {
            for (std::size_t pos=0; pos<=length; ++pos) {
                std::string storage(pad+length,'a');
                if(pos<length) storage[pad+pos]='{';
                std::string_view input(storage.data()+pad,length);
                for(std::size_t start=0;start<=length;++start) {
                    auto expected=mm::first_special_scalar(input,start);
                    if(mm::first_special(input,start)!=expected) return false;
#ifdef MM_HAS_SSE2
                    if(mm::first_special_intrinsics(input,start)!=expected ||
                       mm::first_special_asm(input,start)!=expected) return false;
#endif
                }
            }
        }
    }
    if (!valid_utf8("Żółć") || valid_utf8("\xc0\x80") || valid_utf8("\xed\xa0\x80") ||
        valid_utf8("\xf4\x90\x80\x80") || valid_utf8("\xf0\x9f")) return false;
    if (scan("x \\{ {a{b}\\}c}") != std::make_pair(std::uint32_t{5},std::uint32_t{13})) return false;
    if (scan("{") != std::make_pair(missing,missing)) return false;
    Bytes data{'M','M','G','1',1,0,0,0,2,0,0,0,'{','}'};
    Bytes expected{'M','M','R','1',1,0,0,0,0,0,0,0,1,0,0,0};
    if (batch(data)!=expected) return false;
    data.push_back(0);
    try { (void)batch(data); return false; } catch (const std::runtime_error&) {}
    return true;
}
#ifdef MM_LIBRARY
extern "C" std::int64_t mm_gift_scan_v1(const std::uint8_t* input, std::size_t input_len,
                                      std::uint8_t* output, std::size_t output_capacity) noexcept {
    if (!input || !output || input_len<8 || input_len>max_frame) return -1;
    try {
        auto result=batch(Bytes(input,input+input_len));
        if (result.size()>output_capacity) return -3;
        std::memcpy(output,result.data(),result.size());
        return static_cast<std::int64_t>(result.size());
    } catch (const std::runtime_error&) { return -2; }
      catch (...) { return -4; }
}
#else
int main(int argc,char** argv) {
    if (argc==2 && std::string_view(argv[1])=="--self-test") return self_test()?0:1;
    if (argc!=1) return 2;
    try {
        Bytes data;
        std::array<char,65536> buffer{};
        while (std::cin) {
            std::cin.read(buffer.data(),static_cast<std::streamsize>(buffer.size()));
            auto n=static_cast<std::size_t>(std::cin.gcount());
            if (n>max_frame-data.size()) throw std::runtime_error("frame limit");
            data.insert(data.end(),buffer.begin(),buffer.begin()+n);
        }
        if (!std::cin.eof() || std::cin.bad()) throw std::runtime_error("input failure");
        auto out=batch(data);
        std::cout.write(reinterpret_cast<const char*>(out.data()),static_cast<std::streamsize>(out.size()));
        return std::cout?0:2;
    } catch (const std::exception& e) { std::cerr<<"mm-gift-scan-cpp: "<<e.what()<<'\n'; return 2; }
}

#endif
