"""Finite check for Finite-type invariants and extremal knot shadows."""
from collections import Counter
from itertools import combinations, permutations, product
from math import comb, prod
import numpy as np

def bases(r):
    pairs = list(combinations(range(r), 2))
    seen = set()
    for mask in range(1 << len(pairs)):
        if mask in seen:
            continue
        B = np.zeros((r, r), dtype=np.int64)
        for k, (i, j) in enumerate(pairs):
            B[i,j] = B[j,i] = (mask >> k) & 1
        for p in permutations(range(r)):
            seen.add(sum(int(B[p[i],p[j]]) << k
                         for k, (i,j) in enumerate(pairs)))
        eye = np.eye(r, dtype=np.int64)
        R = np.hstack((B, eye))
        for j in range(r):
            piv = [i for i in range(j,r) if R[i,j]]
            if not piv:
                break
            R[[j,piv[0]]] = R[[piv[0],j]]
            for i in range(r):
                if i != j and R[i,j]:
                    R[i] ^= R[j]
        else:
            D = R[:,r:]
            assert np.array_equal(B @ D % 2, eye)
            yield B,D
    assert len(seen) == 1 << len(pairs)

def test(A, margins):
    _, J, mult = np.unique(A, axis=0, return_index=True,
                            return_counts=True)
    m = list(map(int, mult))
    if max(m) > 14 or ((A @ A) * (1-A) % 2).any():
        return 0
    G = A[np.ix_(J,J)]
    k = len(m)
    E = [(i,j) for i,j in combinations(range(k),2) if G[i,j]]
    def sums(I=()):
        return product(*([0] if i in I else range(-t,t+1,2)
                         for i,t in enumerate(m)))
    def Q(x):
        return sum(x[i]*x[j] for i,j in E)
    H = Counter()
    for x in sums():
        H[Q(x)] += prod(comb(t,(t+s)//2) for t,s in zip(m,x))
    assert sum(H.values()) == 2**len(A)
    q, top = H.most_common(1)[0]
    half = 2**(len(A)-1)
    if top >= half:
        assert all(H[b] < half for b in H if b != q)
        sets = [I for r in range(k+1)
                for I in combinations(range(k),r)
                if not any(i in I and j in I for i,j in E)]
        count = sum(prod(2**m[i]-1 for i in I) for I in sets)
        I = max(sets, key=lambda T: sum(m[i] for i in T))
        assert {Q(x) for x in sums(I)
                if all((G @ x)[i] == 0 for i in I)} == {q}
        assert count <= top and top - count < half
        margins.append(half - top + count)
    return 1

def verify(r):
    X = np.array(list(product(range(2), repeat=r)), dtype=np.int64)
    L = np.array(list(product(range(4), repeat=r)), dtype=np.int64)
    linear = L @ X.T
    shifts = np.array([((L+v)%4) @ (4**np.arange(r)[::-1])
                       for v in X])
    depth, margins = Counter(), []
    def visit(cols, M):
        n = r + len(cols)
        assert n <= 24
        depth[len(cols)] += 1
        V = X[list(cols)]
        A = np.block([[B,V.T], [V,V @ D @ V.T % 2]])
        total = test(A, margins)
        first = cols[-1] if cols else 1
        nextM = M + M[shifts[first:]]
        for j in np.flatnonzero(nextM.max(axis=1) >= 2**n):
            v = first + int(j)
            if cols.count(v) < 14:
                total += visit(cols + (v,), nextM[j])
        return total
    nb = nt = 0
    for B,D in bases(r):
        nb += 1
        h = ((X @ B) * X).sum(axis=1) // 2
        R = (linear+h) % 4
        M = np.max([(R==j).sum(axis=1) for j in range(4)], axis=0)
        if max(M) >= 2**(r-1):
            nt += visit((), M)
    print(r,nb,nt,len(margins),min(margins))
    print([depth[i] for i in range(max(depth)+2)])

if not __debug__:
    raise RuntimeError("Enable assertions")
verify(4)
verify(6)
