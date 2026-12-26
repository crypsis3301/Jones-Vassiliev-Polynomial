"""Braid inputs for the five-strand compatibility theorem.

The four-strand word is transcribed from JVP_check.py in the Jones-Vassiliev
project, revision 86ed3865, 01-applications. The second word is a conjugate
of Bigelow's commutator (math/9904100, p.403). Results are rechecked here.
"""
from collections import Counter
from functools import reduce
from math import gcd, lcm
from .colors import _A5, _act, _mul, _inv

def inverse(word):
    return [-x for x in reversed(word)]


def comm(a, b):
    return list(a)+list(b)+inverse(a)+inverse(b)


def words():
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


def burau_kernel(word, n=5):
    """Check the unreduced Burau action over the full Laurent ring."""
    def col(*terms):
        d = Counter()
        for f, power, sign in terms:
            for k, v in f.items():
                d[k+power] += v*sign
        return {k:v for k,v in d.items() if v}
    eye = [[{0:1} if i==j else {} for j in range(n)] for i in range(n)]
    mat = [row[:] for row in eye]
    for g in word:
        j = abs(g)-1
        for row in mat:
            x, y = row[j:j+2]
            if g>0:
                row[j] = col((x,0,1), (x,1,-1), (y,0,1))
                row[j+1] = col((x,1,1))
            else:
                row[j] = col((y,-1,1))
                row[j+1] = col((x,0,1), (y,0,1), (y,-1,-1))
    return mat == eye


def tl(word, n, modulus=0, x=None):
    """Normalized TL element in x=A^-2. Optional substitution in a finite ring.

    Endpoints 0..n-1 form the bottom. The top has numbers n..2n-1,
    left to right. Right multiplication appends to the top.
    """
    if x is not None and (modulus < 2 or gcd(x, modulus) != 1):
        raise ValueError("Need a unit at the evaluation point")
    identity = tuple(range(n,2*n))+tuple(range(n))
    state = {(identity, 0):1}
    for g in word:
        i = n+abs(g)-1
        s = 1 if g>0 else -1
        new = {}
        def add(pair, k, v):
            if x is not None:
                v *= pow(x, k, modulus)
                k = 0
            key = pair, k
            v += new.get(key,0)
            if modulus:
                v %= modulus
            if v:
                new[key]=v
            else:
                new.pop(key, None)
        diagrams = {}
        for (m,k), value in state.items():
            if m[i] == i+1:
                add(m,k+2*s,-value)
            else:
                add(m,k,value)
                if m not in diagrams:
                    z = list(m)
                    z[m[i]], z[m[i+1]] = m[i+1], m[i]
                    z[i], z[i+1] = i+1, i
                    diagrams[m] = tuple(z)
                add(diagrams[m],k+s,value)
        state = new
    return state


def closed_components(word, n):
    ends = list(range(n))
    for g in word:
        i = abs(g)-1
        ends[i], ends[i+1] = ends[i+1], ends[i]
    return len(cycles(ends))


def cycles(perm):
    seen = set()
    lengths = []
    for j in range(len(perm)):
        if j in seen:
            continue
        i, size = j, 0
        while i not in seen:
            seen.add(i)
            size += 1
            i = perm[i]
        lengths.append(size)
    return sorted(lengths)


def initial():
    a, b, c = (1,2,3,4,0), (1,3,0,4,2), (2,4,3,1,0)
    return (a,a,b,c,a)


def generated(top):
    queue = [_A5[0]]
    seen = set(queue)
    for x in queue:
        for a in top:
            y = _mul(x,a)
            if y not in seen:
                seen.add(y)
                queue.append(y)
    return len(seen)


def rotation_orbit(top):
    """Enumerate the orbit modulo simultaneous conjugation by the product."""
    g = reduce(_mul,top)
    rot = [_A5[0]]
    while _mul(g,rot[-1]) != _A5[0]:
        rot.append(_mul(g,rot[-1]))
    maps = [{a:_mul(_mul(s,a),_inv(s)) for a in _A5} for s in rot]

    def label(t):
        return min(tuple(f[a] for a in t) for f in maps)
    pts = [label(top)]
    index = {pts[0]:0}
    gen = [[] for _ in top[1:]]
    for point in pts:
        for j,row in enumerate(gen):
            dest = label(_act([j+1],point))
            if dest not in index:
                index[dest] = len(pts)
                pts.append(dest)
            row.append(index[dest])
    return gen, len(rot), lambda t: index[label(t)]


def word_action(gen, word):
    actions = {}
    for i,row in enumerate(gen,1):
        inv = [0]*len(row)
        for j,dest in enumerate(row):
            inv[dest] = j
        actions[i], actions[-i] = row,inv
    out = list(range(len(gen[0])))
    for x in word:
        f = actions[x]
        out = [f[j] for j in out]
    return out


def three_cycle(gen, word):
    """Return exponent, support and sizes for an isolated cycle, else None."""
    f = word_action(gen,word)
    sizes = cycles(f)
    if sum(k%3 == 0 for k in sizes) != 1 or 3 not in sizes:
        return None
    exponent = lcm(*(k for k in sizes if k!=3))
    support = [i for i,j in enumerate(f) if i!=j and f[f[j]]==i]
    return exponent,support,sizes


def component(gen, triple):
    """Size of the component of a triple closed under translates.

    Every successful merge gives just one new spanning edge. Close the
    equivalence relation under all four permutations by queuing its images.
    """
    parent = list(range(len(gen[0])))

    def root(x):
        while parent[x]!=x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x
    edges = [(triple[0], t) for t in triple[1:]]
    for a,b in edges:
        x,y = root(a),root(b)
        if x!=y:
            parent[x] = y
            edges.extend((f[a],f[b]) for f in gen)
    return sum(root(x)==root(triple[0]) for x in range(len(parent)))


def link_row(word, x=2, modulus=11):
    # 0 denotes the unique unmatched point. Each state is the list of
    # partners of 1,...,5 with no arc passing above that point.
    basis = [(0,3,2,5,4),(0,5,4,3,2),(2,1,0,5,4),
             (2,1,4,3,0),(4,3,2,1,0)]
    row = [1,0,0,0,0]
    for letter in word:
        i = abs(letter)
        y = x if letter>0 else pow(x,-1,modulus)
        out = row[:]
        for j,m in enumerate(basis):
            a,b = m[i-1:i+1]
            if a==i+1:
                out[j] -= (1+y*y)*row[j]
            else:
                z = list(m)
                z[i-1:i+1] = [i+1,i]
                if a:
                    z[a-1] = b
                if b:
                    z[b-1] = a
                out[basis.index(tuple(z))] += row[j]*y
        row = [v%modulus for v in out]
    return row


def minus_one(state):
    """Reduce in Z[x,x^-1]/(x^2+1), with no division."""
    result = Counter()
    for (diagram,k),v in state.items():
        result[diagram,k%2] += v if k%4<2 else -v
    return {k:v for k,v in result.items() if v}


def verify(condition, label):
    if not condition:
        raise ValueError("Certificate failed: "+label)


def run():
    top = initial()
    w,z = words()
    d = comm(w,z)
    verify(len(w)==1776 and len(z)==122, "word convention")
    verify(closed_components(d,5)==5, "purity")
    verify(tl(w,4,30)==tl([],4), "TL modulo 30")
    verify(burau_kernel(z), "integral Burau")
    verify(minus_one(tl(z,5))==tl([],5), "TL at minus one")
    verify(generated(top)==60, "A5 generation")
    gen,order,label = rotation_orbit(top)
    n = len(gen[0])
    verify(order==3 and n==1161, "orbit")
    verify(all(sorted(f)==list(range(n)) for f in gen), "permutations")
    hist = Counter(cycles(gen[0]))
    verify(all(Counter(cycles(f))==hist for f in gen), "conjugacy")
    verify((n-sum(hist.values()))%2==0, "parity")
    word = [1,-2,3,3,-2,3,-4]
    power, support, sizes = three_cycle(gen,word)
    verify(len(support)==3 and power%3 and component(gen,support)==n, "Alt")
    dest = _act(d,top)
    verify(label(dest)!=0, "D on rotation quotient")
    row = link_row(d)
    verify(row==[10,1,9,3,10], "generic link action")
    return {"W_length":len(w),"Z_length":len(z),"D_length":len(d),
            "W_TL4_mod30":"identity","Z_TL5_mod_x2_plus_1":"identity",
            "Z_Burau":"identity","D_link_row_mod11_x2":row,
            "top":top,"product":reduce(_mul,top),"rotation_order":order,
            "D_image":dest,"D_label":label(dest),"labels":n,
            "generator_cycles":dict(sorted(hist.items())),
            "word":word,"lengths":sizes,"power":power,
            "triple":support,"component":n}
