"""Checks for the simultaneous smoothing obstruction in joint.md, standard library."""

def inv(w):
    return [-t for t in reversed(w)]

def det(a):
    # Bareiss elimination
    a=list(map(list,a))
    n=len(a)
    if not n:
        return 1
    sign=p=1
    for i in range(n-1):
        j=next((j for j in range(i,n) if a[j][i]),None)
        if j is None:
            return 0
        if j!=i:
            sign=-sign
            a[j],a[i]=a[i],a[j]
        for j in range(i+1,n):
            for l in range(i+1,n):
                val=a[j][l]*a[i][i]-a[j][i]*a[i][l]
                assert val%p==0
                a[j][l]=val//p
        p=a[i][i]
    return sign*a[-1][-1]

def expand(t,r):
    # Put a nonzero coefficient on e_r at each letter of the new word.
    eps=1 if t>0 else -1
    i=abs(t)
    step=1 if i>r else -1
    j=i-step
    assert j!=i and r!=i
    g=list(range(r,j,step))
    return g+[-eps*j,t,eps*j,t,-eps*j]+inv(g)

def rewrite(w,r):
    return [a for t in w for a in expand(t,r)]

A=[1,-2]
B=[4,-5]
Ap=[2,-3]
Bp=[5,-6]
delta=list(range(1,7))

def construction(k,old):
    beta=[t+6 if t>0 else t-6 for t in old]
    H=A*k+B*k
    w=(rewrite(inv(B)*k,3)+rewrite(Bp*k,3)+rewrite(inv(A)*k,4)
        +rewrite(Ap*k,4)+delta+rewrite(beta,6))
    assert len(w)==56*k+6+len(rewrite(beta,6))
    return H,w,delta+beta

def prime_word(k,b,old):
    # Cancel exactly the chains and seam pairs in the four powers.
    front=[]
    for part,r in [(inv(B),3),(Bp,3),(inv(A),4),(Ap,4)]:
        ends=[]
        center=[]
        for t in part*k:
            i=abs(t)
            j=i-1 if i>r else i+1
            g=expand(t,r)
            ends.append(g[:abs(j-r)])
            center.append(expand(t,j))
        out=ends[0][:]
        for idx,w in enumerate(center):
            if idx:
                last,now=ends[idx-1],ends[idx]
                if len(last)<len(now):
                    assert now[:-1]==last
                    turn=now[-1]
                    if out[-1]==-turn:
                        out.pop()
                    else:
                        out.append(turn)
                else:
                    assert last[:-1]==now
                    turn=-last[-1]
                    if w[0]==-turn:
                        w=w[1:]
                    else:
                        out.append(turn)
            out+=w
        out+=inv(ends[-1])
        assert len(out)<=10*k+4
        front+=out
    betaplus=list(old)+[t for i in range(1,b) for t in (i,-i)]
    beta=[t+6 if t>0 else t-6 for t in betaplus]
    w=front+delta+rewrite(beta,6)
    for i in range(1,b+5):
        seq=[abs(t) for t in w if abs(t) in (i,i+1)]
        assert sum(x!=y for x,y in zip(seq,seq[1:]+seq[:1]))>=4
    return w

def shortened(w):
    # Free cancellation after commuting disjoint letters.
    ans=[]
    for t in w:
        j=len(ans)-1
        while j>=0 and abs(abs(ans[j])-abs(t))>1:
            j-=1
        if j>=0 and ans[j]==-t:
            ans.pop(j)
        else:
            ans.append(t)
    return ans

def eye(d):
    return [tuple(int(i==j) for j in range(d)) for i in range(d)]

def cols(w,d):
    z=eye(d)
    for t in w:
        i=abs(t)-1
        eps=1 if t>0 else -1
        if i>0:
            z[i-1]=tuple(x-eps*y for x,y in zip(z[i-1],z[i]))
        if i<d-1:
            z[i+1]=tuple(x+eps*y for x,y in zip(z[i+1],z[i]))
        yield z[i]
    yield z

def matrix(w,d):
    return list(cols(w,d))[-1]

def D(w,d):
    return det([[x-y for x,y in zip(u,v)] for u,v in zip(eye(d),matrix(w,d))])

def T(t,v):
    w=list(v)
    j=abs(t)-1
    w[j]+=(1 if t>0 else -1)*((w+[0])[j+1]-([0]+w)[j])
    return tuple(w)

def apply(w,v):
    for t in reversed(w):
        v=T(t,v)
    return v

def q6(v):
    return sum(x*(x-y) for x,y in zip(v[:6],v[1:6]+(0,)))

def checks(k,b,old,reduce=False):
    H,w,target=construction(k,old)
    if reduce=="prime":
        w=prime_word(k,b,old)
    elif reduce:
        w=shortened(w)
        assert len(w)<=40*k+22+sum(5+2*(abs(t)-1) for t in old)
    d=b+5
    U=list(cols(H+w,d))
    assert U[-1]==matrix(target+H,d)
    labels=U[len(H):-1]
    signed=D(target,d)
    assert signed==D(old,b-1)!=0
    sizes=[]
    for j,t in enumerate(w):
        wd=w[:j]+w[j+1:]
        # Closed braid determinants for deletion and for a switch.
        deleted=D(wd,d)
        switched=D(w[:j]+[-t]+w[j+1:],d)
        assert signed+switched==2*deleted
        other=abs(signed-deleted)
        v=labels[j]
        if not any(v[6:]):
            assert signed-deleted==(1 if t>0 else -1)*signed*q6(v)
        else:
            z=apply(inv(target),v)
            assert z[5] and not any(z[:3])
            qtail=D(old,b-1)
            # Direct block decomposition using an extra rank-one term.
            a=[[x-y for x,y in zip(u,vv)] for u,vv in zip(eye(b-1),matrix(old,b-1))]
            zt=z[6:]
            for p,x in enumerate(zt):
                y=(0,)+zt+(0,)
                a[p]=[v+u*(y[p+2]-y[p]) for v,u in zip(a[p],zt)]
            # Columns of I - R - z z^T S.
            # determinant gives D*(1+q_tail) since -z^T S(I-R)^-1 z = q_tail.
            qtail=det(a)-qtail
            assert signed-deleted==(1 if t>0 else -1)*(signed*(q6(z)-z[5]*z[6])+qtail)
        sizes.append((abs(deleted),other,abs(switched)))
    print('strands',b+6,'k',k,'cost',len(w),'D',signed,'minima',*map(min,zip(*sizes)))


def bracket(w,n):
    # a^(-exp(w)) times the bracket at a = exp(pi i/4), in Gaussian integers.
    through=tuple(range(n,2*n))+tuple(range(n))
    states={through:1}
    for t in w:
        i=abs(t)-1+n
        out=states.copy()
        for s,number in states.items():
            j,l=s[i:i+2]
            if j==i+1:
                continue  # a contractible circle gives zero
            y=list(s)
            y[i],y[i+1],y[j],y[l]=i+1,i,l,j
            v=tuple(y)
            out[v]=out.get(v,0)+number*(-1j if t>0 else 1j)
        states={s:x for s,x in out.items() if x}
    ans=0
    for s,number in states.items():
        # Trace closure survives exactly for a single component.
        old=set()
        x=0
        while x not in old:
            old.update((x,s[x]))
            x=through[s[x]]
        if len(old)==2*n:
            ans+=number
    return ans

def bracket_check():
    from itertools import product
    count=0
    for n,length in [(3,5),(5,4)]:
        letters=[j for j in range(1-n,n) if j]
        for w in product(letters,repeat=length):
            assert bracket(w,n)==(-1j)**(n-1)*D(w,n-1)
            count+=1
    H,w,target=construction(2,[])
    w=shortened(w)
    assert bracket(w,7)==-1
    for j in range(len(w)):
        v=w[:j]+w[j+1:]
        assert bracket(v,7)==-D(v,6)
    print(count,'short braid root brackets plus',len(w)+1,'seven-strand closures checked')
    for r in (3,4,6):
        for i in range(1,9):
            if i==r:
                continue
            for eps in (-1,1):
                w=expand(eps*i,r)
                co=list(cols(w,8))
                assert co[-1]==matrix([eps*i],8)
                assert all(z[r-1] for z in co[:-1])
                j=i-1 if i>r else i+1
                vals=[v[j-1] for v in list(cols(expand(eps*i,j),8))[:-1]]
                d=eps*(i-j)
                assert vals==[1,-d,2,d,1]

if __name__=='__main__':
    bracket_check()
    for k in (1,2,3,5,8,12):
        checks(k,1,[],True)
    for k in (2,5):
        checks(k,3,[1,1,1,2],True)
        checks(k,3,[1,-2,1,-2],True)
        checks(k,5,[1,-2,3,-4]*3,True)
    checks(3,1,[],"prime")
    checks(3,3,[1,-2,1,-2],"prime")
    checks(3,5,[1,2,-3,-4],"prime")
