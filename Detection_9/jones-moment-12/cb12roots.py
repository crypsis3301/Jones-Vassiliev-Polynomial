"""Independent calculation of integer obstructions for W and nested W seams."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from barrier12 import data, W, pair, grow, construction
from collections import Counter
from fractions import Fraction


def tests(p):
    f, g, S, E, pairs = data(5, W, 1)

    def h(i, j):
        return f(i, j) + g[i]*g[j]*p

    for i, s in enumerate(S):
        yield h(i, i)
        yield 1-s*h(i, i)
    for i, j, o in pairs:
        yield from pair(h(i,i), o*h(i,j), h(j,j), S[i], S[j])
    for i in E:
        nbr = [v if u == i else u for u,v,_ in pairs
               if i in (u,v) and (v if u == i else u) not in E]
        for j in nbr:
            for l in E:
                for sign in (-1, 1):
                    a = h(i,i)*g[l]**2+S[i]*f(l,l)
                    b = sign*h(i,j)*g[l]
                    yield from pair(a,b,h(j,j),S[i]*S[l],S[j])


def roots():
    bad = set()
    for c, y, z in zip(tests(0), tests(1), tests(2)):
        assert z-y == y-c and abs(c) != 1
        if y != c:
            for t in (-1, 1):
                if (t-c) % (y-c) == 0:
                    bad.add((t-c)//(y-c))
    print("Single-layer exceptions", len(bad), min(bad), max(bad))
    f, g, S, E, _ = data(5, W, 1)
    while True:
        pre = {(S[i]*t-f(i,i))//(g[i]**2) for t in bad for i in E
               if (S[i]*t-f(i,i)) % (g[i]**2) == 0}
        if pre <= bad:
            break
        bad.update(pre)
    print("All-depth exceptions", len(bad), min(bad), max(bad))
    return bad


def spread(a,b):
    """Closed form on the path before and after replacing each central letter."""
    h = 0
    grafted = set()
    for t in [-2]*(-a)+[1]+[2]*(b-a)+[3]+[-2]*(b-1):
        if abs(t)!=2:
            yield -1,0,-1
            grafted.add(h)
            continue
        x = t//2
        c = a if abs(h-a)>=abs(b+1-h) else b
        # Grafts at a and b. The chosen rail has its graft earlier or later.
        sign = 1 if c in grafted else -1
        y,z = h-c,h+x-c
        u,v = sign*y-1-y*y,sign*z-1-z*z
        yield u,y*y,x
        yield v+x,z*z,x
        yield 2*(u+v)+1,(y+z)**2,-x
        yield u+x,y*y,x
        yield v,z*z,x
        h += x


def amps(k):
    _, w, _ = construction(k,[1])
    f,g,S,_,_ = data(8,w,7)
    return [(f(i,i),g[i]**2,S[i]) for i in range(len(w))]


def verify_cover(bad):
    # Composition with an identity choice and with the three candidate T8 boxes.
    # For each crossing take the first choice whose affine descendants all avoid bad.
    G = list(spread(-22,22))
    assert len(G)==437 and G==grow(-22,22)
    choices = {0:[(0,1,1)],5:amps(5),6:amps(6),7:amps(7)}
    used = Counter()
    for u,v,s in G:
        def succeeds(k):
            for a,b,z in choices[k]:
                intercept = z*(a+b*s*u)
                slope = z*b*s*v
                if slope==0:
                    if intercept in bad:
                        return False
                elif any((target-intercept)%slope==0 for target in bad):
                    return False
            return True
        used[next(k for k in choices if succeeds(k))] += 1
    n = sum(used[k]*len(box) for k,box in choices.items())
    assert used == {0:326, 5:88, 6:20, 7:3}
    assert n == 34083 and n*(320+12*319)==141376284
    print("Choices",dict(used),"crossings",n,n*(320+12*319))


def outer():
    r = Fraction(13,4)
    vals = {16*x for s in (-1,1) for t in (-1,1) for x in pair(s*r,0,t*r,s,t)}
    assert max(map(abs,vals))==403
    assert all(x.denominator==1 and x%729 not in (16,713) for x in vals)


if __name__ == '__main__':
    assert __debug__
    outer()
    verify_cover(roots())
