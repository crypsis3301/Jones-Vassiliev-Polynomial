"""Irreducibility certificate for H=t^19 W over F_37.

Coefficients of all polynomials are in ascending order.
Multiplication and powering take place modulo H.
"""
w=[1,-6,22,-61,138,-269,463,-715,1001,-1277,1485,-1564,1468,-1180,721,-150,-448,983,-1376,1583,-1597,1449,-1194,895,-608,370,-197,88,-29,4,3,-3,1]
def trim(a):
    while a and a[-1]==0: a.pop()
    return a
def red(a,b,p):
    a=trim([v%p for v in a])
    while len(a)>=len(b):
        c=a[-1]*pow(b[-1],-1,p)%p
        for i,y in enumerate(b): a[i-len(b)]=(a[i-len(b)]-c*y)%p
        trim(a)
    return a
def gcd(a,b,p):
    while b:a,b=b,red(a,b,p)
    return len(a)-1
def mul(a,b,p):
    c=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        if x:
            for j,y in enumerate(b):c[i+j]+=x*y
    return red(c,w,p)
def frob(a,p):
    m=[1]
    for c in bin(p)[2:]:
        m=mul(m,m,p)
        if c=='1':m=mul(m,a,p)
    return m
def certify():
    p=37
    assert len(w)==33 and w[0]==w[-1]==1
    x=[0,1]
    for i in range(1,33):
        x=frob(x,p)
        if i==16:
            y=x+[0,0]
            y[1]-=1
            degree=gcd(w,trim([v%p for v in y]),p)
            print("mod 37, degree gcd(H,t^(37^16)-t)",degree)
            assert degree==0
    print("mod 37, t^(37^32) modulo H",x)
    assert x==[0,1]

if __name__=='__main__':
    if not __debug__:
        raise SystemExit("Run with Python assertions enabled")
    certify()
