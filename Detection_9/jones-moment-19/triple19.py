"""Exact calculation for the three-factor proof in cross.md."""
from collections import defaultdict
from fractions import Fraction as Q

def mul(a,b):
    c=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b): c[i+j]+=x*y
    return c

def series(x):
    z=(x-1)/(x+1)
    return sum(2*z**j/j for j in range(1,60,2))

def log_approx(x):
    k=0
    while x>=2: x/=2; k+=1
    while x<1: x*=2; k-=1
    return k*series(Q(2))+series(x)

nodes=[Q(i,10) for i in (9,48,149,277,407,528,611)]
bounds=[0]*14
for t in nodes:
    L=[Q(1)]
    slope=0
    for s in nodes:
        if s!=t:
            L=mul(L,[-s/(t-s),1/(t-s)])
            slope+=1/(t-s)
    h=mul(mul(L,L),[1+2*t*slope,-2*slope])
    g=mul(mul(L,L),[-1,1/t])
    for i in range(14):
        bounds[i]+=h[i]*log_approx(t)+abs(h[i])*Q(1,10**25)+g[i]
scale=10**35
coeff=[-((-x*scale)//1) for x in bounds]
def check(m,X):
    f={0:1}
    total=coeff[0]
    for c in coeff[1:]:
        nxt=defaultdict(int)
        for i,v in f.items():
            for j,w in ((m+2,1),(m+1,-1),(m,1),(1,-1),
                        (m*X+2,-1),(m*X+1,2),(m*X,-1)):
                nxt[i+j]+=v*w
        f=nxt
        total+=c*sum(v*v for v in f.values())
    return total
vals=[(check(m,X),m,X) for m in range(1,28,2)
      for X in range(-42,43,2) if X and (X*m)%6==0]
u,m,X=max(vals)
assert 1000*u < 1476*scale
print(len(vals),m,X,10**6*u//scale)
