import numpy as np
import math, itertools,random,sys
from functools import lru_cache
from collections import Counter
N=96
def setup(M=N):
    global q,u,e,d,c,twist,isum
    q=np.exp(1j*np.pi*(np.arange(M)+0.36)/M)
    u=q**0.25;e=u**2+u**-2;d=e**2-1;c=d*d-d-1
    isum=1/(q+q**-1)
    twist={n:np.array([(-u**-3)**n,u**n,q**(-2*n),(-q**-1)**n,q**n]) for n in range(-200,201)}
setup()
def rot(X):
    v,w,m,n,r=X;h=(v-w)/e;y=(r-n)*isum;x=n+y/q;z=(m-x-y/q**2)/d
    return np.array([e*w+h,h,d*x+y*q**2+z,-y*q+z,y/q+z])
def num(X):
    v,w,m,n,r=X
    V=(v+d*w)/e; J=(m+d*n+c*r)/d
    return np.log(np.mean(abs(V)**2)),np.mean(np.log(abs(J)))
def cross(X):
    v,w,m,n,r=X
    Y=abs(X)**2
    a=np.log(Y[:2]);b=np.log(Y[2:])*.5
    return np.max(a),np.max(np.mean(b,axis=-1)),np.mean(np.max(b,axis=0)),np.mean(np.max(a,axis=0)),a,b
def product(x,y):
    if y==x==2: raise ValueError
    return 2 if 2 in {x,y} else x^y
def T(n):
    return twist[n],n%2,str(n)
def R(x):
    X,p,s=x;return rot(X),2-p,'R('+s+')'
def P(*a):
    X,p,s=a[0];s=[s]
    for Y,q,t in a[1:]:
        p=product(p,q);X=X*Y;s.append(t)
    return X,p,' '.join(s)
def frac(n,m):
    if n<0:
        X,p,s=frac(-n,m);return X.conj(),p,'-'+s
    if n==0:return T(0)
    if m==1:return T(n)
    X,p,s=P(T(n//m),R(frac(-(n%m and m),n%m)))
    return X,p,f'{n}/{m}'
def gen_rat(m):
    return [frac(n,d) for d in range(2,m+1) for n in range(1,d) if math.gcd(n,d)==1]
def gen_mont(m,lim):
    A=gen_rat(m)
    for k in range(2,lim+1):
        for a in itertools.combinations_with_replacement(A,k):
            try:X=P(*a)
            except ValueError:continue
            for n in range(-k-1,2):
                yield R(P(T(n),X))
def scan(gen,save=False):
    best=[];cnt=0; mix=[]
    for X,p,s in gen:
        if p==2:continue
        D,F,B,G,a,b=cross(X)
        if D<.1:continue
        cnt+=1
        info=(s,p,round(D,3),round(F,3),round(B,3),round(G,3))
        best.append((B/D,info))
        if B>G and save:
            mix.append((info,a.ravel(),b.ravel()))
        if B>D:
            print('pass',info,flush=True)
    print('all',cnt,'possible',len(mix))
    for x in sorted(best)[-18:]:print(x)
    if save:
        inum,a,b=zip(*mix)
        np.savez('bridge_tmp.npz',n=np.array([i[0] for i in inum]),a=np.array(a),b=np.array(b))
if __name__=='__main__':scan(gen_mont(int(sys.argv[1]),int(sys.argv[2])))
