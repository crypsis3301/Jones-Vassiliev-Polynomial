import numpy as np
import itertools,sys,math,random
from functools import cache
@cache
def lk(n,j):
    if n==0:return {()} if j==0 else set()
    if n<j or j<0:return set()
    T=set()
    if j>0:T|={x+(-1,) for x in lk(n-1,j-1)}
    for x in lk(n-1,j+1):
        i=n-2-x[::-1].index(-1)
        T.add(x[:i]+(n-1,)+x[i+1:]+(i,))
    return T
def TL(a,i):
    x,y=a[i:i+2]
    if x==i+1:return 1
    if x==y==-1:return 0
    b=list(a)
    if x!=-1:b[x]=y
    if y!=-1:b[y]=x
    b[i]=i+1;b[i+1]=i
    return tuple(b)
def rep(n,j,t,s,th):
    N=n*t
    p=sorted(a for a in lk(N,j) if t==1 or all(a[i]!=i+1 for i in range(0,N,2)))
    u=np.exp(.25j*th)[:,None];d=-(u**2+u**-2)
    Z={}
    for i,k in enumerate(p):
        Z[k]=np.zeros((len(th),len(p)),complex)
        Z[k][:,i]=1
    u=u if s>0 else 1/u
    L=abs(s)-1 if t==1 else 2*abs(s)-1
    for pos in ([L] if t==1 else [L,L-1,L+1,L]):
        A={}
        for k,m in Z.items():
            a=TL(k,pos)
            if a==1:A[k]=A.get(k,0)-u**-3*m
            else:
                A[k]=A.get(k,0)+u*m
                if a!=0:A[a]=A.get(a,0)+m/u
        Z=A
    return np.array([Z[k] for k in p]).transpose((1,0,2))
def setup(n,M):
    global P,theta
    theta=np.pi*(np.arange(M)+.81723)/M
    P=[{s:rep(n,j,t,s,theta) for i in range(1,n) for s in (i,-i)}
        for t in [1,2] for j in range(n*t-2,-1,-2)]
    print([r[1].shape for r in P])
def mat(Z,w):
    m=Z[w[0]]
    for s in w[1:]:m=m@Z[s]
    return m
def per(A):
    return np.log(np.max(np.abs(np.linalg.eigvals(A)),axis=-1))
def scores(w):
    a,b=[np.max(np.array([per(mat(z,w)) for z in s]),axis=0) for s in [P[:2],P[2:]]]
    return 2*np.max(a),np.mean(b),a,b
def inv(w):return tuple(-s for s in reversed(w))
def kerns(M):
    x=(1,-3)
    for m in range(1,M+1):
        yield x*m
        for n in range(1,M+1):
            y=(2,)+x*n+(-2,)
            yield x*m+y
            yield x*m+inv(y)
            yield x*m+y+inv(x*m)+inv(y)
if __name__=='__main__':
    setup(4,48)
    for w in kerns(6):
        D,B,a,b=scores(w)
        if D>0.01:print(round(B/D,3),round(B,3),round(D,3),w)
        else:print(round(B,3),round(D,3),w)
