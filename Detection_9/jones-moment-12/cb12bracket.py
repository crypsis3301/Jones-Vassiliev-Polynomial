"""Direct check of all 17 six-ended determinant values on small braid diagrams."""
from fractions import Fraction
from itertools import product
from math import isqrt
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from adv12check import inc
from barrier12 import pair


def arcs(n, w):
    # NW, NE, SE, SW in cyclic order. Join successive contacts in each column.
    columns = [[] for _ in range(n)]
    for i, t in enumerate(w):
        columns[abs(t)-1].append((4*i, 4*i+3))
        columns[abs(t)].append((4*i+1, 4*i+2))
    for col in columns:
        assert col
        for (_, x), (y, _) in zip(col, col[1:]+col[:1]):
            yield x, y


def bracket(w, edges, cut):
    # Evaluate at A = exp(pi*i/4), dropping a common eighth root of unity.
    # Exclude the selected projection arc and the two crossings from the exterior.
    x, y = cut
    ports = tuple(z//4*4+(z+j)%4 for z in cut for j in (1, 2, 3))
    out = [i for i in range(len(w)) if i not in (x//4, y//4)]

    def canon(pairs):
        return tuple(sorted(tuple(sorted(p)) for p in pairs))

    weights = {}
    for r in range(6):
        a,b,c,d,e,f = ports[r:]+ports[:r]
        weights[canon(((a,b),(c,d),(e,f)))] = 0
        weights[canon(((a,b),(c,f),(d,e)))] = 0
    assert len(weights) == 5
    for smooth in product((0,1), repeat=len(out)):
        # The alternating union of two perfect matchings survives exactly when
        # it has one cycle. Match 1 is exterior segments, match 2 is local smoothings.
        outside = {}
        inside = {}
        for a,b in edges:
            if (a,b) != cut:
                outside[a],outside[b] = b,a
        mult = 1
        for i,j in zip(out,smooth):
            if j:
                mult *= -1j if w[i] > 0 else 1j
            for a in range(4):
                inside[4*i+a] = 4*i + (a ^ (1 if j else 3))
        for m in weights:
            for a,b in m:
                inside[a],inside[b] = b,a
            seen = set()
            v = ports[0]
            while v not in seen:
                seen.update((v,inside[v]))
                v = outside[inside[v]]
            if len(seen) == len(outside):
                weights[m] += mult

    def norm(t):
        q = t.real**2 + t.imag**2
        k = isqrt(int(q))
        assert k*k == q
        return k

    yield sorted(map(norm, weights.values()))
    one = []
    for r in range(6):
        a,b,c,d,e,f = ports[r:]+ports[:r]
        X = weights[canon(((a,b),(c,d),(e,f)))]
        Y = weights[canon(((a,b),(c,f),(d,e)))]
        one.extend((norm(X+1j*Y), norm(X-1j*Y)))
    yield sorted(one)


def cofactor(signed_edges):
    # Independent rational Gaussian elimination for arbitrary nonzero determinant.
    vertices = sorted({v for a,b,s in signed_edges for v in (a,b)})
    n = len(vertices)-1
    E = [[int(a==v)-int(b==v) for v in vertices[:-1]] for a,b,s in signed_edges]
    signe = [s for a,b,s in signed_edges]
    L = [[Fraction(sum(s*u[i]*u[j] for s,u in zip(signe,E))) for j in range(n)]
         + [Fraction(i==j) for j in range(n)] for i in range(n)]
    D = 1
    for j in range(n):
        l = next((l for l in range(j,n) if L[l][j]),None)
        if l is None:
            return 0,None
        L[l],L[j] = L[j],L[l]
        D *= abs(L[j][j])
        L[j] = [v/L[j][j] for v in L[j]]
        for l in range(n):
            if j != l:
                L[l] = [a-L[l][j]*b for a,b in zip(L[l],L[j])]
    def entry(i,j):
        return sum(E[i][h]*L[h][n+k]*E[j][k] for h in range(n) for k in range(n))
    return D,entry


def compare(r,w):
    edges = list(arcs(r,w))
    graph,contacts = inc(r,w)
    D,F = cofactor(graph)
    assert D and len(edges)==len(contacts)
    count = 0
    for cut,(i,j,o) in zip(edges,contacts):
        assert (i,j) == (cut[0]//4, cut[1]//4)
        if i==j:
            continue
        pred = [abs(D*z) for z in pair(F(i,i),o*F(i,j),F(j,j),graph[i][2],graph[j][2])]
        zero,one = bracket(w,edges,cut)
        assert zero == sorted(pred[:5]) and one == sorted(pred[5:]), (w,cut,zero,one,pred)
        count += 1
    return count,D


if __name__ == '__main__':
    assert __debug__
    diagrams = [
        (2,[1,1,1]), (2,[-1]), (3,[1,2]), (3,[1,-2,1,-2]),
        (3,[1,1,1,-2]), (3,[-2,1,2,-2,-2,1]),
        (4,[1,-2,3]*3), (5,[-3,-2,1,4,3,-2,1,-4])]
    counts,det = zip(*(compare(r,w) for r,w in diagrams))
    print('Diagrams',len(diagrams),'adjacent pairs',sum(counts),'fillings',17*sum(counts))
    print('Closure determinants',list(map(int,det)))
