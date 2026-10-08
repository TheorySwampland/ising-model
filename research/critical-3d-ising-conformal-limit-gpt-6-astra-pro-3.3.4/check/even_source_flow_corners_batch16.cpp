#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <map>
#include <stdexcept>
#include <string>
#include <vector>

// Scratch exact Fourier count. This is only the square-free coefficient.
int main(int argc, char **argv) {
    int n = argc > 1 ? std::stoi(argv[1]) : 7;
    if (n < 5 || n > 8) return 2;
    std::vector<std::pair<int,int>> edges;
    for (int i=0;i<n;i++) for (int j=i+1;j<n;j++) edges.push_back({i,j});
    const int m=edges.size();
    // Charges are F_2^2 colours at vertices x,y,b,c,d = 0,1,2,3,4.
    const std::array<std::array<int,5>,8> charges = {{
        {{0,2,2,3,3}}, {{0,2,3,2,3}}, {{0,2,3,3,2}}, {{0,3,3,3,3}},
        {{3,1,2,3,3}}, {{3,1,3,2,3}}, {{3,1,3,3,2}}, {{2,1,3,3,3}}
    }};
    const std::array<int,8> signs = {{1,1,1,-1,-1,-1,-1,1}};
    const int64_t denom=int64_t(1) << (2*(n-1));
    std::map<uint64_t,int64_t> grouped;
    for (uint64_t state=0;state<static_cast<uint64_t>(denom);state++) {
        std::array<int,8> spin{};
        for (int i=0;i<n-1;i++) spin[i]=(state>>(2*i))&3;
        int coefficient=0;
        for (int a=0;a<8;a++) {
            int parity=0;
            for (int i=0;i<5;i++) parity ^= __builtin_parity(spin[i]&charges[a][i]);
            coefficient += parity ? -signs[a] : signs[a];
        }
        if (!coefficient) continue;
        uint64_t eq=0;
        for (int e=0;e<m;e++) if (spin[edges[e].first]==spin[edges[e].second]) eq |= uint64_t(1)<<e;
        grouped[eq]+=coefficient;
    }
    std::vector<std::pair<uint64_t,int64_t>> terms;
    for (auto [key,c]:grouped) if(c) terms.push_back({key,c});
    std::vector<int> free_edges, root_edges(n-1,-1);
    for (int e=0;e<m;e++) {
        auto [u,v]=edges[e];
        if(v==n-1) root_edges[u]=e; else free_edges.push_back(e);
    }
    std::array<int64_t,29> pow3{}; pow3[0]=1;
    for(int i=1;i<=m;i++) pow3[i]=3*pow3[i-1];
    auto evaluate = [&](uint64_t mask) -> int64_t {
        int size=__builtin_popcountll(mask); int64_t value=0;
        for(auto [eq,c]:terms) {
            int k=__builtin_popcountll(eq&mask);
            value += ((size-k)&1 ? -c:c)*pow3[k];
        }
        if(value%denom) throw std::runtime_error("nonintegral Fourier count");
        return value/denom;
    };
    auto edge_mask = [&](std::vector<std::pair<int,int>> chosen) {
        uint64_t mask=0;
        for (auto pair:chosen) {
            if(pair.first>pair.second) std::swap(pair.first,pair.second);
            auto pos=std::find(edges.begin(),edges.end(),pair);
            if(pos==edges.end()) throw std::runtime_error("bad calibration edge");
            mask |= uint64_t(1) << std::distance(edges.begin(),pos);
        }
        return mask;
    };
    // Includes a NEGATIVE, intentionally incompatible degree-boundary example.
    // This detects unsigned conversion before the exact denominator division.
    if(evaluate(edge_mask({{0,4},{1,2},{1,3}})) != -2) return 4;
    if(evaluate(edge_mask({{1,2},{1,3},{1,4}})) != 2) return 5;
    if(evaluate(edge_mask({{0,1},{0,2},{3,4}})) != 0) return 6;
    uint64_t count=uint64_t(1)<<free_edges.size(), zeros=0, pos=0, neg=0;
    int64_t minimum=INT64_MAX, maximum=INT64_MIN;
    std::map<int64_t,uint64_t> histogram;
    for(uint64_t code=0;code<count;code++) {
        uint64_t mask=0; int parity=0;
        for(int i=0;i<(int)free_edges.size();i++) if(code>>i&1) {
            int e=free_edges[i]; mask |= uint64_t(1)<<e;
            parity ^= (1<<edges[e].first)|(1<<edges[e].second);
        }
        for(int i=0;i<n-1;i++) if(((parity>>i)&1) != (i>=1 && i<=4)) mask |= uint64_t(1)<<root_edges[i];
        int64_t value=evaluate(mask);
        minimum=std::min(minimum,value); maximum=std::max(maximum,value);
        if(value<0) {
            neg++;
            std::cout << "negative " << mask << " " << value << "\n";
            return 1;
        }
        if(value==0) zeros++; else pos++;
        histogram[value]++;
    }
    std::cout << "{\"vertices\":"<<n<<",\"complete_edges\":"<<m<<",\"graphs\":"<<count
              <<",\"Fourier_groups\":"<<terms.size()<<",\"positive\":"<<pos<<",\"zero\":"<<zeros
              <<",\"negative\":"<<neg<<",\"min\":"<<minimum<<",\"max\":"<<maximum<<",\"histogram\":[";
    bool first=true; for(auto [v,c]:histogram) { if(!first) std::cout<<","; first=false; std::cout<<"["<<v<<","<<c<<"]"; }
    std::cout<<"]}\n";
}
