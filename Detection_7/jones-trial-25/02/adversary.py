"""Exact integer checks for the Trial 25 round 2 plat, no dependencies."""

def inv(w):
    return [-i for i in reversed(w)]

def comm(a, b):
    return a + b + inv(a) + inv(b)

a, b = [2, 2], [3, 3, 4, 4]
g = comm(comm(a, inv(b)), comm(comm(b, a), inv(b)))
D, F, E = [1, 2]*3, [2, 3]*3, [2, 4]
B = g + D + inv(g) + F*10
orient = [1, -1, -1, 1, 1, -1]

def braid(w, v, fox=False, keep=()):
    x, wr, sub = list(v), 0, []
    for l in w:
        i = abs(l)-1
        p, q = x[i:i+2]
        wr += (1 if l > 0 else -1)*p*q
        if p in keep and q in keep:
            sub.append((1 if l > 0 else -1)*(1+sum(t in keep for t in x[:i])))
        if fox:
            x[i:i+2] = (2*p-q, p) if l > 0 else (q, 2*q-p)
        else:
            x[i:i+2] = q, p
    return x, wr, sub

assert braid(B, orient)[:2] == (orient, -22)
assert braid(E, orient)[:2] == ([1,-1,-1,1,1,-1], 2)
assert braid(B, range(1,6), keep=(1,2,4))[2] == [1]*2+[2]*20
for i in range(6):
    v = [int(i == j) for j in range(6)]
    assert braid(B*2, v, fox=True)[0] == v
rows = []
for v in [[1,1,0,0,0,0], [0,0,1,1,0,0]]:
    x = braid(B+E, v, fox=True)[0]
    rows.append([x[j]-x[j+1] for j in range(0,6,2)])
print('lengths', len(g), len(B), 'Fox rows', rows)
(r, s, u), (v, w, z) = rows
assert r+s+u == v+w+z == 0 and r*w-s*v == -12927283201

# Evaluate at A=2 on the five noncrossing pairings, scaling each
# crossing by 8. The identity and e_i coefficients are 16,4 (or 4,16).
# A loop contributes -17/4.
T = (1,0,3,2,5,4)
def act(word, state):
    for l in word:
        i, j = abs(l)-1, abs(l)
        c, d = (16,4) if l>0 else (4,16)
        out = {}
        for pi, f in state.items():
            out[pi] = out.get(pi,0)+c*f
            k, h = pi[i], pi[j]
            if k == j:
                out[pi] -= (17*d//4)*f
            else:
                y = list(pi)
                y[i], y[j], y[k], y[h] = j,i,h,k
                q = tuple(y)
                out[q] = out.get(q,0)+d*f
        state = out
    return state

def close(state):
    # Exactly 3, 2 or 1 circles, according to common pairs.
    s = 0
    for pi, f in act(E, state).items():
        common = sum(pi[k]==T[k] for k in (0,2,4))
        s += {3:289, 1:-68, 0:16}[common]*f
    return s

def advance(state):
    return act(B, state)

def diff(a, b, coeff):
    return {k:a.get(k,0)-coeff*b.get(k,0) for k in a.keys() | b.keys()}

# Multiplication by B with scale H relative to the writhe-normalized action.
H = 8**(len(B)-22)
state = {T:1}
delta = diff(advance(state), state, H)
second = advance(delta)
third = advance(second)
p = 2**132 * H**2
k = max(second, key=lambda k:abs(second[k]))
s, rem = divmod(third[k]+p*delta[k], second[k])
assert rem == 0 and not any(diff(diff(third, second, s), delta, -p).values())
assert close(state) == 65536
assert -s*H > 3*H**2 + p
assert close(delta) > 3*H*65536
assert close(second) < -3*H*close(delta)
print('Recurrence and growth verified. Bit lengths of -s, p, H, C(delta), -C(second)')
print([v.bit_length() for v in (-s, p, H, close(delta), -close(second))])
