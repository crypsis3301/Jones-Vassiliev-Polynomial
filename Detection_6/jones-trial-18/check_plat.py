"""Verify both ten-strand plat witnesses and their blackboard two-parallels."""
p,A = 1000003,2
B = pow(A,-1,p)
D = -(A*A+B*B)%p
def inv(w):
    return [-a for a in reversed(w)]
def comm(u,v):
    return u+v+inv(u)+inv(v)
def cab(w,s):
    s=s[:]
    out=[]
    for i in w:
        k=abs(i)-1
        h=sum(s[:k])
        a,b=s[k:k+2]
        for j in range(b):
            for l in range(a,0,-1):
                out.append((1 if i>0 else -1)*(h+j+l))
        s[k:k+2]=[b,a]
    return out
def plat(leaf,n):
    r=comm(comm(comm([1,1],leaf),[4,3,3,-4]),[5,5])
    c=[i+1 if i>0 else i-1 for i in cab(r,[2,1,1,1,1,2])]
    return [2,2]*n+[-8,-8]*n+c+[1,-3,7,-9]
def pairing(caps,d):
    t=[0]*(10*d)
    for i,j in caps:
        for a in range(d):
            u,v=(i-1)*d+a,j*d-1-a
            t[u],t[v]=v,u
    return tuple(t)
def bracket(w,d):
    v={pairing([(1,2),(3,4),(5,6),(7,8),(9,10)],d):1}
    for i in cab(w,[d]*10):
        a,b=(A,B) if i>0 else (B,A)
        x,y=abs(i)-1,abs(i)
        u={}
        for t,c in v.items():
            l,r=t[x],t[y]
            if l==y:
                u[t]=(u.get(t,0)+c*(a+b*D))%p
            else:
                u[t]=(u.get(t,0)+a*c)%p
                s=list(t)
                s[x],s[y],s[l],s[r]=y,x,r,l
                s=tuple(s)
                u[s]=(u.get(s,0)+b*c)%p
        v=u
    h=pairing([(1,10),(2,3),(4,5),(6,7),(8,9)],d)
    ans=0
    for t,c in v.items():
        S=set(range(10*d))
        while S:
            c=c*D%p
            j=min(S)
            while j in S:
                S.remove(j)
                S.remove(t[j])
                j=h[t[j]]
        ans=(ans+c)%p
    return ans
X = [2,2]
Y = [3,4]*3
for name,leaf in [('X', X), ('commutator', comm(X,Y))]:
    rows = [[bracket(plat(leaf,n),j) for j in (1,2)] for n in (0,1)]
    print(name,rows,flush=True)
    expected = {'X': [[89757,188836],[89757,892733]],
                'commutator': [[842752,233995],[842752,446005]]}
    assert rows == expected[name] and D == 749998
    assert rows[0][0] == rows[1][0] != D and rows[0][1] != rows[1][1]
