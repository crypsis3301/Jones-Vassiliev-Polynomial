"""Exact Laurent bracket for a three-input tangle. Run with python3 -IB."""
from collections import defaultdict
from math import comb
from itertools import product

def add(*terms):
    d = defaultdict(int)
    for x in terms:
        for i,c in x.items():
            d[i] += c
    return {i:c for i,c in d.items() if c}

def shift(x,i=0,f=1):
    return {j+i:c*f for j,c in x.items()}

one = {0:1}
delta = {-2:-1,2:-1}
def times(x,y):
    return add(*(shift(x,i,c) for i,c in y.items()))

def divide(x,y):
    ans = {}
    k = max(y)
    while x:
        j = max(x)
        assert j-min(x) >= k-min(y)
        assert x[j] % y[k] == 0
        ans[j-k] = x[j]//y[k]
        x = add(x,shift(y,j-k,-ans[j-k]))
    return ans

def pair(caps):
    p = [None]*12
    for i,j in caps:
        p[i],p[j] = j,i
    assert None not in p
    return tuple(p)

top = pair([(i,i+1) for i in range(0,12,2)])
bottom = pair([(i,(i+1)%12) for i in range(1,12,2)])
def cup(p,i):
    j=i+1
    a,b = p[i],p[j]
    if a==j:
        return p,delta
    q=list(p)
    q[i],q[j],q[a],q[b]=j,i,b,a
    return tuple(q),one

def inv(w):
    return [-i for i in w[::-1]]

def cable(word):
    out=[]
    for i in word:
        j=5+2*abs(i)
        out.extend([k if i>0 else -k for k in (j,j-1,j+1,j)])
    return out

# 0-based strand positions, 1-based braid generators. Singles move left under pairs.
def setup():
    order=list(range(12))
    sh=[]
    for pos,label in enumerate([0,3,4,7,8]):
        j=order.index(label)
        while j>pos:
            sh.append(j)
            order[j-1],order[j]=order[j],order[j-1]
            j-=1
    assert order==[0,3,4,7,8,1,2,5,6,9,10,11]
    left,right=[1,1],[2,2]
    return sh+cable(left+right+inv(left)+inv(right))+inv(sh)

def move(v,i,mode):
    u={}
    for p,c in v.items():
        q,m=cup(p,abs(i)-1)
        d=times(c,m)
        if mode=='X':
            x,y=times(c,shift(delta,0,-1)),d
        else:
            s=1 if i>0 else -1
            x,y=shift(c,s),shift(d,-s)
        for a,b in ((p,x),(q,y)):
            u[a]=add(u.get(a,{}),b)
    return {p:c for p,c in u.items() if c}

def close(v):
    result={}
    for p,c in v.items():
        q=p
        for i in range(1,11,2):
            q,m=cup(q,i)
            c=times(c,m)
        assert q==bottom
        result=add(result,c)
    return result

def evaluate(w):
    v={top:one}
    for i in w:
        v=move(v,i,'braid')
    for bits in product(range(2),repeat=3):
        u=v
        for x,i in zip(bits,(1,5,9)):
            if x:
                u=move(u,i,'X')
        f=close(u)
        if bits==(0,0,0):
            assert f==one
        elif bits==(1,1,1):
            assert f
            return f
        else:
            assert not f

def vanishes(x,sign):
    # order at A^4=sign for a Laurent polynomial supported in one mod-4 class
    start=min(x)
    assert all((k-start)%4==0 for k in x)
    return next(h for h in range(len(x)+1) if sum(c*sign**((k-start)//4)*comb((k-start)//4,h) for k,c in x.items()))

def base():
    # Horizontal, vertical coordinates before rotation.
    def h(p,q):
        f,g=p
        r,s=q
        return times(f,r),add(times(f,s),times(g,r),times(delta,times(g,s)))
    def v(p,q):
        return h(p[::-1],q[::-1])[::-1]
    def reflect(p):
        return tuple({-i:c for i,c in x.items()} for x in p)
    crossing=({1:1},{-1:1})
    two=h(crossing,crossing)
    part=h(v(crossing,crossing),crossing)
    part=h(v(part,two),reflect(h(two,crossing)))
    t=v(part,two)
    assert add(t[0],times(delta,t[1]))=={-6:1}
    f,g=h(t,reflect(t))
    assert add(f,times(delta,g))==one
    return g

def vector(p):
    return [p.get(k,0) for k in range(min(p),max(p)+1,4)]

if __name__=='__main__':
    w=setup()
    assert len(w)==56
    h=evaluate(w)
    r=divide(h,add(one,shift(times(delta,delta),0,-1)))
    g=base()
    assert min(r)==-38 and vector(r)==[1,-4,5,-1,-7,13,-10,0,10,-12,6,1,-4,3,-1]
    assert min(g)==-26 and vector(g)==[2,-8,18,-30,36,-30,12,12,-30,36,-30,18,-8,2]
    print('crossings',len(w))
    for a,x,orders in [('H',h,(2,2)),('R',r,(2,2)),('g',g,(4,1))]:
        assert (vanishes(x,1),vanishes(x,-1))==orders
        print(a,'min',min(x),'max',max(x),'at +1,-1',orders)
        print(vector(x))
    from math import gcd
    k=g
    for l in range(1,21):
        assert gcd(*k.values())==2**l
        assert (vanishes(k,1),vanishes(k,-1))==(6*l-2,3*l-2)
        assert max(k)-min(k)==108*l-56
        k=times(r,times(k,g))
    print('Tangle recursions checked through 20 leaves.')
