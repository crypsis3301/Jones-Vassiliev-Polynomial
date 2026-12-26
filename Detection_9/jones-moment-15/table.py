"""Compute ordinary and third-color Jones for PD_3-16.txt rows filtered by energy.cpp.
The output polynomials omit unit monomials, which preserve energy and Mahler measure.
"""
from ast import literal_eval
from collections import Counter
from itertools import permutations
from math import comb
from sys import stdin, argv
from multiprocessing import Pool
import json


def cable(pd):
    # Two edge labels at each end of an arc, in cyclic order. They reverse
    # when viewed from the other crossing. At each grid vertex entry zero
    # is the vertical underpass.
    edges = {}
    diagram = []
    i = 1
    for cross in pd:
        bundle = []
        for e in cross:
            if e in edges:
                bundle.append(edges.pop(e))
            else:
                edges[e] = (i+1, i)
                bundle.append((i, i+1))
                i += 2
        (a,b),(c,d),(e,f),(g,h) = bundle
        j,k,l,m = range(i,i+4)
        i += 4
        diagram.extend([(a,j,k,h), (b,c,l,j), (l,d,e,m), (k,m,f,g)])
    assert not edges
    return diagram


def reorder(pd):
    # Sweep over the graph. Start at several different crossings, testing
    # all permutations of the four vertices in each parallel grid.
    masks = [sum(1<<i for i in c) for c in pd]
    pd2 = cable(pd)
    masks2 = [sum(1<<i for i in c) for c in pd2]
    orderings = set()
    for start in range(len(pd)):
        rem = set(range(len(pd)))
        order = [start]
        rem.remove(start)
        exposed = masks[start]
        while rem:
            k = min(rem, key=lambda j: (masks[j]^exposed).bit_count())
            order.append(k)
            exposed ^= masks[k]
            rem.remove(k)
        assert exposed == 0
        orderings.add(tuple(order))
    def grid_order(order):
        p = 0
        out = []
        cost = 0
        for j in order:
            best = None
            for seq in permutations(range(4*j,4*j+4)):
                q, value = p, 0
                for i in seq:
                    q ^= masks2[i]
                    value += 1<<q.bit_count()
                if best is None or value < best[0]:
                    best = value, seq
            p = q
            cost += best[0]
            out.extend(best[1])
        return cost, out, order
    _, indices, seq = min(grid_order(order) for order in orderings)
    return [pd[i] for i in seq], [pd2[i] for i in indices]


def join(s, x, y):
    a = s[x]
    b = s[y]
    s[x] = s[y] = 0
    if a == y:
        return 1
    i = a or x
    j = b or y
    s[i],s[j] = j,i
    return 0


def bracket(pd, third=False):
    # Work at x=A^2. Scale each crossing by A^3 to make both
    # coefficients integral powers x^2 and x. Reserve an extra x^(m+1)
    # for the loop factors. For m crossings the smoothed connected
    # projection has at most m+1 circles. The coefficient mass is bounded
    # by 2^(2m+1). Pack the signed coefficients in one big integer.
    m = len(pd)
    b = 2*m+5
    zero = bytes(max(max(c) for c in pd)+1)
    states = {zero:1<<((m+1)*b)}
    for cross in pd:
        result = {}
        for key, value in states.items():
            for j in (0,1):
                s = bytearray(key)
                loops = join(s,cross[j],cross[1+j])+join(s,cross[2+j],cross[(3+j)%4])
                y = value << ((1+j)*b)
                for _ in range(loops):
                    y = -((y<<b)+(y>>b))
                k = bytes(s)
                result[k] = result.get(k,0)+y
        states = result
    assert len(states)==1
    y = states[zero]
    if third:
        y -= 1<<((m+1+3*m//2)*b)
    base = 1<<b
    f = []
    while y:
        a = y % base
        if a >= base//2:
            a -= base
        f.append(a)
        y = (y-a)>>b
    start = next(i for i,a in enumerate(f) if a)
    assert not any(f[start+1::2])
    f = f[start::2]
    deg = 2 if third else 1
    for i in range(len(f)-deg):
        for j in range(1,deg+1):
            f[i+j] -= f[i]
    assert f[-deg:] == [0]*deg
    f = f[:-deg]
    s = sum(f)
    assert abs(s)==1
    return [s*a for a in f]


def graeffe(f):
    out = [0]*len(f)
    for j, sign in ((0,1),(1,-1)):
        for a,x in enumerate(f[j::2]):
            for b,y in enumerate(f[j::2]):
                out[a+b+j] += sign*x*y
    return out


def certificate(f, limit):
    for k in range(12):
        if sum(a*a for a in f) <= limit**2:
            return k
        if any(abs(a)>limit*comb(len(f)-1,i) for i,a in enumerate(f)):
            return -k-1
        limit *= limit
        f = graeffe(f)
    return None


def check(line):
    e, data = line.split(' ',1)
    idx, name, pd = literal_eval(data)
    pd = [tuple(e+1 for e in c) for c in pd]
    ordered, doubled = reorder(pd)
    v = bracket(ordered)
    assert sum(i*i for i in v)==int(e), (name,v,e)
    j = bracket(doubled,True)
    steps = certificate(j,int(e))
    return [name,int(e),steps,v,j]


if __name__=='__main__':
    assert __debug__
    rows = sorted(stdin.read().splitlines(),key=lambda line:int(line.split()[0]))
    with Pool(int(argv[1])) as pool:
        for rec in pool.imap(check,rows):
            print(json.dumps(rec),flush=True)
