"""Greedy obstruction to grouping signings for the fixed ordered bipyramid."""
from itertools import combinations

edges=[(i,(i+1)%5) for i in range(5)]+[(j,i) for i in range(5) for j in (5,6)]
def tree(indices):
    sets=[{i} for i in range(7)]
    for i in indices:
        p,q=edges[i]
        a,b=sets[p],sets[q]
        if a==b:
            return False
        for v in a|b:
            sets[v]=a|b
    return True

edgesets={frozenset(t) for t in combinations(range(15),6) if tree(t)}
assert len(edgesets)==1805
vectors=[]
for t in sorted(edgesets,key=lambda t:sorted(t)):
    active=[not any(t.symmetric_difference((i,j)) in edgesets for j in range(i))
            for i in range(15)]
    v=[(1 if i in t else -1)*(-3 if active[i] else 1) for i in range(15)]
    vectors.append(((-1)**sum(active), v))
b=sum(a for a,v in vectors)
assert abs(b)==1
probe=1000003
signs=[]
masks=[]
for m in range(0,2**15,2):
    row=[-1 if m>>i&1 else 1 for i in range(15)]
    signs.append(row)
    masks.append(m)
# Signed tree sums at t=-1, with an overall sign removed.
z=[0]*(2**15)
for t in edgesets:
    z[sum(1<<i for i in t)]=1
for j in range(15):
    for i in range(len(z)):
        if i>>j&1==0:
            u=i|(1<<j)
            z[i],z[u]=z[i]+z[u],z[i]-z[u]
kept=[]
linear=[]
units=0
def dot(a,b):
    return sum(x*y for x,y in zip(a,b))
for m,s in zip(masks,signs):
    if abs(z[m])!=1:
        continue
    d=[dot(w,s) for a,w in vectors]
    counts={}
    for u,(a,w) in zip(d,vectors):
        counts[u]=counts.get(u,0)+a
    if sum(map(abs,counts.values()))!=1:
        continue
    units+=1
    if any(dot(r,s)%probe==0 for r in linear):
        continue
    coeff=[a*pow(2,u,probe) for u,(a,w) in zip(d,vectors)]
    total=sum(coeff)
    r=[sum((b*x-total*a)*w[i] for x,(a,w) in zip(coeff,vectors))%probe for i in range(15)]
    assert dot(r,s)%probe==0
    kept.append(m)
    linear.append(r)
print('Unit assignments',units,'pairwise incompatible subset',len(kept))
print('First ten incompatible masks',kept[:10])
