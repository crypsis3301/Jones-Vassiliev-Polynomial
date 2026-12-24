"""Small integer checks for Sections 9–10. These do not verify Floer inputs."""
from itertools import combinations, product

cells = list(product(range(4),repeat=2))  # half-quantum row index, diagonal level
weights = {(0,2):1,(3,1):1,(1,0):-1,(1,2):-1,(2,1):-1,(2,3):-1}
weight = lambda cell: weights.get(cell,0)
bn = []
minus = []
for a,b in product(cells,repeat=2):
    gap = b[0]-a[0]
    di = gap-b[1]+a[1]
    if di==1 and gap>0:
        bn.append((a,b))
        assert weight(a)+weight(b)<=0
    if di>=3 and di%2 and gap>=di-1:
        minus.append((a,b))
        assert di==3 and gap in (2,3)
        assert weight(a)+weight(b)==int(gap==3 and 1<=a[1]<=2)
    if di%2==0:
        assert abs(weight(a)-weight(b))<=1
assert len(bn)==20 and len(minus)==10
print('Width-three count verified on 20 Bar-Natan and 10 minus edge types.')

# Check all formally possible vertical transitions on the three levels.
offset = {0:0, 1:2, 3:4}
bad=[]
for a,b,p in product(offset,offset,(0,1)):
    if b<a: continue
    v=b-a+1
    if v==1 and p: continue
    end=(p+v)%2
    delta=offset[b]+end-offset[a]-p-v
    if delta: bad.append((a,b,p,delta))
assert bad==[(1,3,1,-2)]
cases=0
for s,possible,l in [(1,[0],2),(-1,[-1,1],3)]:
    for f in range(len(possible)+1):
        for starts in combinations(possible,f):
            B=s*(1+s*l+2*f)
            assert -1-s*l==-s*B+2*f
            rhs=-s*B*(B-1)+sum(4*a+6 for a in starts)
            eight_Z=rhs-4+s*l*(l-1)
            # A positive even Z requires a multiple of 16. At Z=0 no start is possible.
            assert eight_Z<0 or eight_Z%16!=0 or (eight_Z==0 and f)
            cases+=1
assert cases==6
print('Six exceptional start sets excluded, including empty sets.')
for D in list(range(-10,0,2))+list(range(2,11,2)):
    for b in [0,1]:
        for x in range(12):
            for y in [x,x+1]:
                if not y: continue
                sign=(-1)**b
                B=b+sign*(y-x)
                assert B in (0,1)
                assert B*(B-1)!=2*D*sign*y
print('Two-level moment arithmetic checked in both orders.')
