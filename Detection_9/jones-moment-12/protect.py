from adv12check import W, inc, inverse, windows
P=1000000007
def info(w):
    edges,pairs=inc(5,w)
    entry=inverse(edges)
    terminals=[]
    for wire in (1,2):
        labels=[i for i,g in enumerate(w) if abs(g) in (wire,wire-1)]
        terminals+=labels[:1]+labels[-1:]
    e2=edges[:]
    N=max(y for p in edges for y in p[:2])+1
    top=0
    bot=N
    for j in range(1,len(w)+1):
        i=-j
        a,b,s=e2[i]
        e2[i]=a if a else bot,b if b else bot,s
        if abs(w[i])==1:break
    e2.append((top,bot,0))
    f=inverse(e2)
    v=[f(i,-1) for i in range(len(w))]
    assert f(-1,-1)==1
    print([(i,w[i],entry(i,i),v[i],edges[i]) for i in terminals])
    print('null controls',v.count(0),'max',max(map(abs,v)))
    return v
if __name__=='__main__': info(W)


def vals(a,b,c,s,t):
    d=a*c-b*b
    u,v,w = 1-s*a-t*c+s*t*d, a-t*d,c-s*d
    mid = [v,w,v+w-2*b]
    return [u,d] + mid + [x+k*y for x in (u,d) for y in mid for k in (-1,1)]
T=[35,306,5,309]
def crosscheck():
    edges,pairs=inc(5,W)
    f=inverse(edges)
    gain=info(W)
    n=0
    for i in T:
        nbr=[v if u==i else u for u,v,_ in pairs if i in (u,v) and (v if u==i else u) not in T]
        assert len(nbr)==3
        for j in nbr:
            for l in T:
                for eps in (1,-1):
                    s,t=edges[i][2],edges[j][2]
                    a=f(i,i)*gain[l]**2+s*f(l,l)
                    b=eps*f(i,j)*gain[l]
                    c=f(j,j)
                    ss=s*edges[l][2]
                    res=vals(a,b,c,ss,t)
                    if set(res)&{1,-1}:print('bad',i,j,l,eps,a,b,c,ss,t,res)
                    n+=1
    print(n,'interior checks')
if __name__=='__main__':crosscheck()


def badpoints():
    edges,pairs=inc(5,W)
    f=inverse(edges)
    g=info(W)
    def roots(desc,fun):
        for a,b in zip(fun(0),fun(1)):
            assert abs(a)!=1,desc
            if a!=b:
                for r in (1,-1):
                    if (r-a)%(b-a)==0:
                        yield ((r-a)//(b-a),desc)
    D=[]
    for i,(_,_,s) in enumerate(edges):
        D+=list(roots(i,lambda z:[f(i,i)+g[i]**2*z,1-s*(f(i,i)+g[i]**2*z)]))
    for i,j,o in pairs:
        if i in T and j in T:continue
        s,t=edges[i][2],edges[j][2]
        D+=list(roots((i,j),lambda z:vals(f(i,i)+g[i]**2*z,o*(f(i,j)+g[i]*g[j]*z),f(j,j)+g[j]**2*z,s,t)))
    from collections import Counter
    print('integer exceptions',len(D),Counter(r for r,d in D))
if __name__=='__main__':badpoints()
