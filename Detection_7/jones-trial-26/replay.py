"""Integer bracket verification for both older witnesses and the new recursion."""
from collections import defaultdict
from math import comb, factorial
from pathlib import Path
import runpy

if not __debug__:
    raise RuntimeError("Use Python without -O")
ring = runpy.run_path(str(Path(__file__).with_name("order20.py")))
reduce20, norm = ring["reduce20"], ring["norm"]
one = (1,0,0,0,0,0,0,0)
top = (1,0,3,2,5,4)
outer = (5,2,1,4,3,0)

def inv(word):
    return [-k for k in word[::-1]]

def comm(a,b):
    return a+b+inv(a)+inv(b)

def bracket(word,bottom,signs):
    """Use matching states, then close with delta^(circles-1)."""
    state = {(top,0):1}
    wr = 0
    signs = list(signs)
    for k in word:
        i = abs(k)-1
        j = i+1
        s = 1 if k>0 else -1
        wr += signs[i]*signs[j]*s
        signs[i],signs[j] = signs[j],signs[i]
        out = defaultdict(int)
        for (a,r),v in state.items():
            if a[i]==j:
                out[a,r-3*s] -= v
            else:
                out[a,r+s] += v
                b = list(a)
                b[i],b[j],b[a[i]],b[a[j]]=j,i,a[j],a[i]
                out[tuple(b),r-s] += v
        state = {k:v for k,v in out.items() if v}
    assert all(signs[i]==-signs[bottom[i]] for i in range(6))
    out = defaultdict(int)
    for (a,r),v in state.items():
        loops = {0:0,2:1,6:2}[sum(i==j for i,j in zip(a,bottom))]
        for l in range(loops+1):
            p = r-3*wr+4*l-2*loops
            assert p%4==0
            out[-p//4] += (-1)**abs(wr+loops)*comb(loops,l)*v
    return {k:v for k,v in out.items() if v}

def first_term(p):
    assert sum(p.values())==1
    for n in range(1,32):
        moment = sum(v*k**n for k,v in p.items())
        if moment:
            c,r = divmod(moment,factorial(n))
            assert not r
            return n,c
    raise AssertionError

X = [-2]+[1]*10+[2]
Y = [-3,-2,-1,-1,2,3]
g = comm(X,Y)
p = bracket(g+[3,4]*6+inv(g),outer,[1,-1]*3)
assert (min(p),max(p))==(-19,25) and first_term(p)==(5,-600)
a = reduce20(p)
m = norm(a)
assert m==429580484401
print("84 crossings: mod Phi20",a,"norm",m)

g = comm([2,2,4,4],[-3,-3])
D = [1,2]*3
E = [2,4]
for i in range(3):
    for j in ([1,2] if i==0 else [2]):
        w = g+D*(10*j)+inv(g)+E
        p = bracket(w,top,[1,-1,-1,1,1,-1])
        assert first_term(p)==(6+2*i, -120*j*(-9)**i)
        r = reduce20(p)
        if j==2:
            assert r==one
        if i==0:
            assert r==ring['evaluation'](j)
            assert max(p)-min(p)==30*j+18
            if j==1:
                assert norm(r)==39055818038761
                print("86 crossings: mod Phi20",r,"norm",norm(r))
        print("i, j, diagram cost, first Taylor correction (degree, coefficient)",i,j,len(w),first_term(p))
    g=comm(g,D)
print("All exact Python checks passed.")
