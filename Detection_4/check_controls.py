"""Check the two controls by evaluating face reconnections without marked states.
Run python3 -I -B check_controls.py. All input is local.
"""
from ast import literal_eval
from collections import Counter
from functools import lru_cache
from itertools import combinations
from pathlib import Path


def check(v, signs, expected):
    n = len(signs)
    m = 2*n
    assert sorted(v) == [*range(-n, 0), *range(1, n+1)]
    pos = {x:i for i,x in enumerate(v)}
    # Turn at each crossing by reversing the intervening path. In this
    # all-turn circuit each chord must occupy one side of a Jordan curve.
    c = list(map(abs, v))
    for i in range(1,n+1):
        a = c.index(i)+1
        b = c.index(i,a)
        c[a:b] = reversed(c[a:b])
    colors = {1:0}
    todo = [1]
    while todo:
        i = todo.pop()
        a = c.index(i)+1
        seg = c[a:c.index(i,a)]
        for j in set(seg):
            if seg.count(j)==1:
                if j not in colors:
                    colors[j] = 1-colors[i]
                    todo.append(j)
                assert colors[j] != colors[i]
    assert len(colors)==n

    # Outgoing dart 2i, incoming dart 2i+1 at visit i.
    def left(i):
        return 2*i
    def right(i):
        return 2*((i+1)%m)+1
    matching = [None]*(2*m)
    for i in range(m):
        matching[left(i)] = right(i)
        matching[right(i)] = left(i)
    rotation = {}
    sites = []
    for k,s in enumerate(signs,1):
        a,b = 2*pos[k], 2*pos[-k]
        site = [a,b,a+1,b+1]
        rotation.update({x:site[(j+s)%4] for j,x in enumerate(site)})
        sites.append((a,b,s))
    darts = set(rotation)
    faces = []
    pairs = {}
    while darts:
        j = min(darts)
        face = {}
        while j in darts:
            darts.remove(j)
            face[(j//2-j%2)%m] = j%2
            j = rotation[matching[j]]
        assert len(face)>1
        if len(face)==2:
            assert not all(v[i]*v[(i+1)%m]>0 for i in face)
        faces.append(face)
        for i,j in combinations(sorted(face),2):
            cross = face[i]==face[j]
            assert pairs.setdefault((i,j),cross)==cross
    assert len(faces) == n+2

    def order(start):
        rest = sites.copy()
        seq = [rest.pop(start)]
        boundary = set()
        def edges(z):
            a,b,_ = z
            return {a//2,b//2,(a//2-1)%m,(b//2-1)%m}
        width = 0
        while rest:
            boundary ^= edges(seq[-1])
            width = max(width,len(boundary))
            z = min(rest,key=lambda t:len(boundary ^ edges(t)))
            rest.remove(z)
            seq.append(z)
        return width,seq
    _,seq = min(order(i) for i in range(n))
    y = 1 << (2*n+5)
    def smooth(p,a,b,alt):
        p = list(p)
        loops = 0
        for i,j in ((a,b+1-alt),(a+1,b+alt)):
            u,w = p[i],p[j]
            if u == j:
                loops += 1
            else:
                p[u],p[w] = w,u
            p[i] = p[j] = -1
        return tuple(p),loops

    @lru_cache(None)
    def bracket(h,p):
        if h==n:
            assert max(p)==-1
            return 1
        a,b,s = seq[h]
        value = 0
        for alt in (0,1):
            q,k = smooth(p,a,b,alt)
            value -= y**(4+s*(1+alt)-k)*(-y*y-1)**k*bracket(h+1,q)
        return value

    circles = 0
    p = matching
    for a,b,s in seq:
        p,k = smooth(p,a,b,0)
        circles += k
    genus = (n+1-circles)//2
    assert bracket(0,tuple(matching)) == -(1+y*y)*y**(4*n-1)
    hits = Counter()
    shared = 0
    for (i,j),cross in sorted(pairs.items()):
        p = matching.copy()
        a,b,c,d = left(i),right(i),left(j),right(j)
        if cross:
            c,d = d,c
        p[a],p[c],p[b],p[d] = c,a,d,b
        M = sum(s for k,s in enumerate(signs,1)
                if (i<pos[k]<=j) != (i<pos[-k]<=j))
        predicted = y**(4*n)+(-1)**(M%2)*(1+y*y+y**4)*y**(4*n+2*M-2)
        if bracket(0,tuple(p)) == predicted:
            hits[M] += 1
            shared += bool(set(map(abs,(v[i],v[(i+1)%m]))) &
                           set(map(abs,(v[j],v[(j+1)%m]))))
    result = (genus,len(pairs),shared,dict(hits))
    print(n,result,flush=True)
    assert result == expected
    bracket.cache_clear()


if __name__=='__main__':
    check([2,-6,-5,8,7,-10,11,-12,-14,-16,17,19,20,-22,23,26,27,28,
           -32,34,3,-33,6,-4,9,-7,10,-13,16,-17,21,24,-25,-27,-29,
           1,33,-2,13,14,15,-18,-19,-21,-28,-30,31,32,-34,-31,30,29,
           -26,25,-24,-23,22,-20,18,-15,12,-11,-8,-9,4,5,-1,-3],
          [1,1,1,1,1,-1,-1,1,1,-1,-1,-1,1,1,-1,1,1,-1,1,-1,1,-1,
           -1,-1,-1,1,-1,-1,1,1,1,-1,-1,-1], (10,270,0,{-2:3,-1:3,0:3}))
    D43='-1 2 -3 -4 -5 6 -7 8 -9 10 -11 12 -13 3 14 -15 16 -17 18 -19 20 1 -21 22 -23 24 -25 7 -26 27 -10 28 -29 13 4 30 31 -32 17 -33 34 35 -2 -36 -22 -37 -38 25 -8 39 -27 11 -40 29 41 23 37 -31 42 -16 33 -43 19 -20 -35 -14 -30 5 -6 38 -24 9 -39 26 -12 40 -28 -41 36 21 32 -42 15 -34 43 -18'
    s43=[1,-1,-1,-1,1,1,1,-1,1,1,-1,1,1,-1,-1,1,-1,-1,1,1,1,-1,1,1,-1,1,-1,1,-1,-1,1,-1,1,-1,1,1,1,-1,-1,-1,-1,1,1]
    check(list(map(int,D43.split())),s43,(18,267,27,{1:12,2:10,3:7,0:4,4:3}))
