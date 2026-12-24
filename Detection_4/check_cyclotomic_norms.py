"""Trefoil cyclotomic absolute norms by exact integer arithmetic."""
A = [3, 1, 1]  # roots of x^3 - x^2 - 1
B = [3, 0, -2]  # inverse roots
N = [0]
for m in range(1, 2049):
    if m >= 3:
        A.append(A[-1]+A[-3])
        B.append(B[-3]-B[-2])
    x = A[m]-B[m]
    assert x > 0
    for d in range(1,m):
        if m % d == 0:
            x,r = divmod(x,N[d])
            assert r == 0
    N.append(x)
exceptions = [m for m in range(1,len(N)) if N[m]==1]
assert exceptions == [1, 3, 4, 10]
print(exceptions)
