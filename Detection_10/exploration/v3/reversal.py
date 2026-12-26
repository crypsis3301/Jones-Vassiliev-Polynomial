"""Exact checks for REVERSAL.md. Python 3.10+, standard library only.

Words run from top to bottom. The Temperley--Lieb calculation strips
A**writhe, so its generators are 1 + x**sign e_i with x = A**-2.
"""
from collections import Counter, defaultdict
from itertools import combinations, permutations, product


def require(ok, what):
    if not ok:
        raise ArithmeticError(what)


def inverse(word):
    return [-g for g in reversed(word)]


def comm(a, b):
    return a + b + inverse(a) + inverse(b)


def inputs():
    # Same W,Z as ../v2/FIVE.md and ../../math_explorer/compatibility.py
    a = [-1, 2, 1, 3, -2, -3] * 4
    b = [2,2,1,-2,-2,-3,-3,2,-1,-1,-1,-2,3,-2,1,2,2,-3,-3,-1,-2,-2,
         1,-2,-2,1,3,-2,3,2,2,2,1,-2,3,-2,1,-2,-2,1,3,3,2,-3]
    alpha = ('1213221313222131221312213131232112322131232213132221312213'
             '1222131232213123221312321131313221312213122213221313212131'
             '3212131232113221332213322131232113212131321213132213222131')
    c = inverse([1,2,3,1,2,1])*29 + list(map(int, alpha))
    w = comm(comm(comm(a, [1, -3]), b), c + [-s for s in c])
    x = [-3,2,1,1,2,4,4,4,3,2]
    y = [-4,3,2,-1,-1,2,1,1,2,2,1,4,4,4,4,4]
    half = x + inverse(y) + [4,3,2,1,1,2,3,4] + y + inverse(x)
    return w, comm([4], half)


def end_order(word):
    out = list(range(5))
    for g in word:
        i = abs(g)-1
        out[i], out[i+1] = out[i+1], out[i]
    return out


def burau_identity(word):
    # Each matrix entry is a Laurent polynomial as exponent -> coefficient.
    def add(*terms):
        poly = Counter()
        for row, shift, scale in terms:
            for k, v in row.items():
                poly[k+shift] += v*scale
        return {k: v for k, v in poly.items() if v}

    eye = [[{0:1} if i == j else {} for j in range(5)] for i in range(5)]
    mat = [r.copy() for r in eye]
    for g in word:
        i = abs(g)-1
        for row in mat:
            u, v = row[i:i+2]
            if g > 0:
                row[i] = add((u,0,1), (u,1,-1), (v,0,1))
                row[i+1] = add((u,1,1))
            else:
                row[i] = add((v,-1,1))
                row[i+1] = add((u,0,1), (v,0,1), (v,-1,-1))
    return mat == eye


def identity(n):
    return tuple(range(n,2*n)) + tuple(range(n))


def reconnect(m, i, j):
    # Pair i,j together and their old partners together.
    out = list(m)
    out[m[i]], out[m[j]] = m[j], m[i]
    out[i], out[j] = j, i
    return tuple(out)


def tl(word, n, modulus, x=None):
    # Labels 0..n-1 are inputs and n..2n-1 are outputs.
    # Keep all Laurent exponents if x is unspecified.
    state = {(identity(n),0):1}
    for g in word:
        i = n+abs(g)-1
        sign = 1 if g > 0 else -1
        step = defaultdict(int)
        cache = {}

        def put(m, k, value):
            if x is not None:
                value *= pow(x, k, modulus)
                k = 0
            step[m,k] += value

        for (m,k), v in state.items():
            if m[i] == i+1:
                put(m, k+2*sign, -v)
            else:
                put(m, k, v)
                if m not in cache:
                    cache[m] = reconnect(m, i, i+1)
                put(cache[m], k+sign, v)
        state = {k: v % modulus for k,v in step.items() if v % modulus}
    return state


def close_last(m):
    n = len(m)//2
    i, j = n-1, 2*n-1
    loop = m[i] == j
    if not loop:
        m = reconnect(m, i, j)
    return tuple(k-(k>i) for k in (m[:i] + m[i+1:j])), loop


def matrix(word):
    # Normalized tangle at A=2 in F_11. First coordinate is the scalar
    # quotient. The 2 by 2 block uses cup positions 12 and 23.
    p, A = 11, 2
    x = pow(A, -2, p)
    d = (-x-pow(x,-1,p)) % p
    low = {
        identity(3): (1,0,0,1),
        (1,0,5,4,3,2): (d,1,0,0),
        (3,2,1,0,5,4): (0,0,1,d),
        (1,0,3,2,5,4): (1,d,0,0),
        (5,2,1,4,3,0): (0,0,d,1),
    }
    writhe = sum(1 if g > 0 else -1 for g in word)
    factor = pow(-A**2, -writhe, p)
    out = [0]*5
    for (m,_), v in tl(word, 5, p, x).items():
        m, a = close_last(m)
        m, b = close_last(m)
        scale = v * factor * d**(a+b)
        entry = (int(m == identity(3)),) + low[m]
        out = [(u+scale*e) % p for u,e in zip(out,entry)]
    return out


def jones_at_two(X, Y):
    s,l,m,n,r = matrix(X)
    t,o,u,v,w = matrix(Y)
    x,y,z = (l+r)%11, (o+w)%11, (l*o+m*v+n*u+r*w)%11
    a,b = (l*r-m*n)%11, (o*w-u*v)%11
    c = (x*y*z - a*y*y - b*x*x + a*b)%11
    data = (s,t,x,y,z,a,b,c)
    value = (3*(s*t)**3 + z*c) % 11
    return data, value


def mul(a,b):
    return tuple(a[i] for i in b)


def conjugate(g,h):
    return mul(mul(g,h), tuple(g.index(i) for i in range(5)))


def color_tables():
    group = [g for g in permutations(range(5))
             if sum(i>j for i,j in combinations(g,2)) % 2 == 0]
    C = sorted({conjugate(g,(1,2,3,4,0)) for g in group})
    require(len(C) == 12, "color class")
    relabel = [tuple(C.index(conjugate(g,h)) for h in C) for g in group]
    pos = [(C.index(conjugate(a,b)),i) for i,a in enumerate(C) for b in C]
    neg = [None]*144
    for i,(a,b) in enumerate(pos):
        neg[12*a+b] = divmod(i,12)
        j = i
        for _ in range(30):
            u,v = pos[j]
            j = 12*u+v
        require(i == j, "30th power of a crossing on colors")
    return relabel, pos, neg


def relations(words):
    relabel, pos, neg = color_tables()
    moves = [[(abs(g)-1, pos if g>0 else neg) for g in w] for w in words]
    out = [defaultdict(list) for _ in words]
    # Simultaneous conjugation preserves the action and the closing condition.
    # Evaluate once per orbit. A set of full 5-tuples avoids overcounting
    # stabilizers while retaining distinct choices of internal colors.
    seen = set()
    for rest in product(range(12),repeat=4):
        top = (0,) + rest
        if top in seen:
            continue
        copies = {tuple(g[a] for a in top):g for g in relabel}
        seen.update(t for t in copies if t[0] == 0)
        for steps, edges in zip(moves,out):
            b = list(top)
            for i,table in steps:
                b[i],b[i+1] = table[12*b[i]+b[i+1]]
            if tuple(b[3:]) == top[3:]:
                for t,g in copies.items():
                    edges[t[:3]].append(tuple(g[a] for a in b[:3]))
    return out


def counts(seq):
    fixed = {}
    for i,j in product(range(12),repeat=2):
        initial = (0,i,j)
        state = {initial:1}
        for R in seq:
            nxt = Counter()
            for a,number in state.items():
                for b in R.get(a,()):
                    nxt[b] += number
            state = nxt
        if state[initial]:
            fixed[initial] = state[initial]
    return fixed


def main():
    W,Z = inputs()
    D = comm(W,Z)
    H = comm(D,[1]*15)
    require((len(W),len(Z),len(D),len(H)) == (1776,122,3796,7622), "lengths")
    require(end_order(D) == list(range(5)), "D purity")
    require(burau_identity(Z), "Burau over the Laurent ring")
    require(tl(W,4,30) == {(identity(4),0):1}, "W in TL4 modulo 30")
    X = [1,2,1,-1] + H + [1,3,4]
    Y = [-2,-1,-1,1] + H + [-1,3,4]
    require(end_order(X) == [2,1,3,4,0], "X permutation")
    require(end_order(Y) == [0,2,3,4,1], "Y permutation")
    data,value = jones_at_two(X,Y)
    require(data == (1,4,5,6,0,7,10,8) and value == 5, "Jones specialization")
    print("Burau and TL checks passed. (s,t,x,y,z,a,b,c) =",data)
    print("Common V at A=2 modulo 11 =",value)
    x,y = relations((X,Y))
    sizes = tuple(sum(map(len,r.values())) for r in (x,y))
    require(sizes == (1908,1908), "relation sizes")
    first = counts((y,x,y,y,x,x))
    second = counts((y,x,x,y,y,x))
    require(first == {(0,0,0):1}, "first closure")
    require(second == {**first, **{(0,9,b):1 for b in (1,2,5,7,8)}}, "second closure")
    print("Relation sizes with multiplicity =",sizes)
    print("YXYYXX fixed with first color 0 =",first)
    print("YXXYYX fixed with first color 0 =",second)


if __name__ == "__main__":
    main()
