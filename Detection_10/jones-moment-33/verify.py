"""Independent finite-field witnesses for the three four-braid examples.

Only input words come from 86ed3865/01-applications/JVP_check.py.
The field F_p[x]/(x^d + a*x^k + b) uses base-p coefficients, units digit
first. Here t = x^2. In the two-state representation take D = diag(-x,-1/x)
and E = [[-x,1],[1,-1/x]] on 01,10, zero on 00,11. These satisfy the
Temperley--Lieb relations, Tr(D)=delta and Tr_2((I tensor D)E)=I. Hence
Tr(D^tensor n * braid) gives the bracket with every circle worth delta
for generators R = I+xE after removing the overall A powers.

The two-strand Jones--Wenzl projector has image ker E, spanned by
00, 01 + x*10, 11. On this subspace the internal generator R acts as I.
Double each crossing and insert -2*w internal crossings on one pair
to zero the framing of the knot. The resulting writhe is 2*w, so the
remaining normalization is x^(2*w). The trace weight per projected pair
is diag(t,1,1/t), with total delta^2-1. Dividing by this total gives
the reduced J3. The code checks subspace preservation and inverse actions.

An additional calculation uses only planar matchings of 16 endpoints,
closing the unprojected zero-framed cable and subtracting the trivial
summand. It does not use the tensor representation.
"""

import sys
from functools import cache
from itertools import product
from pathlib import Path
from runpy import run_path


class Field:
    def __init__(self, p, d, a, k, b):
        q = p**d
        self.x = x = p
        self.q = q
        self.p = p
        digits = [[i//p**j % p for j in range(d)] for i in range(q)]

        def pack(c):
            return sum((z % p)*p**j for j, z in enumerate(c))

        def times(u, v):
            c = [0]*(2*d-1)
            for i, r in enumerate(u):
                for j, s in enumerate(v):
                    c[i+j] += r*s
            for j in range(2*d-2, d-1, -1):
                c[j-d+k] -= c[j]*a
                c[j-d] -= c[j]*b
            return pack(c[:d])

        self.add = [[pack(i+j for i,j in zip(u,v)) for v in digits] for u in digits]
        self.mul = [[times(u,v) for v in digits] for u in digits]
        self.neg = [pack(-i for i in u) for u in digits]
        # Every nonzero element has an inverse, checking the modulus.
        self.inv = [None]+[r.index(1) for r in self.mul[1:]]
        self.t = self.mul[x][x]
        self.delta = self.neg[self.add[x][self.inv[x]]]
        assert self.delta and self.add[self.add[1][self.t]][self.inv[self.t]]

    def power(self, z, n):
        y = 1
        for _ in range(n % (self.q-1)):
            y = self.mul[y][z]
        return y


def generators(f, color):
    """Return both signs of the adjacent generator in the projected basis."""
    x, add, mul = f.x, f.add, f.mul
    if color == 2:
        vectors = [{(0,):1}, {(1,):1}]
        steps = [0]
    else:
        vectors = [{(0,0):1}, {(0,1):1, (1,0):x}, {(1,1):1}]
        steps = [1,0,2,1]
    pairs = list(product(range(color), repeat=2))
    basis = {ij: {u+v:mul[r][s] for u,r in vectors[ij[0]].items()
                  for v,s in vectors[ij[1]].items()} for ij in pairs}
    out = {1:{}, -1:{}}
    for sign, z in [(1,x), (-1,f.inv[x])]:
        r = add[1][f.neg[mul[z][z]]]
        for ij in pairs:
            state = basis[ij]
            for i in steps:
                nxt = {}
                for u, c in state.items():
                    v = u[:i]+(u[i+1],u[i])+u[i+2:]
                    if u == v:
                        nxt[u] = c
                    else:
                        nxt[v] = add[nxt.get(v,0)][mul[z][c]]
                        if u[i] == (sign < 0):
                            nxt[u] = add[nxt.get(u,0)][mul[r][c]]
                state = {u:c for u,c in nxt.items() if c}
            col = {kl:state.get(min(basis[kl]),0) for kl in pairs}
            col = {kl:c for kl,c in col.items() if c}
            assert all(sum(kl) == sum(ij) for kl in col)
            assert {u:mul[c][v] for kl,c in col.items()
                    for u,v in basis[kl].items()} == state
            out[sign][ij] = col
    for ij in pairs:
        chk = dict.fromkeys(pairs, 0)
        for kl,a in out[1][ij].items():
            for mn,b in out[-1][kl].items():
                chk[mn] = add[chk[mn]][mul[a][b]]
        assert {u:c for u,c in chk.items() if c} == {ij:1}
    return out


def evaluate(f, color, word, n=4):
    add, mul = f.add, f.mul
    gen = generators(f, color)
    wr = sum(1 if i>0 else -1 for i in word)
    # Each crossing preserves the sum of basis indices. Compute the trace
    # separately on each weight space. Matrices store source indices by row.
    basis = list(product(range(color), repeat=n))
    tr = 0
    for weight in range(n*(color-1)+1):
        block = [u for u in basis if sum(u) == weight]
        ids = {u:j for j,u in enumerate(block)}
        moves = {}
        for s in set(word):
            i = abs(s)-1
            g = gen[1 if s>0 else -1]
            moves[s] = [[(ids[u[:i]+v+u[i+2:]],mul[c])
                         for v,c in g[u[i:i+2]].items()] for u in block]
        trace = 0
        for j in range(len(block)):
            row = [0]*len(block)
            row[j] = 1
            for s in word:
                nxt = [0]*len(block)
                for c, terms in zip(row,moves[s]):
                    if c:
                        for k, times in terms:
                            nxt[k] = add[nxt[k]][times[c]]
                row = nxt
            trace = add[trace][row[j]]
        scale = f.power(f.neg[f.x], n*(color-1)-2*weight)
        tr = add[tr][mul[scale][trace]]
    norm = f.delta if color == 2 else add[mul[f.delta][f.delta]][f.neg[1]]
    return mul[mul[tr][f.power(f.neg[f.x],(color-1)*wr)]][f.inv[norm]]


@cache
def planar(start, stop):
    """Noncrossing matchings of the interval [start, stop), in cyclic order."""
    if start == stop:
        return [()]
    return [(j,)+inside+(start,)+outside
            for j in range(start+1,stop,2)
            for inside in planar(start+1,j)
            for outside in planar(j+1,stop)]


@cache
def tl8():
    """Top endpoints 0..7, bottom 15..8, both listed left to right."""
    ids = {p:i for i,p in enumerate(planar(0,16))}
    assert len(ids) == 1430
    ident = tuple(reversed(range(16)))
    moves = {}
    for index in range(1,8):
        i,j = 16-index,15-index
        moves[index] = []
        for k,p in enumerate(ids):
            if p[i] == j:
                moves[index].append((k,k,True))
            else:
                q = list(p)
                q[p[i]],q[p[j]],q[i],q[j] = p[j],p[i],j,i
                moves[index].append((k,ids[tuple(q)],False))
    loops = []
    for p in ids:
        unseen = set(range(16))
        count = 0
        while unseen:
            i = min(unseen)
            count += 1
            while i in unseen:
                unseen.remove(i)
                unseen.remove(p[i])
                i = ident[p[i]]
        loops.append(count)
    assert loops[ids[ident]] == 8
    return ids[ident],moves,loops


def parallel(f, word):
    """Evaluate delta V of the two-parallel and extract J3 without projectors."""
    start,moves,loops = tl8()
    w = sum(1 if s>0 else -1 for s in word)
    cable = []
    for s in word:
        r = 1 if s>0 else -1
        cable.extend((2*s,2*s-r,2*s+r,2*s))
    cable.extend([-1 if w>0 else 1]*(2*abs(w)))
    assert sum(1 if s>0 else -1 for s in cable) == 2*w
    add,mul = f.add,f.mul
    steps = {}
    for s in set(cable):
        x = f.x if s>0 else f.inv[f.x]
        steps[s] = [(i,j,mul[mul[x][f.delta] if loop else x])
                    for i,j,loop in moves[abs(s)]]
    state = [0]*len(loops)
    state[start] = 1
    for s in cable:
        nxt = state.copy()
        for i,j,times in steps[s]:
            nxt[j] = add[nxt[j]][times[state[i]]]
        state = nxt
    tr = 0
    for c,k in zip(state,loops):
        tr = add[tr][mul[c][f.power(f.delta,k)]]
    normalized = mul[tr][f.power(f.neg[f.x],2*w)]
    dim = add[mul[f.delta][f.delta]][f.neg[1]]
    return mul[add[normalized][f.neg[1]]][f.inv[dim]]


def main():
    assert __debug__
    archive = Path(sys.argv[1]) if len(sys.argv)>1 else (
        Path(__file__).resolve().parents[2])
    data = run_path(str(archive/'01-applications'/'JVP_check.py'))
    for p,d,a,k,b in [(2,5,1,2,1), (3,3,-1,1,-1), (5,3,1,1,1)]:
        f = Field(p,d,a,k,b)
        print(f'GF({p}^{d}), x^{d} {a:+}*x^{k} {b:+} = 0, t=x^2, base-{p} encoding')
        for color in [2,3]:
            for word in [[1,2,3], [2,1,3], [-1,-2,-3], [1,-2,3]]:
                assert evaluate(f,color,word) == 1
        t = f.t
        assert evaluate(f,2,[1,1,1],2) == f.add[t][f.add[f.power(t,3)][f.neg[f.power(t,4)]]]
        # Trefoil via the ordinary zero-framed two-parallel, with no
        # projection at all. delta V(parallel) = 1+(delta^2-1) J3.
        cable = evaluate(f,2,[2,1,3,2]*3+[-1]*6)
        j3 = evaluate(f,3,[1,1,1],2)
        dim = f.add[f.mul[f.delta][f.delta]][f.neg[1]]
        assert f.mul[f.delta][cable] == f.add[1][f.mul[dim][j3]]
        for m,ending in [(5,'P'), (6,'Q'), (30,'P')]:
            if m % p:
                continue
            word = data[f'W{m}']+data[ending]
            perm = list(range(4))
            for s in word:
                i = abs(s)-1
                perm[i],perm[i+1] = perm[i+1],perm[i]
            assert len({0,perm[0],perm[perm[0]],perm[perm[perm[0]]]}) == 4
            v, j = (evaluate(f,c,word) for c in (2,3))
            assert v == 1 and j != 1
            verify_jones(word,p)
            assert parallel(f,word) == j
            print(f'  W{m}{ending} length={len(word)} V=1 (coefficientwise) '
                  f'J3(x^2)={j} (tensor and planar traces)',
                  flush=True)


def verify_jones(word, p):
    """Check delta*V = delta as Laurent polynomials over F_p.

    Reduce mod x^L-1. If there are a positive and b negative crossings,
    the weighted, normalized trace has exponents in [w-2b-4, w+2a+4].
    This contains +/-1 here (w=3) and has width < L, so no collisions.
    Bit e of mask i says the coefficient of x^e is i (indices mod L).
    """
    w = sum(1 if s>0 else -1 for s in word)
    assert w == 3
    L = 2*len(word)+9
    full = (1<<L)-1
    zero = [full]+[0]*(p-1)
    one = [full-1,1]+[0]*(p-2)

    def shift(u, r):
        r %= L
        return [((bits<<r)&full) | (bits>>(L-r)) for bits in u]

    def combine(u, v, sign):
        out = [0]*p
        for i,a in enumerate(u):
            for j,b in enumerate(v):
                out[(i+sign*j)%p] |= a & b
        return out

    # For the positive generator on (01,10) the new entries are
    # ((1-x^2)*u+x*v, x*u). Swap 01,10 and invert x for negative.
    pairs = {}
    for s in set(word):
        i = 4-abs(s)
        pairs[s] = [(u,u^(3<<(i-1))) for u in range(16)
                    if ((u>>(i-1))&3) == (1 if s>0 else 2)]
    trace = zero
    for j in range(16):
        row = [zero]*16
        row[j] = one
        for s in word:
            r = 1 if s>0 else -1
            for a,b in pairs[s]:
                u,v = row[a],row[b]
                if u is zero and v is zero:
                    continue
                row[b] = shift(u,r)
                row[a] = combine(combine(u,shift(u,2*r),-1),shift(v,r),1)
        exponent = 4-2*j.bit_count()+w
        trace = combine(trace,shift(row[j],exponent),(-1)**w)
    assert trace == combine(combine(zero,shift(one,1),-1),shift(one,-1),-1)


if __name__ == '__main__':
    main()
