from pathlib import Path
def strips(word,signs):
    p={i:i for i in word}
    arcs=set(zip(word,word[1:]+word[:1]))
    for i,j in arcs:
        if (j,i) in arcs and p[i]!=p[j]:
            assert signs[i]==signs[j]
            a,b=sorted((p[i],p[j]))
            p={k:(a if y==b else y) for k,y in p.items()}
    leaders=sorted(set(p.values()))
    v=[leaders.index(i) for i in word if p[i]==i]
    x=[sum(signs[j] for j in p if p[j]==i) for i in leaders]
    return v,x,leaders
def core(v,s,p=1000000007,y=7):
    W,x,I=strips([abs(z)-1 for z in v],s)
    n=len(x)
    print('r',n,'strips',I,x,flush=True)
    N=1<<n
    a=[0]*N
    d=(-y-pow(y,-1,p))%p
    D=[pow(d,i,p) for i in range(2*n+3)]
    sites=[]
    for i in range(n):
        u=W.index(i)
        v=W.index(i,u+1)
        sites.append((u,(u-1)%(2*n),v,(v-1)%(2*n),x[i]%2))
    def rec(i,b,L):
        if i==n:
            a[b]=D[len(set(L))-1+b.bit_count()]
            return
        j,k,l,m,t=sites[i]
        def merge(z,u,v):
            return z.replace(z[u:u+1],z[v:v+1])
        rec(i+1,b,merge(merge(L,j,m),k,l))
        R=merge(merge(L,j,l),k,m) if t else merge(merge(L,j,k),l,m)
        rec(i+1,b+(1<<i),R)
    rec(0,0,bytes(range(2*n)))
    for i,h in enumerate(x):
        z=pow(-y*y,h,p); m=1<<i
        for j in range(0,N,2*m):
            for k in range(j,j+m):
                u=a[k]; w=(a[k+m]-u)*z
                a[k]=(u+w)%p
                a[k+m]=(u-w)%p
    assert a[0]==D[n]
    Z=[i for i,h in enumerate(a) if h==D[n]]
    print('hits',len(Z),[[I[j]+1 for j in range(n) if i>>j&1] for i in Z[:20]])
    return Z
if __name__=='__main__':
    import ast
    _,v,s,log=ast.literal_eval(Path(__file__).with_name('control_candidate.txt').read_text()[4:])
    core(v,s)
