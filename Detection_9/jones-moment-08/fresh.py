"""Annular wrapping tests.  The braid words run from top to bottom."""
from functools import lru_cache
p = 1000003
A = 2
d = (-A*A - pow(A,-2,p))%p

def inv(w):
    return [-s for s in reversed(w)]

x=[-3,2,1,1,2,4,4,4,3,2]
y=[-4,3,2,-1,-1,2,1,1,2,2,1,4,4,4,4,4]
u=x+inv(y)
T=[4,3,2,1,1,2,3,4]
B=u+T+inv(u)

def double(w):
    return [j if s>0 else -j for s in w for j in (2*abs(s),2*abs(s)-1,2*abs(s)+1,2*abs(s))]

def pair(n,i):
    # i is 1-based left position of a cup
    return (-1,)*(i-1)+(i,i-1)+(-1,)*(n-i-1)

@lru_cache(None)
def join(s,i):
    # cap positions i,i+1 in s.  i is 0-based.
    a,b=s[i:i+2]
    if a<0 and b<0:
        return None,0
    t=list(s)
    if a!=i+1:
        if a>=0: t[a]=b
        if b>=0: t[b]=a
    t[i:i+2]=[i+1,i]
    return tuple(t), int(a==i+1)

def act(v,w):
    """Divide each crossing by the coefficient of its identity term."""
    for k in w:
        h=pow(A,-2 if k>0 else 2,p)
        a=dict(v)
        for s,c in v.items():
            t,r=join(s,abs(k)-1)
            if t:
                a[t]=(a.get(t,0)+c*h*(d**r))%p
        v={s:c for s,c in a.items() if c}
    return v

def contract(v,i):
    # cap i,i+1 and renumber.  i is 1-based.
    a={}
    for s,c in v.items():
        t,r=join(s,i-1)
        if t:
            z=tuple(b-2 if b>=i+1 else b for b in t[:i-1]+t[i+1:])
            a[z]=(a.get(z,0)+c*(d**r))%p
    return {s:c for s,c in a.items() if c}

def top(w=B,i=4,j=1):
    return contract(act({pair(5,i):1},w),j).get((-1,)*3,0)

def cable(w=B,i=4,j=1):
    a=2*i-2
    s=(-1,)*a+(a+3,a+2,a+1,a)+(-1,)*(6-a)
    v=act({s:1},double(w))
    return contract(contract(v,2*j),2*j-1).get((-1,)*6,0)

def trace(w=B,post=()):
    res=0
    for i in [1,2]:
        a=pair(3,i)
        v=contract(act({a+(4,3):1},w),1)
        res+=act(v,post).get(a,0)
    return res%p

def add(a,key,val):
    if val:
        a[key]=a.get(key,0)+val
        if not a[key]: del a[key]

def exact(v,w):
    # Keys are a link state and the exponent of A. Remove the crossing's
    # overall A^sign as in act.
    for j in w:
        h= -2 if j>0 else 2
        a=dict(v)
        for (s,k),c in v.items():
            t,r=join(s,abs(j)-1)
            if not t: continue
            if r:
                add(a,(t,k+h-2),-c)
                add(a,(t,k+h+2),-c)
            else:
                add(a,(t,k+h),c)
        v=a
    return v

def exact_trace(w=B,post=()):
    a={}
    for i in [1,2]:
        g=pair(3,i)
        v=exact({(g+(4,3),0):1},w)
        z={}
        for (s,k),c in v.items():
            t,r=join(s,0)
            if not t: continue
            out=tuple(b-2 if b>=2 else b for b in t[2:])
            if r:
                add(z,(out,k-2),-c)
                add(z,(out,k+2),-c)
            else:
                add(z,(out,k),c)
        for (s,k),c in exact(z,post).items():
            if s==g: add(a,k,c)
    return a

def writhe(w=B):
    labels=[1,2,3,4,5]
    ori=[0,1,-1,1,-1,1]
    z=0
    for j in w:
        i=abs(j)-1
        z+=(1 if j>0 else -1)*ori[labels[i]]*ori[labels[i+1]]
        labels[i],labels[i+1]=labels[i+1],labels[i]
    assert labels==[1,2,3,4,5]
    return z

if __name__=='__main__':
    if not __debug__:
        raise SystemExit("Run with Python assertions enabled")
    res=len(B),top(),cable(),trace()
    print("crossings, top, cable, trace at A=2 modulo 1000003",res)
    assert res==(60,0,861674,939087)
    g=pair(5,4)
    assert exact({(g,0):1},B)=={(g,-4):1}
    v=exact_trace()
    assert sum(pow(2,k,p)*c for k,c in v.items())%p==trace()
    assert writhe()==-4 and sum(1 if j>0 else -1 for j in B)==8
    assert all((k+20)%4==0 for k in v)
    W={-(k+20)//4:c for k,c in v.items()}
    print('W(t)',sorted(W.items()))
    print('det',sum(c*(-1 if k%2 else 1) for k,c in W.items()))
