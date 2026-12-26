"""Read cyclic partial transfers on 5 strands, allow four-braid words."""
from runpy import run_path
from pathlib import Path
from math import gcd, factorial
import sys
here = Path(__file__).resolve().parent
src = Path(sys.argv[1]) if len(sys.argv)>1 else here.parents[1]
jvp=run_path(str(src/'01-applications'/'JVP_check.py'))
cyc=run_path(str(here.parent/'jones-moment-27'/'cycle_check.py'))
globals().update({k:cyc[k] for k in 'ONE D start finish smooth topology normalize jones add mul bend turn'.split()})
U={-4:1,4:1}
def block(w):
    return [('cup',0)] + [(1 if s>0 else -1,abs(s)-1) for s in w] + [('cap',3)]
def transfers(B):
    assert topology(start(3)+B+finish(3))[0]==1
    wr=topology(start(3)+B+finish(3))[1]
    v=smooth(start(3)+B)
    mu=normalize(v.get((5,4,3,2,1,0),{}),wr)
    state_1=[('cup',0),('cup',0)]
    state_2=[('cup',0),('cup',1)]
    def tv(o):
        return {k:normalize(p,wr) for k,p in smooth(o+B).items()}
    assert tv(state_1)==smooth(state_1)
    la=tv(state_2).get(next(iter(smooth(state_2))),{})
    assert jones(start(3)+B+finish(3))==add(ONE,add(la,mul(U,mu)))
    return la,mu,wr
def brief(p):
    if not p:return 'zero'
    assert all(i%4==0 for i in p)
    return (min(p)//4,max(p)//4,p[min(p)],p[max(p)],gcd(*p.values()))
a,b,c,F,comm=[jvp[key] for key in ['a','b','c','F','comm']]
def choices():
    for p,g in [(2,a),(3,b),(5,c+[-s for s in c])]:
        yield p,comm(g,F)

def at_one(P,r):
    # At the first nonzero Taylor coefficient the r-th Euler moment
    # equals r! times that coefficient.
    f=[sum((j//-4)**k*v for j,v in P.items()) for k in range(r+1)]
    assert not any(f[:-1]) and f[-1]%factorial(r)==0
    return f[-1]//factorial(r)

def check():
    assert __debug__
    specs={
        2:(52,1,4,32,{2:(-3,-3)}),
        3:(92,2,12,-27,{3:(-9,-9)}),
        5:(1396,4,-480,2**3*5**15,{2:(-116,-112),5:(-15,-14)})}
    for p,w in choices():
        n,r,lead,low,ex=specs[p]
        B=block(w)
        x,y,wr=transfers(B)
        assert wr==0 and len(w)==n
        assert at_one(x,r)==-2*lead and at_one(y,r)==lead
        assert gcd(*x.values())==gcd(*y.values())==p
        assert x[max(x)]//p==low and max(x)==max(y)+4
        for q,pair in ex.items():
            assert tuple(min(i//-4 for i,v in f.items() if (v//p)%q)
                         for f in (x,y)) == pair
        print('prime',p,'cost',n,'first degree',r,'leading mu',lead)
        print('lambda and mu in x=t^-1, lowest, highest, ends, content:',brief(x),brief(y))
        print('lowest t degrees after division at exceptional primes',ex)
        if p==2:
            # Direct closure and cap checks in two orders with label-one twists.
            T=bend([(-1,0),(-1,1)]*3)
            L,M,wt=transfers(T)
            assert wt==2
            for seq in (T+B+T,B+T+T):
                assert jones(start(3)+seq+finish(3))==add(ONE,add(mul(mul(L,L),x),mul(U,mul(mul(M,M),y))))
                assert jones(start(3)+turn(0)+seq+finish(3),2)==D
            print('Two mixed closures and two unlink brackets verified')
if __name__=='__main__':
    check()
