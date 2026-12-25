"""Exact arithmetic in Z[t]/Phi_20, by reduction and integer elimination."""
from itertools import permutations

R = (1,-6,17,-29,25,17,-99,186,-219,156,-14,-137,225,-223,159,-84,32,-8,1)

def reduce20(poly):
    # t^20=1 and t^8=t^6-t^4+t^2-1
    a = [0]*20
    for k,v in poly.items():
        a[k%20] += v
    for i in range(19,7,-1):
        for j,sign in [(2,1),(4,-1),(6,1),(8,-1)]:
            a[i-j] += sign*a[i]
    return tuple(a[:8])

def norm(v):
    cols = [reduce20({k+j:a for k,a in enumerate(v)}) for j in range(8)]
    det = 0
    for p in permutations(range(8)):
        term = 1
        for j,i in enumerate(p):
            term *= cols[j][i]*(-1)**sum(t>i for t in p[:j])
        det += term
    return det

def evaluation(j):
    f = {0:1}
    for i,a in enumerate(R):
        for k,sign in [(-7-30*j,1),(-7,-1)]:
            f[i+k] = f.get(i+k,0) + sign*a
    return reduce20(f)

if __name__ == '__main__':
    a, b = evaluation(1), evaluation(2)
    assert b == (1,0,0,0,0,0,0,0)
    assert evaluation(3)==a and evaluation(4)==b
    print("Odd j",a, "norm", norm(a))
    print("Even j",b, "norm", norm(b))
