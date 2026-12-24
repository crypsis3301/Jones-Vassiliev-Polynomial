"""Low-rank interlacement obstruction. Standard library only."""
from itertools import combinations, permutations
from collections import Counter

def subsets(bits):
    while bits:
        yield bits
        bits &= bits - 1

def indices(bits):
    for b in subsets(bits):
        yield (b & -b).bit_length()-1

def rank(vectors):
    B={}
    for v in vectors:
        while v:
            i=v.bit_length()
            if i not in B:
                B[i]=v
                break
            v ^= B[i]
    return len(B)

def reps(r):
    n=2**r-1
    transforms=[]
    for i in range(r):
        for j in range(r):
            if i!=j:
                transforms.append([1<<((x^(((x>>i)&1)<<j))-1) for x in range(1,n+1)])
    used=set()
    for S in range(1,1<<n):
        if S in used: continue
        used.add(S)
        todo=[S]
        while todo:
            p=todo.pop()
            inds=list(indices(p))
            for T in transforms:
                q=sum(T[i] for i in inds)
                if q not in used:
                    used.add(q)
                    todo.append(q)
        X=[i+1 for i in indices(S)]
        if rank(X)==r: yield X

def compare(a,b):
    return a&b in (a,b)

def antichains(cols,r,prefix=()):
    if len(prefix)>=r:
        yield prefix
    for i,c in enumerate(cols):
        if len(cols)-i+len(prefix)<r: break
        yield from antichains([z for z in cols[i+1:] if not compare(c,z)],r,prefix+(c,))

def transpose(C,n):
    return [sum(1<<i for i,c in enumerate(C) if c>>j&1) for j in range(n)]

def betti(C,n):
    faces=set()
    for c in C:
        f=(1<<n)-1-c
        z=f
        while z:
            faces.add(z)
            z=(z-1)&f
    if sum((-1)**z.bit_count() for z in faces)!=-1: return None
    F=[0]+list(faces)
    index={f:i for i,f in enumerate(F)}
    return len(F)-2*rank(sum(1<<index[f^(1<<j)] for j in indices(f)) for f in F)

def interval(C):
    for c in C:
        if c.bit_count()<=2 or c.bit_count()>8: continue
        inter=set(c&d for d in C)
        inter.discard(0)
        if not any(all((max(T)-min(T)+1)==len(T)
                       for d in inter for T in [[i for i,t in enumerate(P) if d>>t&1]])
                   for P in permutations(indices(c))):
            return False
    return True

def paths(C,n):
    def options(c):
        intersections=set(c&d for d in C)
        intersections.discard(0)
        for P in permutations(indices(c)):
            if P[0]>P[-1]: continue
            if all(max(T)-min(T)+1==len(T)
                   for d in intersections for T in [[i for i,t in enumerate(P) if d>>t&1]]):
                yield P
    if any(c.bit_count()>8 for c in C): return True
    choices=sorted([list(options(c)) for c in C],key=lambda S:(len(S),-len(S[0]) if S else 0))
    def solve(i,V,W):
        if i==len(choices): return True
        def build(P,j,v,V,W):
            if j==len(P): return solve(i+1,V,W)
            a,b=P[j-1],P[j]
            for t in (2*b,2*b+1):
                if W[a]==W[b]:
                    if V[v]==V[t] and build(P,j+1,t^1,V,W): return True
                else:
                    U=[V[v] if x==V[t] else x for x in V]
                    X=[W[a] if x==W[b] else x for x in W]
                    if build(P,j+1,t^1,U,X): return True
            return False
        return any(build(P,1,v,V,W) for P in choices[i] for v in (2*P[0],2*P[0]+1))
    return solve(0,list(range(2*n)),list(range(n)))

def canonical(C,n):
    if n>len(C):
        return canonical(transpose(C,n),len(C))
    return min(tuple(sorted(sum(1<<P[j] for j in indices(c)) for c in C))
               for P in permutations(range(n)))

motif=(17,18,36,40,15)

def example():
    from math import comb
    P=[(0,1),(1,2),(2,3),(3,4),(1,5),(3,6)]
    N=[(0,5),(2,5),(2,6),(4,6),(0,4),(0,5),(2,6)]
    C=motif+motif[::2][:2]
    print('example',rank(C),betti(C,6))
    poly=Counter()
    for S in range(1<<len(P+N)):
        V=list(range(7))
        size=0
        for i,(a,b) in enumerate(P+N):
            if (i<len(P))^(S>>i&1):
                V=[V[a] if v==V[b] else v for v in V]
                size+=1
        circles=2*len(set(V))-7+size
        for k in range(circles):
            j=S.bit_count()-circles+1+2*k
            poly[j]+=(-1)**S.bit_count()*comb(circles-1,k)
    print('bracket',sorted((k,v) for k,v in poly.items() if v))
    print('determinant',abs(sum((-1)**(k//2)*v for k,v in poly.items())))

def main(r):
    count=Counter()
    for X in reps(r):
        count['reps']+=1
        n=len(X)
        cols=[sum((((x&y).bit_count())%2)<<i for i,x in enumerate(X)) for y in range(1,2**r)]
        for C in antichains(cols,r):
            if rank(C)!=r: continue
            R=transpose(C,n)
            if any(compare(a,b) for a,b in combinations(R,2)): continue
            count['reduced']+=1
            h=betti(C,n)
            if h is None: continue
            count['zero']+=1
            if h==0: continue
            count['mixed']+=1
            if not interval(C) or not interval(R): continue
            count['interval']+=1
            if not paths(C,n) or not paths(R,len(C)): continue
            count['survivors']+=1
            assert r==4 and sorted([n,len(C)])==[5,6] and h==2
            assert canonical(C,n)==canonical(motif,6)
    print(r,count,flush=True)

if __name__=='__main__':
    example()
    for r in range(1,5): main(r)
