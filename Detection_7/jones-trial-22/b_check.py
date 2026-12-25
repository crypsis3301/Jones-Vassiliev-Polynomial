"""Recompute the two polynomial invariants in b.md with integral Laurent arithmetic."""
from collections import Counter
from itertools import permutations
from functools import reduce

L = (3,3,2,3,2,-1,-1,3,-2,-3,-3,2,-3,-2,-1,-2,3,3,2)
R = (-2,3,3,-2,-1,2,-1,-3,-3,-3,2,1,3)

def add(*polys):
    out = Counter()
    for p in polys:
        out.update(p)
    return {i:c for i,c in sorted(out.items()) if c}

def mul(p,q):
    return add(*({a+b:u*v for a,u in p.items()} for b,v in q.items()))

def alex(word):
    # Unreduced Burau, last principal minor of I-B, normalized by symmetry and value 1.
    I=[[{0:1} if i==j else {} for j in range(4)] for i in range(4)]
    B=I.copy()
    for x in word:
        i,j=abs(x)-1,abs(x)
        s=1 if x>0 else -1
        if s<0: i,j=j,i
        B[i],B[j]=[add(mul(a,{0:1,s:-1}),mul(b,{s:1})) for a,b in zip(B[i],B[j])],B[i]
    def det_term(p):
        sign=(-1)**sum(a>b for i,a in enumerate(p) for b in p[i+1:])
        return reduce(mul,[add(I[i][j],mul(B[i][j],{0:-1})) for i,j in enumerate(p)],{0:sign})
    d=add(*(det_term(p) for p in permutations(range(3))))
    assert sum(d.values()) in [1,-1] and (min(d)+max(d))%2==0
    f=mul(d,{-(min(d)+max(d))//2:sum(d.values())})
    assert all(f[-k]==v for k,v in f.items())
    return f

def jones(word):
    # Each matching has four upper and four lower ends. Track a state at each crossing.
    delta={-2:-1,2:-1}
    start=tuple(range(4,8))+tuple(range(4))
    states={start:{0:1}}
    for x in word:
        i,j=3+abs(x),4+abs(x)
        s=1 if x>0 else -1
        nxt={}
        for m,p in states.items():
            nxt[m]=add(nxt.get(m,{}),mul(p,{s:1}))
            q=mul(p,{-s:1})
            a,b=m[i],m[j]
            n=list(m)
            if a==j:
                q=mul(q,delta)
            else:
                n[a],n[b],n[i],n[j]=b,a,j,i
            n=tuple(n)
            nxt[n]=add(nxt.get(n,{}),q)
        states=nxt
    w=sum(1 if x>0 else -1 for x in word)
    result={}
    for m,p in states.items():
        unseen=set(range(8))
        loops=0
        while unseen:
            i=next(iter(unseen))
            loops+=1
            while i in unseen:
                unseen.remove(i)
                unseen.remove(m[i])
                i=start[m[i]]
        for _ in range(loops-1): p=mul(p,delta)
        result=add(result,p)
    result=mul(result,{-3*w:(-1 if w%2 else 1)})
    assert all(k%4==0 for k in result)
    return dict(sorted((-k//4,v) for k,v in result.items()))

for word in (L,R):
    p=list(range(4))
    for x in word:
        i,j=abs(x)-1,abs(x)
        p[i],p[j]=p[j],p[i]
    assert len({0,p[0],p[p[0]],p[p[p[0]]]})==4
    print("V",jones(word))
    print("Delta",alex(word))
P = {-6:1,-5:-2,-4:2,-3:-2,-2:1,1:2,2:-2,3:2,4:-1}
assert jones(L)==jones(R)==P
u = {1:1,0:-2,-1:1}
D = add(*[reduce(mul,[u]*k,{0:c}) for k,c in enumerate([1,0,-8,-14,-7,-1])])
assert alex(L)==D and alex(R)=={0:1}
assert sum((-1 if i%2 else 1)*v for i,v in D.items())==1
print("Both certificates verified.")
