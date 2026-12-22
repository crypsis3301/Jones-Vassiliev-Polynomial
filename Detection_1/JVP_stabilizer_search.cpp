// Finite part of the free-word test in JVP_stabilizer.tex.
// g++ -O3 -std=c++17 JVP_stabilizer_search.cpp -o search && ./search
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <stdexcept>
#include <vector>

using u64 = std::uint64_t;
using Vec = std::array<unsigned,4>;
using Mat = std::array<Vec,4>;
constexpr unsigned modulus = 1000003;
constexpr int depth_limit = 11;

// Positive letters at t = 2, each scaled by 2t, in the basis used
// for the valuation estimate. The eigenvalues are 2 and 16.
constexpr int positive[3][4][4] = {
    {{10, 0, -12, 6}, {-2, 16, 0, 2}, {0, 0, 2, 0}, {8, 0, -12, 8}},
    {{10, 6, 24, -6}, {8, 8, 0, -8}, {0, 0, 14, 1}, {0, 0, 24, 4}},
    {{16, -12, 0, -12}, {0, 2, 0, 0}, {0, 0, 16, -4}, {0, 0, 0, 2}}
};
constexpr Mat identity = {{{1,0,0,0}, {0,1,0,0}, {0,0,1,0}, {0,0,0,1}}};

unsigned dot(const Vec& v, const Vec& w) {
    u64 n = 0;
    for (int i = 0; i < 4; ++i) n += u64(v[i])*w[i];
    return n % modulus;
}

Vec column(const Mat& m, int j) {
    return {m[0][j], m[1][j], m[2][j], m[3][j]};
}

Mat multiply(const Mat& x, const Mat& y) {
    Mat m{};
    for (int i = 0; i < 4; ++i)
        for (int j = 0; j < 4; ++j)
            m[i][j] = dot(x[i], column(y,j));
    return m;
}

struct Action { Mat forward, backward; };
std::vector<Action> tables[7];

// Encode the letters A,a,B,b,C,c as 0,...,5 with 3 bits each.
// Precompute the action of every block of at most six letters.
void prepare() {
    Mat generators[6];
    for (int l = 0; l < 6; ++l)
        for (int i = 0; i < 4; ++i)
            for (int j = 0; j < 4; ++j) {
                int n = positive[l/2][i][j];
                if (l%2) n = 18*(i == j) - n; // scaled inverse
                generators[l][i][j] = (n+modulus)%modulus;
            }
    for (int l = 0; l < 6; ++l) {
        Mat z = multiply(generators[l], generators[l^1]);
        for (int i = 0; i < 4; ++i)
            for (int j = 0; j < 4; ++j)
                if (z[i][j] != 32*identity[i][j])
                    throw std::logic_error("incorrect meridian inverse");
    }
    tables[0].push_back({identity,identity});
    for (int n = 1; n <= 6; ++n) {
        tables[n].resize(1u << (3*n));
        for (unsigned k = 0; k < tables[n-1].size(); ++k)
            for (unsigned l = 0; l < 6; ++l) {
                const auto& prefix = tables[n-1][k];
                tables[n][8*k+l] = {
                    multiply(prefix.forward, generators[l]),
                    multiply(generators[l^1], prefix.backward)
                };
            }
    }
}

// The image under g of the initial vector, and two equations for g U_C.
struct Test { Vec point, row1, row3; };
Test make_test(u64 word, int length) {
    int n = length/2;
    const auto& h = tables[length-n][word >> (3*n)];
    const auto& k = tables[n][word & ((1u << (3*n))-1)];
    Test a{};
    for (int i = 0; i < 4; ++i) {
        a.point[i] = dot(h.forward[i], column(k.forward, 0));
        a.row1[i] = dot(k.backward[1], column(h.backward, i));
        a.row3[i] = dot(k.backward[3], column(h.backward, i));
    }
    return a;
}

// Each deletion stack has a leading sentinel 1, then two bits per
// surviving letter, with low-bit toggle as inversion. At most 23 bits.
u64 append(u64 stack, unsigned letter) {
    if (stack != 1 && (stack&3) == (letter^1)) return stack >> 2;
    return (stack << 2) | letter;
}

struct Entry { u64 key, word; };
void generate(std::vector<Entry>& all, int left, unsigned last, unsigned first,
              u64 word, u64 omit_a, u64 omit_b) {
    if (!left) {
        u64 deletions = (omit_a << 23) | omit_b;
        all.push_back({(deletions << 3) | first, word});
        return;
    }
    for (unsigned i = 0; i < 6; ++i) if (i != (last^1)) {
        generate(all, left-1, i, last == 6 ? i : first, (word << 3) | i,
                 i < 2 ? omit_a : append(omit_a,i-2),
                 i/2 == 1 ? omit_b : append(omit_b,i < 2 ? i : i-2));
    }
}

void check(const Test& g, const Test& h) {
    if (dot(g.row1,h.point) == 0 && dot(g.row3,h.point) == 0)
        throw std::runtime_error("unresolved modular incidence");
}

void search(int d, u64 expected) {
    std::vector<Entry> all;
    all.reserve(expected);
    generate(all, d, 6, 6, 0, 1, 1);
    if (all.size() != expected) throw std::logic_error("wrong half count");
    std::sort(all.begin(), all.end(), [](const Entry& a, const Entry& b) {
        return a.key < b.key;
    });
    std::vector<Test> bin;
    u64 count = 0;
    for (std::size_t start = 0; start < all.size();) {
        auto end = start+1;
        while (end < all.size() && (all[end].key >> 3) == (all[start].key >> 3)) ++end;
        // Inside one deletion bin, compare different first letters only.
        if (all[start].key != all[end-1].key) {
            bin.clear();
            std::size_t before = 0;
            for (auto i = start; i < end; ++i) {
                if (i != start && all[i].key != all[i-1].key) before = bin.size();
                Test h = make_test(all[i].word,d);
                for (std::size_t j = 0; j < before; ++j) {
                    check(bin[j],h);
                    check(h,bin[j]);
                }
                count += 2*before;
                bin.push_back(h);
            }
        }
        start = end;
    }
    std::cout << "length " << 2*d << "   W words " << count << "   no incidence" << std::endl;
}

int main(int argc, char** argv) {
    int limit = argc > 1 ? std::atoi(argv[1]) : depth_limit;
    if (limit < 1 || limit > depth_limit) return 2;
    prepare();
    u64 expected = 6;
    for (int d = 1; d <= limit; ++d) {
        search(d, expected);
        expected *= 5;
    }
}
