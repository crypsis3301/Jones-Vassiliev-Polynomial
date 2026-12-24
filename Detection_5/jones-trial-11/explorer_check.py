"""Integer verification of the four-crossing example in explorer.md."""
from itertools import combinations
from math import comb

def det(matrix):
    if not matrix:
        return 1
    return sum((-1)**i * x * det([r[:i] + r[i+1:] for r in matrix[1:]])
               for i, x in enumerate(matrix[0]) if x)

# The first four edges are switchable.
edges = [(1,6,1),(2,6,1),(3,6,-1),(4,6,1),
         (1,6,1),(2,6,1),(1,4,1),(2,4,1),
         (1,5,-1),(2,5,-1),(2,5,-1),(3,5,1),(4,5,-1)]

def signed_det(switch):
    L = [[0]*6 for i in range(6)]
    for k,(a,b,s) in enumerate(edges):
        if k in switch:
            s = -s
        L[a-1][a-1] += s
        L[b-1][b-1] += s
        L[a-1][b-1] -= s
        L[b-1][a-1] -= s
    d = det([r[:-1] for r in L[:-1]])
    assert d % 2
    return d if d % 4 == 1 else -d

# Bracket without the global monomial, using delta=-A^2-A^-2.
# For m edges in X and k components, the smoothed diagram has
# 2k - 6 + m circles. Exchange both sign conventions by A -> A^-1.
def span(switch):
    co = {}
    for X in range(1 << len(edges)):
        parts = list(range(7))
        exp = 0
        for j,(a,b,s) in enumerate(edges):
            if not X & (1 << j):
                continue
            u,v = parts[a],parts[b]
            parts = [u if w == v else w for w in parts]
            exp += 2*s*(-1 if j in switch else 1)
        loops = 2*len(set(parts[1:]))-6 + X.bit_count()-1
        for r in range(loops+1):
            power = exp+2*loops-4*r
            co[power] = co.get(power,0)+(-1)**loops*comb(loops,r)
    support = [p for p,w in co.items() if w]
    assert (max(support)-min(support)) % 4 == 0
    return (max(support)-min(support))//4

if __name__ == '__main__':
    for k in range(5):
        for S in combinations(range(4),k):
            d,w = signed_det(S),span(S)
            print(''.join(str(i+1) for i in S) or '-',d,w)
            if k%2==0:
                assert d == 1
            if k==1:
                assert d == [1,5,65,-3][S[0]]
            assert not (w == 0 and d != 1)
