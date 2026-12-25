"""Test individual marked corners against direct cyclic closure and sum trees."""
from fractions import Fraction as F
from functools import lru_cache
from pathlib import Path
from math import comb
import runpy

audit=runpy.run_path(str(Path(__file__).with_name('count-review.py')))
w,z,c=[audit[name] for name in ('w','z','c')]
step=audit['step']

@lru_cache(None)
def trees(n):
    if n==0:return (None,)
    return tuple((a,b) for r in range(n) for a in trees(r) for b in trees(n-1-r))

def label(tree):
    visits=[]
    adjacency=[]
    parity=[]
    def walk(t,parent,part):
        v=len(adjacency)
        adjacency.append([])
        parity.append(part)
        if v!=0:
            adjacency[v].append(parent)
            adjacency[parent].append(v)
        visits.append(('E' if v else 'S',v))
        for child in t:
            if child is None:
                visits.append(('S',v))
            else:
                walk(child,v,1-part)
                visits.append(('E',v))
    walk(tree,None,0)
    assert [sum(i==v for _,i in visits) for v in range(len(adjacency))]==[3]*len(adjacency)
    return visits,adjacency,parity

def close(visits):
    # Each letter retains the index of its terminal corner after contraction.
    seq=list(range(len(visits)))
    hit=set()
    while True:
        word=''.join(visits[i][0] for i in seq)
        k=(word+word[:3]).find('SEEE')
        if k<0:return hit
        seq=seq[k:]+seq[:k]
        hit.add(seq[3])
        seq=seq[3:]

def check_tree(tree):
    visits,adj,parity=label(tree)
    hit=close(visits)
    out=[]
    for L,power in [(6,1),(4,2)]:
        state=frozenset({0,1})
        blocked=set()
        for i,(a,v) in enumerate(visits):
            if i:state=step(state,a=='S',L)
            if 0 in state:assert i not in hit
            else:blocked.add(v)
        for color in (0,1):
            marked={v for v,d in enumerate(parity) if d==color and v not in blocked}
            mixed=sum(0<sum(j in marked for j in nei)<3 for v,nei in enumerate(adj)
                      if parity[v]!=color)
            out.append((power,len(marked),mixed))
    return out,len(hit)

def test(limit):
    checks=0
    hits=0
    totals={1:[0],2:[0]}
    for n in range(1,limit+1):
        freq={}
        assert len(trees(n))==comb(2*n,n)//(n+1)
        for t in trees(n):
            out,h=check_tree(t)
            checks+=1
            hits+=h
            for key in out:freq[key]=freq.get(key,0)+1
        for p in totals:
            totals[p].append(sum(count*(w**n*z**b*c**j)**p
                for (power,b,j),count in freq.items() if power==p))
    print('tree shapes, distinct terminal hits counted per tree',checks,hits)
    for L,p in [(4,2),(6,1)]:
        size,roots,rules,d=audit['grammar'](L,p)
        div=d//audit['scale']
        rows=[[1]+[0]*(size-1)]
        for n in range(1,limit+1):
            row=[0]*size
            for l,r in zip(rows,reversed(rows)):
                for o,i,j,k in rules:
                    row[o]+=l[i]*r[j]*k
            assert totals[p][n]==F(sum(row[i] for i in roots),div**n)
            rows.append(row)
        print('direct coefficients agree for L',L,'through',limit)

if __name__=='__main__':
    if not __debug__:raise RuntimeError('enable assertions')
    test(10)
