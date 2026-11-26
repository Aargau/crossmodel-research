#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <vector>

// Apply finite-field obstructions for any support with eleven distinct residues.
// Compile e.g. g++ -std=c++17 -O3 -DP=257 eleven_finite_field.cpp -o check
#ifndef P
#define P 257
#endif
static_assert(P>7 && P<32768);
constexpr int mod(int x) { return (x%P+P)%P; }
constexpr int mul(int a,int b) { return a*b%P; }
int main() {
    for (int divisor = 2; divisor * divisor <= P; ++divisor) {
        if (P % divisor == 0) {
            std::cerr << "The modulus must be prime.\n";
            return 2;
        }
    }
    std::array<int,P> inv{},sq{};
    for (int k=1; k<P; ++k) {
        inv[k]=k==1?1:mod(-mul(P/k,inv[P%k]));
        assert(mul(k,inv[k])==1);
        sq[k]=mul(k,k);
    }
    const std::array<std::array<int,2>,6> patterns={{{0,0},{0,1},{0,2},{0,3},{1,1},{1,2}}};
    const int bin[4]={1,3,3,1};
    long long total=0;
    for (auto [i,j]:patterns) {
        long long clean=0, candidates=0, matches=0;
        for (int q=1; q<P; ++q) {
            std::array<int,4> a{},b{};
            std::array<int,7> roots{};
            for(int k=0;k<4;++k){a[k]=mod(k-i); b[k]=mod((k-j)*q);}
            int n=0;
            for(int x:a)roots[n++]=x;
            for(int k=0;k<4;++k)if(k!=j)roots[n++]=b[k];
            auto sorted=roots;
            std::sort(sorted.begin(),sorted.end());
            if (std::adjacent_find(sorted.begin(),sorted.end())!=sorted.end()) continue;
            // For a clean cube its barycentric weights, divided by binomial
            // factors, are proportional to (-1)^k/H(s+kr).
            std::vector<int> table(4*P);
            for(int x=0;x<P;++x){
                int value=1;
                for(int root:roots)value=mul(value,mod(x-root));
                for(int l=0;l<4;++l)table[x+P*l]=value;
            }
            for(int r=1;r<P;++r)for(int s=0;s<P;++s) {
                int h0=table[s],h1=table[s+r],h2=table[s+2*r],h3=table[s+3*r];
                if(!h0||!h1||!h2||!h3)continue;
                ++clean;
                if(mul(h0,h2)!=sq[h1] || mul(h1,h3)!=sq[h2])continue;
                ++candidates;
                std::array<int,11> e{};
                std::copy(roots.begin(),roots.end(),e.begin());
                for(int k=0;k<4;++k)e[7+k]=mod(s+k*r);
                auto weight=[&](int x){
                    int f=1;
                    for (int y:e)if(x!=y)f=mul(f,mod(x-y));
                    return inv[f];
                };
                auto recover=[&](const std::array<int,4>& arm,int omit,int& expected){
                    // Pure cells give d_k = w(arm[k])/binom(3,k) = u*v^k.
                    std::array<int,4> d{};
                    for(int k=0;k<4;++k)if(k!=omit)d[k]=mul(weight(arm[k]),inv[bin[k]]);
                    int l=omit<2?2:0;
                    int ratio=mul(d[l+1],inv[d[l]]);
                    int first=d[l];
                    for(int k=0;k<l;++k)first=mul(first,inv[ratio]);
                    for(int k=0;k<4;++k){
                        if(k==omit)expected=mul(first,bin[k]);
                        else if(d[k]!=first)return false;
                        first=mul(first,ratio);
                    }
                    return true;
                };
                int wa=0,wb=0;
                if(recover(a,i,wa)&&recover(b,j,wb)&&mod(wa+wb)==weight(0))++matches;
            }
        }
        std::cout<<P<<" "<<i<<" "<<j<<" "<<clean<<" "<<candidates<<" "<<matches<<std::endl;
        total+=matches;
    }
    return total?1:0;
}
