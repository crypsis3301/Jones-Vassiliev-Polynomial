"""Check slope decoding, multiplicity and growth for the signed shear words."""
from collections import Counter
from fractions import Fraction as Q
from math import log

limit = 30
count = Counter()
slopes = set()
classes = Counter()


def check(pairs, cost):
    x,y = 0,1
    for a,b in reversed(pairs):
        x += b*y
        y += 2*a*x
    if y < 0:
        x,y = -x,-y
    assert y%2 == 1 and 1 < abs(x) < y/2
    assert (x,y) not in slopes
    slopes.add((x,y))
    u = Q(y,x)
    for j,(a,b) in enumerate(pairs):
        assert abs(u)>2 and round(u/2)==a
        v = 1/(u-2*a)
        assert round(v)==b
        if j+1 == len(pairs):
            assert v == b
        else:
            u = 1/(v-b)
    xi = pow(x,-1,y)
    residue = min(x%y,(-x)%y,xi%y,(-xi)%y)
    classes[y,residue] += 1
    count[cost] += 1


def visit(pairs, remaining):
    if pairs and abs(pairs[-1][1])>=2:
        check(pairs,limit-remaining)
    for i in range(1,remaining-3):
        for j in range(1,(remaining-i)//4+1):
            for a in (i,-i):
                if pairs and abs(pairs[-1][1])==1 and a*pairs[-1][1]<0:
                    continue
                for b in (j,-j):
                    if i == 1 and a*b<0:
                        continue
                    visit(pairs+[(a,b)],remaining-i-4*j)


visit([],limit)
assert max(classes.values())<=4
# Generating polynomials in z. A,B track nonfinal magnitudes with weight
# 1 if magnitude 1, otherwise 2, at costs 1 and 4 respectively.
A = {m:(1 if m==1 else 2) for m in range(1,limit+1)}
B = {4*m:(1 if m==1 else 2) for m in range(1,limit//4+1)}
last = {4*m:1 for m in range(2,limit//4+1)}
for n in range(1,limit+1):
    init = 2*sum(u*last.get(n-j,0) for j,u in A.items())
    tail = sum(u*v*count[n-j-k] for j,u in A.items() for k,v in B.items() if j+k<n)
    assert count[n] == init + tail
print('Cost up to',limit,'words',len(slopes),'unoriented exteriors',len(classes))
lo,hi=0.,1.
for _ in range(64):
    z=(lo+hi)/2
    if z**5*(1+z)*(1+z**4)>(1-z)*(1-z**4):
        hi=z
    else:
        lo=z
print('Radius',z,'rate',-log(z))
