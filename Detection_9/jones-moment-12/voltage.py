from adv12check import W,inv,reverse_sweep
from joint12check import expand
def walk(w,X):
    x=X[:]
    for t in w:
        i=abs(t)-1
        d=x[i+1]-x[i]
        yield x[:],abs(d)
        x[i]+=d if t>0 else -d
        x[i+1]+=d if t>0 else -d
    yield x,None

def alternatives(l,x,depth=0):
    for j in range(1,len(x)):
        if j==abs(l): continue
        y=expand(l,j)
        vals=[v for _,v in walk(y,x)]
        if 1 not in vals: return y
    if depth>0:
        for j in range(1,len(x)):
            if j==abs(l):continue
            y=expand(l,j)
            r=[]
            for k,(z,v) in zip(y,walk(y,x)):
                if v!=1: r.append(k);continue
                a=alternatives(k,z,depth-1)
                if not a: break
                r.extend(a)
            else:return r
    return None
if __name__=='__main__':
    for k in [0,3,6]:
        w=[-1]*k+W+[1]*k
        X=[0,1,-2-k,-2-k,-2-k]
        issues=[(i,l,x) for i,(l,(x,d)) in enumerate(zip(w,walk(w,X))) if d==1 and not alternatives(l,x,2)]
        print('issues',k,len(issues),issues[:10])
