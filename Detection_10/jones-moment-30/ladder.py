"""Colored annular trace of Note 08. Label r is dimension minus one."""
from runpy import run_path
from pathlib import Path
from functools import lru_cache
from itertools import product
src=Path(__file__).resolve().parents[1]
B=run_path(str(src/'../Detection_9/jones-moment-08/fresh.py'))['B']

def trace(r, shift, p=101,prec=8, x0=None):
    m=p**(prec+1) if x0==None else p
    x=(p+1) if x0==None else x0
    @lru_cache(None)
    def mon(a):
        return pow(x,a,m)
    @lru_cache(None)
    def fac(a):
        return 1 if a==0 else fac(a-1)*sum(mon(-2*i) for i in range(a))%m
    def inv(a):
        return pow(a,-1,m)
    def N(a):
        return fac(r)*inv(fac(a)*fac(r-a))%m
    def pos(a,b,j):
        n=(a-j)*(r-b)+(r-a)*b+j*(r-1)+j*(r-a)
        return mon(n)*pow(1-x*x,j,m)*fac(b+j)*fac(r-a+j)*inv(fac(b)*fac(r-a)*fac(j))%m
    @lru_cache(None)
    def edges(a,b,s):
        if s==-1:
            # inverse of the positive crossing, by reflection and x inversion
            t=[]
            for j in range(min(b,r-a)+1):
                # R+(b,a,j) evaluated at x^-1
                # [n]_(x²) = x^(2(n-1)) [n]_(x^-2)
                n=(b-j)*(r-a)+(r-b)*a+j*(r-1)+j*(r-b)
                u=j*(2*a+j-1)+2*j*(r-b)
                u+=j*(r-j)*2-2*j*(a+r-b) # scaling on output vs input
                v=mon(-n+u)*pow(1-mon(-2),j,m)*fac(a+j)*fac(r-b+j)*inv(fac(a)*fac(r-b)*fac(j))%m
                t.append((b-j,a+j,v))
            return t
        return [(b+j,a-j,pos(a,b,j)) for j in range(min(a,r-b)+1)]
    M=r-shift
    if M<0: return 0
    total=0
    for a in range(M+1):
        for b in range(M+1-a):
            c=M-a-b
            v={(a,b,c,k,r-k): pow(-x,k,m)*inv(N(k))%m for k in range(r+1)}
            for i in B:
                j=abs(i)-1
                w={}
                for st,z in v.items():
                    if not z:continue
                    for aa,bb,t in edges(st[j],st[j+1],1 if i>0 else -1):
                        l=z*t%m
                        if not l:continue
                        state=st[:j]+(aa,bb)+st[j+2:]
                        w[state]=(w.get(state,0)+l)%m
                v=w
            total+=sum(v.get((k,r-k,a,b,c),0)*pow(-x,k-r,m)*N(k) for k in range(r+1))
    return total%m

if __name__=='__main__':
    for r in (1,2,6):
        print("top",r,trace(r,r,1000003,x0=pow(2,-2,1000003)))
    for r in range(1,6):
        for j in range(1,r+1):
            y=trace(r,j)
            print(r,j, [(k,y//(101**k)%101) for k in range(9) if y//(101**k)%101][:3],flush=True)
