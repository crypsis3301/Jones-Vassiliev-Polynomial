"""Finite certificate for rational crossing diagrams and the simultaneous seam construction.
Run with python3 -IB barrier12.py. Every matrix inverse is verified over Z.
"""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from adv12check import W, inc, certificate
from joint12check import construction

def matrix_entries(edges,root):
    names=sorted({v for a,b,s in edges for v in (a,b)}-{root})
    n=len(names)
    label={v:i for i,v in enumerate(names+[root])}
    endpoints=[(label[a],label[b]) for a,b,s in edges]
    L=[{} for i in names]
    for (a,b),(_,_,s) in zip(endpoints,edges):
        for x,y in ((a,b),(b,a)):
            if x<n:
                L[x][x]=L[x].get(x,0)+s
                if y<n:L[x][y]=L[x].get(y,0)-s
    # Sparse row operations modulo a convenient number. No assumption on
    # the modulus is needed. We check the proposed integral inverse directly.
    p=2**127-1
    rows=[{j:x%p for j,x in r.items() if x} for r in L]
    rhs=[{i:1} for i in range(n)]
    for i in range(n):
        k=min((j for j in range(i,n) if i in rows[j]),key=lambda j:len(rows[j]))
        for a in rows,rhs:a[i],a[k]=a[k],a[i]
        c=pow(rows[i][i],-1,p)
        for a in rows,rhs:
            a[i]={j:x*c%p for j,x in a[i].items()}
        for j in range(n):
            if i==j or i not in rows[j]: continue
            b=rows[j][i]
            for a in rows,rhs:
                row=a[j]
                for h,x in a[i].items():
                    t=(row.get(h,0)-b*x)%p
                    if t:row[h]=t
                    else:row.pop(h,None)
    G=[{j:(x+p//2)%p-p//2 for j,x in r.items()} for r in rhs]+[{}]
    for i,r in enumerate(L):
        check={}
        for h,c in r.items():
            for j,t in G[h].items():check[j]=check.get(j,0)+c*t
        assert {j:t for j,t in check.items() if t}=={i:1}
    def f(i,j):
        a,b=endpoints[i]
        c,d=endpoints[j]
        return G[a].get(c,0)-G[b].get(c,0)-G[a].get(d,0)+G[b].get(d,0)
    return f

def data(r,w,opening):
    assert opening%2==1
    for i in range(1,r-1):
        seq=[abs(t) for t in w if abs(t) in (i,i+1)]
        assert sum(x!=y for x,y in zip(seq,seq[1:]+seq[:1]))>=4
    edges,pairs=inc(r,w)
    # The top black sector and bottom black sector of the open pair
    # were identified in the trace. Split those vertices again.
    top=(opening-1)//2
    bottom=max(x for a,b,_ in edges for x in (a,b))+1
    open_edges=edges[:]
    for h in range(len(w)-1,-1,-1):
        a,b,s=edges[h]
        open_edges[h]=(bottom if a==top else a,bottom if b==top else b,s)
        if abs(w[h])==opening:break
    f=matrix_entries(open_edges+[(top,bottom,0)],bottom)
    assert f(-1,-1)==1
    G=[f(i,-1) for i in range(len(w))]
    def fixed(i,j):
        return f(i,j)-G[i]*G[j]
    ends=[]
    for wire in (opening,opening+1):
        crossings=[i for i,t in enumerate(w) if abs(t) in (wire-1,wire)]
        ends.extend((crossings[0],crossings[-1]))
    return fixed,G,[s for a,b,s in edges],ends,pairs

def pair(a,b,c,s,t):
    d=a*c-b*b
    u,v,w=1-s*a-t*c+s*t*d,a-t*d,c-s*d
    mid=[v,w,v+w-2*b]
    return [u,d]+mid+[x+j*y for x in (u,d) for y in mid for j in (-1,1)]

def original():
    f,g,S,E,pairs=data(5,W,1)
    print('Terminals',[(i,S[i],f(i,i),g[i]) for i in E])
    assert E==[35,306,5,309]
    assert [S[i] for i in E]==[-1,1,-1,-1]
    assert [f(i,i) for i in E]==[-48,-26,-25,-13]
    assert [abs(g[i]) for i in E]==[5,3,3,4]
    assert len([(i,j)for i,j,o in pairs if i in E and j in E])==2
    maxintercept=0
    num=0
    def test(a):
        nonlocal num,maxintercept
        assert not {1,-1}.intersection(a),a
        num+=len(a)
        maxintercept=max([maxintercept]+list(map(abs,a)))
    for i,s in enumerate(S):
        test([f(i,i),1-s*f(i,i)])
    for i,j,o in pairs:
        test(pair(f(i,i),o*f(i,j),f(j,j),S[i],S[j]))
    print('Ordinary',num,maxintercept)
    n=0
    for i in E:
        nbr=[v if u==i else u for u,v,_ in pairs if i in (u,v) and (v if u==i else u) not in E]
        assert len(nbr)==3
        for j in nbr:
            for l in E:
                for sign in (-1,1):
                    a=f(i,i)*g[l]**2+S[i]*f(l,l)
                    b=sign*f(i,j)*g[l]
                    test(pair(a,b,f(j,j),S[i]*S[l],S[j]))
                    n+=1
    assert n==96
    print('Including seams',num,maxintercept)
    return maxintercept+1

def large(M,k):
    _,w,_=construction(k,[1])
    assert len(w)==56*k+11
    f,g,S,E,pairs=data(8,w,7)
    m=min(abs(f(i,i)) for i in range(len(w)))
    a=max(abs(f(i,i)) for i in range(len(w)))
    b=max(x*x for x in g)
    print('Amplifier',k,len(w),m,a,b,flush=True)
    return m,a,b
if __name__=='__main__':
    assert __debug__
    certificate()
    M=original()
    print('Threshold',M)
    u,U,b=large(M,8)
    v,V,c=large(M,16)
    assert u>M and b==c==1 and v-(U+M)>M
    from fractions import Fraction
    fixed=Fraction(13,4)
    for s in (-1,1):
        for t in (-1,1):
            const=pair(s*fixed,0,t*fixed,s,t)
            assert all(x==0 or abs(x)>1 for x in const)
    print('Verified two sizes and outer seam constant terms.')


def expand_left_right(a,b):
    assert a<0<1<b
    w=[-2]*(-a)+[1]+[2]*(b-a)+[3]+[-2]*(b-1)
    out=[]
    h=0
    for t in w:
        if t!=2 and t!=-2:
            out.append(t)
            continue
        l=abs(h-a)
        r=abs(b+1-h)
        j=1 if l>=r else 3
        i=j if t>0 else -j
        out.extend([-i,t,i,t,-i])
        h+=t//2
    assert h==1
    return out
def grow(a,b):
    w=expand_left_right(a,b)
    for i in (1,2):
        seq=[abs(t) for t in w if abs(t) in (i,i+1)]
        assert sum(x!=y for x,y in zip(seq,seq[1:]+seq[:1]))>=4
    # Black sectors 0,2,4. Only the middle one changes its index.
    edges=[]
    top=2
    mid=top
    for x in w:
        i=abs(x)
        s=1 if x>0 else -1
        if i==2:
            edges.append((mid,mid+1,s))
            mid+=1
        else:
            edges.append((0 if i==1 else 1,mid,-s))
    f=matrix_entries(edges+[(top,mid,0)],mid)
    assert f(-1,-1)==1
    g=[f(i,-1) for i in range(len(w))]
    print('Spread',a,b,len(w),'nonzero range',min(abs(y) for y in g if y),max(map(abs,g)))
    return [(f(i,i)-v*v,v*v,s) for i,(v,(_,_,s)) in enumerate(zip(g,edges))]
