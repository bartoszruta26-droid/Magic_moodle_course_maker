// Isolated first-special-byte kernel benchmark. Synthetic data, no production dispatch.
#include "special_scan.hpp"
#include <algorithm>
#include <chrono>
#include <cstdint>
#include <iostream>
#include <random>
#include <stdexcept>
#include <string>
#include <vector>

using Clock=std::chrono::steady_clock;
using Fn=std::size_t(*)(std::string_view,std::size_t);
volatile std::uint64_t sink=0;
struct Variant { const char* name; Fn scan; };
struct Work { std::string text; std::size_t start; };
static std::uint64_t run(Fn scan,const std::vector<Work>& inputs,unsigned repetitions) {
    std::uint64_t checksum=0;
    auto start=Clock::now();
    for(unsigned r=0;r<repetitions;++r)
        for(const auto& item:inputs) checksum+=scan(item.text,item.start);
    auto end=Clock::now();
    sink=checksum;
    return std::chrono::duration_cast<std::chrono::nanoseconds>(end-start).count();
}
static double median(std::vector<std::uint64_t> data) {
    std::sort(data.begin(),data.end());
    return (double(data[14])+double(data[15]))/2;
}
static std::uint64_t p95(std::vector<std::uint64_t> data) {
    std::sort(data.begin(),data.end()); return data[28];
}
int main() {
#ifndef MM_HAS_SSE2
    std::cerr<<"SSE2/ASM experiment unavailable on this build.\n"; return 2;
#else
    std::vector<Variant> variants{{"scalar",mm::first_special_scalar},
        {"sse2",mm::first_special_intrinsics},{"asm",mm::first_special_asm}};
    std::mt19937 rng(20261204);
    std::cout<<"{\"schema_version\":1,\"warmups\":3,\"repetitions\":30,\"workloads\":[";
    bool first=true;
    for(std::size_t size:{32,256,4096,65536}) for(bool dense:{false,true}) {
        std::vector<Work> inputs;
        for(unsigned i=0;i<64;++i) {
            std::string text(size,'a');
            auto start=std::size_t(rng()%16);
            auto position=dense ? start+(rng()%std::min<std::size_t>(16,size-start))
                                : size-1-(rng()%16);
            text[position]="{}\\"[rng()%3];
            inputs.push_back({std::move(text),start});
        }
        for(const auto& item:inputs)
            for(const auto& variant:variants)
                if(variant.scan(item.text,item.start)!=mm::first_special_scalar(item.text,item.start))
                    throw std::runtime_error("Kernel semantic mismatch.");
        // Fixed work count per variant; scale repetitions by size to keep runtime bounded.
        unsigned loops=static_cast<unsigned>(std::max<std::size_t>(4,16384/size));
        std::vector<std::vector<std::uint64_t>> samples(variants.size());
        for(unsigned i=0;i<33;++i)
            for(unsigned j=0;j<variants.size();++j) {
                unsigned k=(i+j)%variants.size();
                auto elapsed=run(variants[k].scan,inputs,loops);
                if(i>=3) samples[k].push_back(elapsed);
            }
        if(!first) std::cout<<',';
        first=false;
        std::cout<<"{\"size\":"<<size<<",\"dense\":"<<(dense?"true":"false")
                 <<",\"calls_per_sample\":"<<loops*inputs.size()<<",\"variants\":{";
        for(unsigned k=0;k<variants.size();++k) {
            if(k) std::cout<<',';
            std::cout<<'"'<<variants[k].name<<"\":{\"median_ns\":"<<median(samples[k])
                     <<",\"p95_ns\":"<<p95(samples[k])<<",\"samples_ns\":[";
            for(unsigned i=0;i<samples[k].size();++i) { if(i)std::cout<<','; std::cout<<samples[k][i]; }
            std::cout<<"]}";
        }
        std::cout<<"},\"asm_vs_sse2_speedup\":"<<median(samples[1])/median(samples[2])<<"}";
    }
    std::cout<<"],\"decision\":\"kernel_only_not_full_pipeline\"}\n";
    return 0;
#endif
}
