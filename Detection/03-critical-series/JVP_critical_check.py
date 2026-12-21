#!/usr/bin/env python3
"""Check all sign assignments for two closed 3-braid shadows.

Python 3.10+, standard library only. No knot recognition library.
Kauffman state sum for the Jones polynomial and a search for explicit
braid-relation and free reduction certificates of the unknot.
"""
from collections import deque
from math import comb

SHORT = (2,1,2,-1,-1,2)
LONG = (1,1,1,2,1,1,2,-1,-1,-2,-2,-2)


def traversal(word):
    """Crossing labels starting at the left strand. Indices are zero-based."""
    s = 1
    visits = []
    for _ in range(3):
        for i, letter in enumerate(word):
            a = abs(letter)
            if s in (a,a+1):
                s = 2*a+1-s
                visits.append(i)
        if s == 1:
            break
    assert len(visits) == 2*len(word)
    return visits


def interlacements(visits):
    n = len(visits)//2
    pos = [[j for j,x in enumerate(visits) if x == i] for i in range(n)]
    return [{j for j,(p,q) in enumerate(pos) if (a < p < b) != (a < q < b)}
            for a,b in pos]


def max_independent(edges):
    """All inclusion-maximal independent sets as masks."""
    incidence = [sum(1<<j for j in row) for row in edges]
    for I in range(1<<len(edges)):
        if all(bool(I & v) != bool(I & (1<<i)) for i,v in enumerate(incidence)):
            yield I


def face_union(test, directions):
    ans = set()
    for mask in directions:
        for x in test:
            if x & mask:
                continue
            face = {x}
            for i in range(mask.bit_length()):
                if mask & (1<<i):
                    face |= {v | (1<<i) for v in face}
            if face <= test:
                ans.update(face)
    return ans


def loops(word, state):
    """Number of circles in a smoothed braid closure.

    At a level with bit 0 connect vertically, and with bit 1 use a cap
    and a cup at adjacent positions. The final layer is identified with
    the first, implementing the closure.
    """
    n = len(word)
    parent = list(range(3*n))
    def find(x):
        while parent[x] != x:
            x = parent[x]
        return x
    def join(a,b):
        parent[find(a)] = find(b)
    for i,letter in enumerate(word):
        left = abs(letter)-1
        top = 3*i
        bot = 3*((i+1)%n)
        if state & (1<<i):
            join(top+left,top+left+1)
            join(bot+left,bot+left+1)
            join(top+2-2*left,bot+2-2*left)
        else:
            for x in range(3):
                join(top+x,bot+x)
    return len({find(x) for x in range(3*n)})


def add_shift(P,p,Q,q):
    d = {a+p:c for a,c in P.items()}
    for a,c in Q.items():
        d[a+q] = d.get(a+q,0)+c
    return {a:c for a,c in d.items() if c}


def all_jones(word):
    """Apply a product of two-by-two bracket matrices to the loop counts."""
    n = len(word)
    data = []
    for bits in range(1<<n):
        k = loops(word,bits)-1
        data.append({4*i-2*k:(-1)**k*comb(k,i) for i in range(k+1)})
    for i in range(n):
        bit = 1<<i
        for j in range(1<<n):
            if j & bit:
                continue
            a,b = data[j],data[j|bit]
            data[j] = add_shift(a,1,b,-1)
            data[j|bit] = add_shift(a,-1,b,1)
    for bits,P in enumerate(data):
        w = n-2*bits.bit_count()
        assert all((3*w-k)%4 == 0 for k in P)
        V = {(3*w-k)//4:(-1)**w*c for k,c in P.items()}
        assert sum(V.values()) == 1 and sum(k*c for k,c in V.items()) == 0
        yield V


def substitutions():
    # A cyclic shift of the braid relator, or its inverse, is trivial.
    # Replace the first three letters by the inverse of the last three.
    rel = (1,2,1,-2,-1,-2)
    def inv(w):
        return tuple(-v for v in reversed(w))
    return {w[:3]:inv(w[3:]) for t in (rel,inv(rel)) for i in range(6)
            for w in [t[i:]+t[:i]]}


REWRITE = substitutions()


def reduces(word):
    """Certify an unknot by cyclic conjugation, cancellations and braid moves."""
    def cyclic(w):
        return min((w[i:]+w[:i] for i in range(len(w))),default=())
    seen = {cyclic(word)}
    todo = deque(seen)
    while todo:
        w = todo.popleft()
        if len(w) == 2 and abs(w[0]) != abs(w[1]):
            return True
        for j in range(len(w)):
            t = w[j:]+w[:j]
            possibilities = []
            if len(t)>=2 and t[0] == -t[1]:
                possibilities.append(t[2:])
            if t[:3] in REWRITE:
                possibilities.append(REWRITE[t[:3]]+t[3:])
            for new in possibilities:
                v = cyclic(new)
                if v not in seen:
                    seen.add(v)
                    todo.append(v)
    return False


def check(word):
    n = len(word)
    visits = traversal(word)
    edges = interlacements(visits)
    reached = {0}
    for _ in range(n):
        reached |= set().union(*(edges[i] for i in reached))
    assert len(reached) == n
    V = list(all_jones(word))
    f = [sum(k*k*v for k,v in P.items())//2 for P in V]
    unit = {m for m,P in enumerate(V) if P == {0:1}}
    zero = {m for m,z in enumerate(f) if z == 0}
    flips = sum(1<<i for i,x in enumerate(word) if x<0)
    assert flips in unit and reduces(word)
    for m,x in enumerate(f):
        signs = [1-2*((m>>i)&1) for i in range(n)]
        for i in range(n):
            q = signs[i]*sum(signs[j] for j in edges[i])
            assert 2*(f[m^(1<<i)]-x)==3*q
    neighbors = [f[flips^(1<<i)] for i in range(n)]
    directions = list(max_independent(edges))
    cover = face_union(unit,directions)
    cover2 = face_union(zero,directions)
    assert flips not in cover2
    isolated = {m for m in unit if all(m^(1<<i) not in zero for i in range(n))}
    print(f'{n} crossings, {1<<n} assignments')
    print('  Gauss word:',[x+1 for x in visits])
    print('  u2 of single switches:', neighbors)
    print('  u2 zero, Jones unit, maximal-face Jones coverage, isolated among u2 zeros:',
          len(zero),len(unit),len(cover),len(isolated))
    assert all(reduces(tuple(-abs(x) if m&(1<<i) else abs(x)
                             for i,x in enumerate(word))) for m in unit)
    print('  Every Jones-unit vertex reduced to an unknot by explicit braid moves.')
    if word==SHORT:
        assert unit == zero and len(unit)==36 and len(cover)==32
        assert neighbors == [0,-3,3,-3,-3,0]
    else:
        assert neighbors == [3,3,3,-6,3,3,-3,-6,-6,-3,-3,-3]
        assert flips in isolated
        assert (len(zero),len(unit),len(cover),len(isolated)) == (1244,1172,1062,2)
    assert cover <= cover2


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Enable Python assertions.')
    check(SHORT)
    check(LONG)
    print('All checks passed.')
