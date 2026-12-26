"""Exact invariant interval test over arbitrary powers and return braids."""
from fractions import Fraction as F
from itertools import product
from algebra_test import matrix,B,mul

def normalized(q,h,right):
    u=y=F(1)
    if h is None:
        if (q>1) == right: u=F(0)
        else: y=F(0)
    else:
        v=q**h
        u,y=u/max(1,v),v/max(1,v)
    return u,y

def ray(q,cell,L):
    for right,k in enumerate(cell):
        a,b=normalized(q,k,right)
        yield (a,0,-q*(b-a)/(q-1),b) if L else (b,(b-a)/(q-1),0,a)

def cells(bound):
    return [(None,-bound)]+[(i,i) for i in range(1-bound,bound)] +[(bound,None)]

def check(q,c,limit=6):
    a,b,x,y=(sum(q**i*co for i,co in z.items()) for z in matrix(B))
    U3=next(ray(q,(3,3),False))
    err=None
    success=0
    for j,k in product(cells(limit),repeat=2):
        for h in ([(0,0)] if j==(0,0) else [(None,-98),(98,None)]):
            vectors=[]
            for s,t,u,z in product(ray(q,h,True),ray(q,j,False),ray(q,k,True),c):
                m=mul(mul(mul(U3,s),t),u)
                X,Y=m[0]+z*m[1],m[2]+z*m[3]
                Xp=a*X+b*Y
                for r in (-20,20):
                    Yp=(x+r*(q-1))*X+(y+r)*Y
                    vectors.append((Xp,Yp/Xp))
            signs=[v[0] for v in vectors]
            ratios=[v[1] for v in vectors]
            if (min(signs)<=0<=max(signs)
                or min(ratios)<=c[0]+(c[1]-c[0])/10
                or max(ratios)>=c[1]-(c[1]-c[0])/10):
                print("FAIL",q,j,k,h,tuple(float(y) for y in [min(signs),max(signs),min(ratios),max(ratios)]))
                return False
            low=min(abs(v) for v in signs)
            if err is None or low<err:err=low
            success+=1
    print("PASS",q,success,err,float(err))
    return success==325 and err>(50000 if q==2 else 500)
if __name__=='__main__':
    for q,c in [(F(2),[F("0.4291"),F("0.4298")]),(F(1,2),[F("0.9096"),F("0.9100")])]:
        if not check(q,c): raise SystemExit("failed")
