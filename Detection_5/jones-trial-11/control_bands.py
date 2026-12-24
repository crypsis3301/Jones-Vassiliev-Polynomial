"""Verify the switched knots and coherent two-change band surgeries directly."""
from collections import defaultdict,Counter
from itertools import combinations
from functools import lru_cache
from pathlib import Path
import ast
def arrangements(v,s):
    for i in range(len(v)):
        w=v[i:]+v[:i]
        A=[]
        for x in w[:len(s)]:
            if -x in A:break
            A.append(x)
            if len(A)>1:
                P=list(map(abs,A))
                pairs=[(i,j) for i,j in combinations(P,2) if s[i-1]!=s[j-1]]
                if pairs:yield P,w[len(A):],pairs

def parallel(P,Q,s,side):
    n=len(s)
    t={i:x for i,x in enumerate(s,1)}
    row=P+[i+n for i in reversed(P)]
    cap=[i+2*n for i in P]
    for i in P:
        t[i+n]=-t[i]
        t[i+2*n]=t[i]
    for x in Q:
        i=abs(x)
        if i in P:
            step=side*t[i]*(1 if x<0 else -1)
            cap.extend([i,i+n,i+2*n][::step])
        else:cap.append(i)
    return [row,cap],t

def layer(words,p=1000000007,y=7):
    # Assign an incoming and outgoing dart to each occurrence
    visits=defaultdict(list)
    mates=[]
    for w in words:
        start=len(mates)
        for i in w:
            a=len(mates)
            visits[i].append(a)
            mates.extend([a-1,a+2])
        mates[start]=len(mates)-1
        mates[-1]=start
    # Process crossings in a greedy order to reduce the number of open ends
    halves={i:(a,a+1,b,b+1) for i,(a,b) in visits.items()}
    edges={i:{min(k,mates[k]) for k in h} for i,h in halves.items()}
    remain=set(visits)
    boundary=set()
    order=[]
    while remain:
        i=min(remain,key=lambda i:len(boundary^edges[i]))
        boundary^=edges[i]
        order.append(i)
        remain.remove(i)
    d=(-y-pow(y,-1,p))%p
    weight={s:[(-pow(y,h*s,p))%p for h in (1,2)] for s in (-1,1)}
    states={bytes(mates):0}
    layers=[]
    for i in order:
        a,b,c,e=halves[i]
        nxt={}
        steps=[]
        for k in states:
            for z in (((a,e),(b,c)),((a,c),(b,e))):
                v=bytearray(k)
                h=1
                for u,w in z:
                    f,g=v[u],v[w]
                    if f==w:h=h*d%p
                    else:v[f],v[g]=g,f
                    v[u]=v[w]=255
                t=nxt.setdefault(bytes(v),len(nxt))
                steps.append((t,h))
        layers.append((i,len(nxt),steps))
        states=nxt
    assert len(states)==1
    def bracket(signs):
        current=[1]
        for i,m,arcs in layers:
            nxt=[0]*m
            x,y=weight[signs[i]]
            for j,u in enumerate(current):
                a,h=arcs[2*j]
                b,k=arcs[2*j+1]
                nxt[a]+=u*x*h
                nxt[b]+=u*y*k
            current=[z%p for z in nxt]
        return current[0]
    return bracket,d

def measure(v,s,verbose=False):
    n=len(s)
    t=dict(enumerate(s,1))
    f,d=layer([list(map(abs,v))])
    assert f(t)==d
    singles=[]
    for i in t:
        t[i]*=-1
        if f(t)==d:singles.append(i)
        t[i]*=-1
    if verbose:print('single hits',singles,flush=True)
    hits=[]
    tested=0
    widths=Counter()
    vals=Counter()
    for num,(P,Q,pairs) in enumerate(arrangements(v,s)):
        if verbose and num%50==0:print('progress',num,tested,flush=True)
        for side in (1,-1):
            w,t=parallel(P,Q,s,side)
            f,d=layer(w)
            assert f(t)==d*d%1000000007
            for i,j in pairs:
                for k in (n+i,n+j,2*n+i,2*n+j):t[k]*=-1
                z=f(t)
                vals[z]+=1
                if z==d*d%1000000007:hits.append((P,i,j,side))
                tested+=1
                for k in (n+i,n+j,2*n+i,2*n+j):t[k]*=-1
    print('tested',tested,'residues',len(vals),'modular hits',len(hits),hits[:2])
    return singles,hits
if __name__=='__main__':
    _,v,s,log=ast.literal_eval(Path(__file__).with_name('control_candidate.txt').read_text()[4:])
    measure(v,s,True)
