"""Independent four-terminal test for control_candidate32.txt, Python 3.10+."""
from ast import literal_eval
from collections import Counter, defaultdict
from itertools import combinations
from pathlib import Path
from runpy import run_path

if not __debug__:
    raise RuntimeError('Use assertions.')
here = Path(__file__).resolve().parent
v, s, log = literal_eval((here / 'control_candidate32.txt').read_text())


def faces(w, t):
    # Visit k has incoming half-edge 2*k and outgoing half-edge 2*k+1.
    size = 2*len(w)
    assert sorted(w) == sorted([d*i for i in range(1,len(t)+1) for d in (-1,1)])
    assert set(t) <= {1,-1}
    rotate = {}
    for k, sign in enumerate(t, 1):
        a, b = 2*w.index(k), 2*w.index(-k)
        cycle = [a+1, b+1, a, b][::sign]
        rotate.update(zip(cycle, cycle[1:]+cycle[:1]))
    edges = [(j, (j+(-1)**(j+1)) % size) for j in range(size)]
    todo = set(range(size))
    out = []
    while todo:
        start = z = min(todo)
        row = []
        while True:
            todo.remove(z)
            a, b = edges[z]
            row.append((a//2,b//2))
            z = rotate[b]
            if z == start:
                break
        out.append(row)
    assert len(out) == len(t)+2
    return out


def replay():
    # Reuse the previous independent check only up to the 25-crossing seed.
    first = run_path(str(here / 'control_review.py'))
    first['provenance']()
    w, t = first['V'], first['S']
    counts = [len(t)]
    for step in log:
        if isinstance(step, list):
            assert len(set(step)) == len(step) == 3
            row, = [f for f in faces(w,t) if len(f)==3 and
                    {abs(w[a]) for a,b in f}==set(step)]
            assert any(min(w[a],w[b])>0 for a,b in row)
            assert any(max(w[a],w[b])<0 for a,b in row)
            assert len({i for pair in row for i in pair}) == 6
            w = w.copy()
            for a,b in row:
                w[a], w[b] = w[b], w[a]
        else:
            k,m,path = step
            assert 0 <= k < len(w) and 0 < m < len(w) and path
            u = w[k:]+w[:k]
            h = 1 if u[0]>0 else -1
            assert all(x*h>0 for x in u[:m])
            rest = sorted(set(map(abs,u))-set(map(abs,u[:m])))
            q = [(rest.index(abs(x))+1)*(1 if x>0 else -1)
                 for x in u if abs(x) in rest]
            t = [t[i-1] for i in rest]
            saved = q.copy()
            assert len({edge for edge,d in path}) == len(path)
            bridge = []
            for edge,d in path:
                assert 0 <= edge <= len(saved)
                t.append(-h*d)
                bridge.append(h*len(t))
            for (edge,d), x in sorted(zip(path,bridge), reverse=True):
                q.insert(edge,-x)
            assert [x for x in q if -x not in bridge] == saved
            w = q+bridge
        faces(w,t)
        counts.append(len(t))
    assert (w,t)==(v,s)
    print('25 to 32 crossing counts', counts)
    F = faces(w,t)
    print('face sizes', sorted(Counter(map(len,F)).items()))
    for f in F:
        assert len(f)>1
        if len(f)<=3:
            assert all(w[a]*w[b]<0 for a,b in f)


# The order influences only speed. All half-edges are paired, including
# those at unvisited crossings and four extra terminal half-edges.
order = [7,20,24,25,17,32,2,31,23,14,30,18,29,21,3,1,6,8,11,4,22,
         5,15,16,26,27,19,28,10,9,12,13]
assert sorted(order)==list(range(1,len(s)+1))


def make_test(y, p=None):
    # If p is None multiply each step by y^4 to obtain integer coefficients.
    N = 2*len(v)
    mates = bytearray(N+4)
    for i in range(1,N,2):
        mates[i] = (i+1)%N
        mates[mates[i]] = i
    plan = []
    for i in order:
        a,b = 2*v.index(i), 2*v.index(-i)
        opts = []
        for j,c in enumerate((b+1,b), 1):
            t = j*s[i-1]
            if p:
                D = (-y-pow(y,-1,p))%p
                coeff = [(-pow(y,t,p)*D**r)%p for r in range(3)]
            else:
                coeff = [-y**(4+t-r)*(-1-y*y)**r for r in range(3)]
            opts.append((a,c,a+1,c^1,coeff))
        plan.append(opts)

    def check(i,j):
        start = mates.copy()
        for u,k in ((i,N),(j,N+2)):
            a = 2*u+1
            b = start[a]
            start[a],start[k] = k,a
            start[b],start[k+1] = k+1,b
        states = {bytes(start):1}
        for options in plan:
            post = defaultdict(int)
            for state, val in states.items():
                if p:
                    val %= p
                for a,b,c,d,coeff in options:
                    e = bytearray(state)
                    r = 0
                    for f,g in ((a,b),(c,d)):
                        u,h = e[f],e[g]
                        if u==g:
                            r += 1
                        else:
                            e[u],e[h] = h,u
                        e[f]=e[g]=255
                    post[bytes(e)] += val*coeff[r]
            states = post
        assert all(key[:N]==bytes([255])*N for key in states)
        disjoint = sum(val for key,val in states.items() if key[N]==N+1)
        together = sum(val for key,val in states.items() if key[N]!=N+1)
        if p:
            assert (D*disjoint+together)%p == 1
            return disjoint%p
        assert (y*together-(y*y+1)*disjoint)==y**(4*len(s)+1)
        return disjoint
    return check


if __name__ == '__main__':
    replay()
    test = make_test(11,998244353)
    vals = {(a,b):test(a,b) for a,b in combinations(range(len(v)),2)}
    hits = [pair for pair,z in vals.items() if not z]
    print('pairs, distinct residues, zeros',len(vals),len(set(vals.values())),hits)
    assert len(vals)==2016 and hits==[(31,55)]
    a,b = hits[0]
    odd = sorted(i for i,n in Counter(map(abs,v[a+1:b+1])).items() if n%2)
    assert sum(1<<(i-1) for i in odd)==1676206324
    print('odd labels',odd)
    assert make_test(2**68)(a,b)==0
    print('exact zero at survivor verified')
