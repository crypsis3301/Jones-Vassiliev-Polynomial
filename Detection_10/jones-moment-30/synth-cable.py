"""Fused cabled top coefficient of the pattern from Note 08."""
import itertools as it
import runpy
from pathlib import Path

prior=runpy.run_path(str(Path(__file__).resolve().parents[1]/'../Detection_9/jones-moment-08'/'fresh.py'))
p=1000003
x=pow(2,-2,p)
def binstrings(r,j):
    for pos in it.combinations(range(r),j):
        yield tuple(int(i in pos) for i in range(r)),sum(r-i-1-k for k,i in enumerate(reversed(pos)))
def crossing(r,a,b,s):
    v={A+B:pow(x,-j-k,p) for A,j in binstrings(r,a) for B,k in binstrings(r,b)}
    h=pow(x,s,p)
    for i in range(r):
        for j in range(r-1+i,i-1,-1):
            w={}
            for t,z in v.items():
                if t[j]==t[j+1]:
                    w[t]=(w.get(t,0)+z)%p
                else:
                    u=t[:j]+(t[j+1],t[j])+t[j+2:]
                    w[u]=(w.get(u,0)+h*z)%p
                    if t[j]==(s>0):
                        w[t]=(w.get(t,0)+(1-h*h)*z)%p
            v=w
    d={}
    for c in range(a+b+1):
        for A,j in binstrings(r,c):
            for B,k in binstrings(r,a+b-c):
                h=v.get(A+B,0)*pow(x,j+k,p)%p
                assert d.setdefault(c,h)==h
    return [(c,h) for c,h in d.items() if h]

def coefficient(r):
    N=[sum(pow(x,-2*j,p) for _,j in binstrings(r,a))%p for a in range(r+1)]
    v={(0,0,0,a,r-a):pow(-x,a,p)*pow(N[a],-1,p)%p for a in range(r+1)}
    R={(a,b,s):crossing(r,a,b,s) for a in range(r+1) for b in range(r+1-a) for s in [1,-1]}
    for i in prior['B']:
        j=abs(i)-1
        w={}
        for t,z in v.items():
            a,b=t[j:j+2]
            for c,h in R[a,b,1 if i>0 else -1]:
                u=t[:j]+(c,a+b-c)+t[j+2:]
                w[u]=(w.get(u,0)+z*h)%p
        v=w
    return sum(v.get((a,r-a,0,0,0),0)*pow(-x,a-r,p)*N[a] for a in range(r+1))%p

for r in (1,2,6):
    z=coefficient(r)
    print(r,z)
    if r==1: assert z==0
    if r==2: assert z==prior['cable']()
    if r==6: assert z!=0
