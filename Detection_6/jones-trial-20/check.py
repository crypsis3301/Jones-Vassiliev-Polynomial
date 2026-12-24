"""Trial 20 finite checks. Run with python3 -IB jones-trial-20/check.py."""
from itertools import permutations
from math import comb
from pathlib import Path
import runpy

def braid_actions():
    S = list(permutations(range(5)))
    G = [a for a in S if sum(x>y for i,x in enumerate(a) for y in a[i+1:])%2==0]
    def perm(*pairs):
        p=list(range(5))
        for i,j in pairs:
            p[i-1],p[j-1]=p[j-1],p[i-1]
        return tuple(p)
    def times(a,b):
        return tuple(a[j] for j in b)
    def inv(a):
        return tuple(a.index(j) for j in range(5))
    def wreath(x,y):
        a,b,i=x
        c,d,j=y
        if i:
            c,d=d,c
        return times(a,c),times(b,d),i^j
    def label(x):
        return (x,inv(x),1)
    def core(a,b):
        return times(times(a,inv(b)),a)
    def gen(C,mul,e):
        seen={e}
        todo=[e]
        while todo:
            a=todo.pop()
            for b in C:
                ab=mul(a,b)
                if ab not in seen:
                    seen.add(ab)
                    todo.append(ab)
        return len(seen)
    e=G[0]
    for a in G:
        for b in G:
            assert wreath(wreath(label(a),label(b)),label(a))==label(core(a,b))
    A=[a for a in G if a!=e and times(a,a)==e]
    B=[a for a in S if sum(i!=j for i,j in enumerate(a))==2]
    C=[label(x) for x in G]
    assert (len(A),len(B),len(C))==(15,10,60)
    assert gen(A,times,e)==60 and gen(B,times,e)==120
    assert gen(C,wreath,(e,e,0))==7200
    z=perm((1,2),(3,5))
    rows=[(A, times,[perm((1,2),(3,4)),perm((1,3),(2,4)),z]),
          (B, times,[perm((1,2)),perm((2,3)),perm((3,4))]),
          (C, wreath,[label(e),label(perm((1,4),(2,3))),label(z)])]
    for cls,mul,front in rows:
        assert set(front)<=set(cls)
        triple=list(front)
        for i in (0,1)*6:
            a,b=triple[i:i+2]
            triple[i:i+2]=[mul(mul(a,b),a),a]
        assert triple!=front and set(triple)<=set(cls)
    print('All 3 Hurwitz actions, their class generators, and all 3600 core updates passed.')

def permutations_check():
    for s in range(2,9):
        standard=list(range(2*s-1))
        for pi in permutations(range(s)):
            word=standard.copy()
            word[0::2]=[2*j for j in pi]
            if word==standard:
                continue
            k=1+max(j for j,a in enumerate(word) if a!=j)
            reduced=word[:k]+standard[:k][::-1]
            assert all(a!=b for a,b in zip(reduced,reduced[1:]))
    print('Separated-letter cancellation checked through 8 moving letters.')

def indicator():
    for p,h in [(2,1),(2,4),(3,2),(5,3),(7,2),(11,1)]:
        k=p**h-1
        for x in range(-3*p**h,3*p**h+1):
            v=comb(x-1,k) if x>0 else (-1)**k*comb(k-x,k)
            assert v%p==int(x%(k+1)==0)
    print('Simultaneous test indicator checked on positive, zero and negative differences.')

def torus_formula():
    from collections import Counter
    for M in range(30,301,30):
        u,v=M+1,2*M+1
        assert (u-1)*(v-1)//2==M*M
        P=Counter({0:1})
        for i in range(2,M+1,2):
            P[i]+=1
            P[i+2*M]-=1
        assert sum(P.values())==1 and max(P)-min(P)==3*M
        for n in range(3*M+3):
            assert P[n]-P[n-2]==int(n==0)-int(n==u+1)-int(n==v+1)+int(n==u+v)
    print('Auxiliary torus formula checked for M=30,60,...,300.')

if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions.')
    braid_actions()
    permutations_check()
    indicator()
    torus_formula()
    previous=Path(__file__).resolve().parents[1]/'jones-trial-19'/'check.py'
    checks=runpy.run_path(str(previous))
    for name in ['polynomial','tensor','double','torus_probe']:
        checks[name]()

def projected_trace():
    from collections import defaultdict
    from math import comb

    def join(p,i):
        j=i+1
        a,b=p[i],p[j]
        if a==j:
            return p,1
        q=list(p)
        q[i],q[j],q[a],q[b]=j,i,b,a
        return tuple(q),0

    def loops(p):
        seen=set()
        count=0
        for a in range(8):
            if a in seen:
                continue
            count+=1
            while a not in seen:
                seen.update((a,p[a]))
                a=(p[a]+4)%8
        return count

    I=(4,5,6,7,0,1,2,3)
    X={(I,0,1):1,(join(I,4)[0],0,0):-1}
    for i in [2,1,3,2]*3:
        Y=defaultdict(int,X)
        for (p,k,l),v in X.items():
            q,m=join(p,3+i)
            Y[q,k+1,l+m]+=v
        X=Y
    trace=defaultdict(int)
    for (p,k,l),v in X.items():
        h=l+loops(p)-1
        for i in range(h+1):
            trace[k+h-2*i]+=v*(-1)**h*comb(h,i)
    assert {k:v for k,v in trace.items() if v} == {
        -4:1,-2:1,0:1,2:1,4:1,10:-1,12:-1,14:-1,18:1}

def coprimality():
    def bits(degrees):
        return sum(1 << i for i in degrees)
    def gcd(x,y):
        while y:
            while x and x.bit_length() >= y.bit_length():
                x ^= y << (x.bit_length()-y.bit_length())
            x,y = y,x
        return x
    A = bits([0,1,2,4,5,7,8,10,12,13])
    B = [0,2,3,4,7,8,9,10,11]
    assert gcd(A,bits(B)) == gcd(A,bits([11-i for i in B])) == 1

if __name__=='__main__':
    projected_trace()
    coprimality()
    print('Projected double and polynomial coprimality checks passed.')
