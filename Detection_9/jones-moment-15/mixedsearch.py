"""Optional NumPy screen using the tangle conventions in Note 14.
These floating-point values play no role in the mixed.md proof.
"""
from fractions import Fraction
from functools import lru_cache
from itertools import combinations_with_replacement
import numpy as np
import math
class Samples:
    def __init__(self,N=320,shift=0.328):
        self.N=N
        self.arg=2j*np.pi*(np.arange(N)+shift)/N
        self.u=np.exp(self.arg/4)
        q=self.q=np.exp(self.arg)
        self.e=self.u**2+self.u**-2
        self.d=1+q+1/q
        self.c=self.d**2-self.d-1
    @lru_cache(None)
    def T(self,a):
        u,q=self.u,self.q
        return np.array([(-u**-3)**a,u**a,q**(-2*a),(-q**-1)**a,q**a])
    def R(self,F):
        v,w,m,n,r=F
        e,q,d=self.e,self.q,self.d
        h=(v-w)/e
        y=(r-n)/(q+1/q)
        x=n+y/q
        z=(m-x-y/q**2)/d
        return np.array([e*w+h,h,d*x+y*q**2+z,-y*q+z,y/q+z])
    @lru_cache(None)
    def F(self,t,s=1):
        a=int(t)
        f=self.T(s*a)
        if t==a: return f
        return f*self.R(self.F(1/(t-a),-s))
    def trace(self,G):
        v,w,m,n,r=G
        return (v+w*self.d)/self.e,(m+n*self.d+r*self.c)/self.d
    def mont(self,B=10,L=23,det=999):
        t=sorted(Fraction(n,d) for d in range(2,B+1) for n in range(1,d) if math.gcd(n,d)==1)
        for k in [3,4]:
            for rs in combinations_with_replacement(t,k):
                if sum(r.denominator for r in rs)>L or sum(r.denominator%2==0 for r in rs)>1: continue
                d=math.prod(r.denominator for r in rs)
                p=sum(d//r.denominator*r.numerator for r in rs)
                if p*2>k*d:continue
                us=[j for j in range(-k,1) if abs(d*j+p)<=det and (d*j+p)%2]
                if not us:continue
                prod=np.prod([self.F(r) for r in rs],axis=0)
                for j in us: yield (j,*map(str,rs)),self.trace(prod*self.T(j))
    def torus(self,N=36):
        q=self.q
        for a in range(2,N):
            for b in range(a+1,N):
                if math.gcd(a,b)>1:continue
                v=(1-q**(a+1)-q**(b+1)+q**(a+b))/(1-q**2)
                J=(1-q-q**(a*b-a-b+1)+q**(a*b-a+b)+q**(a*b+a-b)-q**(a*b+a+b+1))/(1-q**3)
                yield ('T',a,b),(v,J)
def scan(src):
    rows=[]
    for info,(v,j) in src:
        E=np.mean(abs(v)**2)
        if E<1.5:continue
        M=np.mean(np.log(abs(j)))
        A=2*np.log(abs(v))-M
        rows.append((info,E,M,A))
    return rows
def display(rows):
    X=np.stack([x[3] for x in rows])
    print('count',len(rows))
    for f in [np.array([np.log(E)-M for i,E,M,a in rows]),X.mean(1),X[:,X.shape[1]//3:2*X.shape[1]//3].mean(1)]:
        for k in np.argsort(f)[:5]:
            i,E,M,a=rows[k]
            print(i,'E,M,max,mean,score',np.round((E,np.exp(M),max(a),np.mean(a),f[k]),4))
    return X
def play(X,rows,iters=2500):
    n,m=X.shape
    u=np.zeros(n)
    v=np.zeros(m)
    p=np.zeros(n)
    q=np.zeros(m)
    for t in range(1,iters+1):
        i=u.argmin()
        p[i]+=1
        v+=X[i]
        j=v.argmax()
        q[j]+=1
        u+=X[:,j]
    print('value',u.min()/iters,v.max()/iters)
    for i in np.argsort(-p)[:12]:
        if p[i]>0:print(rows[i][0],round(p[i]/iters,4),rows[i][1],np.exp(rows[i][2]))
    print('angles',[(round(i/m,4),round(q[i]/iters,4)) for i in np.argsort(-q)[:12] if q[i]>0])
    return p/iters,q/iters
if __name__=='__main__':
    s=Samples()
    rows=scan(s.torus())+scan(s.mont())
    X=display(rows)
    p,q=play(X,rows)
