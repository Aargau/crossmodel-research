// Exact finite-field sieve for three disjoint four-term progressions.
#include <algorithm>
#include <array>
#include <iostream>
#include <vector>

#ifndef PRIME
#define PRIME 101
#endif

constexpr int prime = PRIME;
static_assert(prime >= 13 && prime < 2000);
using Block = std::array<int, 4>;

int mod(int x) { return (x % prime + prime) % prime; }
int mul(int x, int y) { return x*y % prime; }
int evaluate(const Block& roots, int x) {
    int value = 1;
    for (int r : roots) value = mul(value, mod(x-r));
    return value;
}

struct Entry {
    Block block;
    Block base_at_block;
    int inverse_first;
    int inverse_second;
    int next;
};

bool check(const Entry& entry, const Block& other, int z) {
    Block h{}, linear{};
    for (int i=0; i<4; ++i) {
        const int x = entry.block[i];
        h[i] = mul(entry.base_at_block[i],evaluate(other,x));
        linear[i] = z == prime ? 1 : mod(x-z);
    }
    for (int i=1; i<=2; ++i) {
        const int lhs = mul(mul(linear[i],linear[i]),mul(h[i-1],h[i+1]));
        const int rhs = mul(mul(linear[i-1],linear[i+1]),mul(h[i],h[i]));
        if (lhs != rhs) return false;
    }
    return true;
}

int main() {
    for (int d=2; d*d<=prime; ++d) if (prime%d==0) return 2;
    std::vector<int> inv(prime);
    inv[1] = 1;
    for (int i=2; i<prime; ++i) inv[i] = mod(-mul(prime/i,inv[prime%i]));
    std::vector<int> head(prime*prime,-1);
    const Block base = {0,1,2,3};
    std::vector<Entry> entries;
    for (int gap=1; gap<=prime/2; ++gap) {
        for (int start=0; start<prime; ++start) {
            Block block{}, h{}, base_at_block{};
            for (int k=0; k<4; ++k) block[k] = (start+k*gap)%prime;
            if (*std::min_element(block.begin(),block.end()) <= 3) continue;
            for (int k=0; k<4; ++k) {
                h[k] = evaluate(block,k);
                base_at_block[k] = evaluate(base,block[k]);
            }
            const int r1 = mul(mul(h[1],h[1]),inv[mul(h[0],h[2])]);
            const int r2 = mul(mul(h[2],h[2]),inv[mul(h[1],h[3])]);
            const int key = r1*prime+r2;
            const int index = static_cast<int>(entries.size());
            entries.push_back({block,base_at_block,inv[r1],inv[r2],head[key]});
            head[key] = index;
        }
    }
    long long candidates=0, survivors=0;
    #pragma omp parallel for schedule(dynamic) reduction(+:candidates,survivors)
    for (int z=4; z<=prime; ++z) {
        Block l{};
        for (int k=0; k<4; ++k) l[k] = z==prime ? 1 : mod(k-z);
        const int t1 = mul(mul(l[1],l[1]),inv[mul(l[0],l[2])]);
        const int t2 = mul(mul(l[2],l[2]),inv[mul(l[1],l[3])]);
        for (int i=0; i<static_cast<int>(entries.size()); ++i) {
            const auto& b = entries[i];
            const int key = mul(t1,b.inverse_first)*prime + mul(t2,b.inverse_second);
            for (int j=head[key]; j>i; j=entries[j].next) {
                const auto& c = entries[j];
                bool overlap = false;
                for (int x : b.block)
                    if (std::find(c.block.begin(),c.block.end(),x)!=c.block.end()) overlap=true;
                if (overlap) continue;
                ++candidates;
                if (check(b,c.block,z) && check(c,b.block,z)) ++survivors;
            }
        }
    }
    std::cout << "prime " << prime << ", candidates " << candidates
              << ", survivors " << survivors << "\n";
    return survivors != 0;
}
