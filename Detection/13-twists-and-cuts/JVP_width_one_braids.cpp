// g++ -O3 -std=c++17 JVP_width_one_braids.cpp -o width && ./width
// Exclude three specific ordered pairs of Jones polynomials (V_minus,V_plus)
// for marked crossings in closed four-braid words of length at most 15.
// Uses the Kauffman bracket on TL_4 at t=4 modulo 2147483647.
// The numerical targets are verified by JVP_width_one_check.py.
// The search only rules out a marked crossing *in* the braid word.
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <unordered_set>
#include <vector>

using U = std::uint32_t;
using L = std::uint64_t;
using Pairing = std::array<int,8>;
using State = std::array<U,14>;
constexpr U prime = 2147483647;
constexpr U half = 1073741824;  // 1/2 mod prime
constexpr U delta = 1073741821; // -5/2 mod prime
constexpr U scalar[] = {prime-2, prime-half};
constexpr U local[] = {prime-4, prime-536870912};
constexpr U targets[3][2] = {
    {41581,38557}, {343933092,212338693}, {1910505105,361098782}
};

std::vector<Pairing> basis;
Pairing id = {7,6,5,4,3,2,1,0};
int next_pairing[3][14];
State closure{};

U mul(U a, U b) { return L(a)*b % prime; }
U add(U a, U b) { return (a+b >= prime ? a+b-prime : a+b); }

void enumerate(Pairing p, int i) {
    while (i<8 && p[i]!=-1) ++i;
    if (i==8) {
        basis.push_back(p);
        return;
    }
    for (int j=i+1; j<8 && p[j]==-1; j+=2) {
        // A chord may not skip over a pre-existing right endpoint.
        if (j>i+1 && p[j-1]!=-1) break;
        auto q=p;
        q[i]=j; q[j]=i;
        enumerate(q,i+1);
    }
}

int index(const Pairing& p) {
    for (int j=0;j<14;j++) if (p==basis[j]) return j;
    std::abort();
}

void prepare() {
    Pairing p;
    p.fill(-1);
    enumerate(p,0);
    assert(basis.size()==14);
    for (int j=0;j<14;j++) {
        p=basis[j];
        bool seen[8]={};
        int loops=0;
        for (int i=0;i<8;i++) if(!seen[i]) {
            ++loops;
            for (int k=i; !seen[k]; k=id[p[k]]) {
                seen[k]=seen[p[k]]=true;
            }
        }
        closure[j]=1;
        for (int k=1;k<loops;k++) closure[j]=mul(closure[j],delta);
        for (int i=0;i<3;i++) {
            auto q=p;
            if (p[i]!=i+1) {
                q[p[i]]=p[i+1]; q[p[i+1]]=p[i];
                q[i]=i+1; q[i+1]=i;
            }
            // If already paired, the cap-cup creates a loop.
            next_pairing[i][j]=index(q);
        }
    }
}

// Even letters are positive, odd letters negative. The writhe-normalized
// generator is -sqrt(t) I - t e_i, or its inverse. On an existing cup
// the scalar becomes 8 or 1/8. Here e_i^2 = delta e_i.
State extend(const State& a, int c) {
    State out{};
    int i=c/2, s=c%2;
    for (int j=0;j<14;j++) {
        int k=next_pairing[i][j];
        if (k==j) out[j]=add(out[j],mul(a[j],s?268435456:8));
        else {
            out[j]=add(out[j],mul(a[j],scalar[s]));
            out[k]=add(out[k],mul(a[j],local[s]));
        }
    }
    return out;
}

State pullback(const State& row, int c) {
    State out{};
    for (int j=0;j<14;j++) {
        State u{};
        u[j]=1;
        auto v=extend(u,c);
        for (int k=0;k<14;k++) out[j]=add(out[j],mul(row[k],v[k]));
    }
    return out;
}

U dot(const State& row, const State& a) {
    L val=0;
    for (int j=0;j<14;j++) {
        val+=L(row[j])*a[j];
        if ((j&3)==3) val%=prime;
    }
    return val%prime;
}

struct Hash {
    std::size_t operator()(const State& a) const {
        L h=0;
        for (auto k:a) h=h*34359738337ULL+k;
        return h;
    }
};
using Level = std::unordered_set<State,Hash>;
struct Test {State negative, positive;};
L tested=0, matches=0;
void check(const State& a,const Test& t) {
    ++tested;
    auto g=dot(t.negative,a);
    for (auto& pair:targets) if (g==pair[0] && dot(t.positive,a)==pair[1]) ++matches;
}

int main() {
    prepare();
    State unit{};
    unit[index(id)]=1;
    for (int i=0;i<6;i++) {
        for (int j=0;j<14;j++) {
            State a{};
            a[j]=1;
            assert(extend(extend(a,i),i^1)==a);
        }
    }
    // Cycle the marked letter to the front. Reversing the braid indices
    // by conjugation reduces the marked index to 1 or 2.
    std::vector<Test> single, extended;
    for (int c:{0,2}) {
        Test t{pullback(closure,c+1),pullback(closure,c)};
        single.push_back(t);
        for (int a=0;a<6;a++) for (int b=0;b<6;b++) {
            extended.push_back({pullback(pullback(t.negative,a),b),
                                pullback(pullback(t.positive,a),b)});
        }
    }
    // Positive control. Mark the initial Y in YxYxZ, a stabilization
    // of a figure-eight diagram with positive resolution the unknot.
    State control=unit;
    for (int c:{5,0,3,0}) control=extend(control,c);
    assert(dot(single[1].negative,control)==1744830476);
    assert(dot(single[1].positive,control)==1);

    // A four-braid knot has odd word length. Search even suffix lengths.
    // Keep parity as part of the state. In the undirected Cayley graph
    // with parity, neighbors' distances from the identity differ by one.
    // Hence only the previous layer needs exclusion when forming the next.
    Level previous, current={unit};
    for (int length=0;length<=12;length++) {
        if (length%2==0)
            for (auto& a:current) for (auto& t:single) check(a,t);
        std::cout<<"Suffix length "<<length<<" new states "<<current.size()
                 <<" cumulative tests "<<tested<<" matches "<<matches<<std::endl;
        if (length==12) break;
        Level next;
        next.reserve(current.size()*3+12);
        for (auto& a:current) for (int c=0;c<6;c++) {
            auto b=extend(a,c);
            if (previous.count(b)==0) next.insert(b);
        }
        previous=std::move(current);
        current=std::move(next);
    }
    // The last 12 letters of a suffix of length 14 either have a shorter
    // even representative, already covered, or lie in the current layer.
    for (auto& a:current) for (auto& t:extended) check(a,t);
    std::cout<<"Through 15 letters: "<<tested<<" tests and "<<matches<<" matches.\n";
    return matches?1:0;
}
