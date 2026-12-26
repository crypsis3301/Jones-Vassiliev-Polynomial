// Negative test for short projective paths. Equality of keys checks all five
// coordinates, so hash collisions cannot alter the answer.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <unordered_set>
#include <vector>

using State = std::array<std::uint16_t, 5>;
using Layer = std::vector<State>;
constexpr int P = 65521;
constexpr int t = 3;
std::array<int, P> inverse{};

int residue(std::int64_t a) {
    int b = a % P;
    return b < 0 ? b + P : b;
}

State scaled(State x, int s) {
    for (auto &a : x) a = residue(std::int64_t(a) * s);
    if (x[0] > x[1]) std::swap(x[0], x[1]);
    std::sort(x.begin() + 2, x.end());
    return x;
}

// Divide by the sum, which is invariant under both coordinate permutations.
// If the sum vanishes, try every nonzero coordinate as a denominator.
State projective(const State &x) {
    int sum = residue(x[0] + x[1] + x[2] + x[3] + x[4]);
    if (sum) return scaled(x, inverse[sum]);
    State best{};
    best.fill(P);
    for (auto a : x) if (a) best = std::min(best, scaled(x, inverse[a]));
    assert(best[0] != P);
    return best;
}

State step(State x, int b, int i, bool backwards) {
    int s = x[2] + x[3] + x[4] - x[i];
    if (backwards) {
        x[b] = residue(-std::int64_t(inverse[t]) * x[b] - s);
        x[i] = residue(-std::int64_t(inverse[t]) * (x[i] + x[1 - b]));
    } else {
        x[b] = residue(-t * (x[b] + s));
        x[i] = residue(-t * x[i] - x[1 - b]);
    }
    return x;
}

struct Hash {
    std::size_t operator()(const State &v) const {
        std::size_t h = 0;
        for (auto a : v) h = h * 1000003u + a;
        return h;
    }
};
using Ball = std::unordered_set<State, Hash>;

std::uint16_t evaluate(std::initializer_list<int> coefficients) {
    int value = 0;
    for (auto i = coefficients.end(); i != coefficients.begin(); )
        value = residue(t * value + *--i);
    return value;
}

int main() {
    inverse[1] = 1;
    for (int i = 2; i < P; ++i) {
        inverse[i] = residue(-std::int64_t(P / i) * inverse[P % i]);
        assert(residue(std::int64_t(i) * inverse[i]) == 1);
    }
    auto a = evaluate({0, 3, -12, 24, -30, 24, -12, 3});
    auto h = evaluate({1, -3, 3, 0, -3, 3});
    auto g = evaluate({-1, 4, -6, 4, 1, -4, 3, -1});
    State starts[2] = {projective({0,1,0,0,0}), projective({a,h,g,g,g})};
    int depths[2] = {12, 9};
    Ball seen[2];
    assert(starts[0] != starts[1]);
    for (int side : {0,1}) {
        Layer front{starts[side]};
        seen[side].insert(starts[side]);
        std::cout << (side ? "w" : "v") << " 1";
        for (int depth = 1; depth <= depths[side]; ++depth) {
            Layer next;
            for (auto x : front) for (int b : {0,1})
                for (int i : {2,3,4}) for (bool backwards : {false,true}) {
                    auto y = step(x,b,i,backwards);
                    assert(step(y,b,i,!backwards) == x);
                    y = projective(y);
                    if (seen[side].insert(y).second) next.push_back(y);
                }
            std::cout << ' ' << next.size() << std::flush;
            front.swap(next);
        }
        std::cout << '\n';
    }
    for (auto x : seen[1]) {
        if (seen[0].count(x)) {
            std::cout << "Overlapping balls. The specialization is inconclusive.\n";
            return 1;
        }
    }
    std::cout << "Disjoint through total length " << depths[0] + depths[1] << '\n';
}
