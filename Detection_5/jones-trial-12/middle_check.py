"""Arithmetic checks for the six torus knot example, independent of cube ranks."""
from collections import Counter
from itertools import product

terms = Counter()
for choices in product([0,1,2], repeat=6):
    slope = shift = 0
    coef = 1
    for (p,s), b in zip(product([3,-2,-1],[-1,1]), choices):
        slope += (1+(b==2))*p
        shift += (s-1, s+1, 2*s)[b]
        coef *= -1 if b==2 else 1
    terms[slope,shift] += coef
nz = {u:v for u,v in terms.items() if v}
assert len(nz)==66 and sum(map(abs,nz.values()))==377
assert {v:w for (u,v),w in nz.items() if not u}=={0:1}
assert max(abs(v) for u,v in nz)<=6 and max(abs(u) for u,v in nz)==6
print('Jones coefficient masses by slope', [sum(abs(w) for (u,v),w in nz.items() if u==a) for a in range(-6,7)])

for k in range(1,41):
    L=24*k
    f={2*(u*L+v):w for (u,v),w in nz.items()}
    assert len(f)==66 and min(abs(j) for j in f if j)==48*k-12
    residue=Counter()
    for j,w in f.items():
        residue[j%(2*L)]+=w
    assert residue==Counter({0:1})
    # All attainable D values are in this interval. Test both possible row choices.
    for D in range(-19*k-4,19*k+5):
        if D%2:
            continue
        used=set()
        for a in range(7*k,8*k):
            options=set()
            for r in ((2,) if D%6==0 else (0,-2)):
                v=6*a+r
                if (v-D)%6==2:
                    x,y=v,v-D
                    b=(y-2)//6
                else:
                    x,y=v+D,v
                    assert x%6==2
                    b=(x-2)//6
                assert x-y==D and 1<=b<13*k and 3*b+2<=2*L+1
                options.add((x,y))
            assert used.isdisjoint(options)
            used.update(options)
    extent=0
    for i in range(12):
        p=k*10**i
        assert 48*p-12-extent >= 48*k-12
        extent+=288*p+12
print('Six-factor example and tenfold scale separation checked through k = 40.')
