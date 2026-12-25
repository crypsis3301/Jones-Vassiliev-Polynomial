"""Independent exact Jones and mod-five cover checks for the round 3 plat."""
from collections import defaultdict
from itertools import product


def inv(w):
    return tuple(-i for i in w[::-1])


g = (2, 2, 4, 4, -3, -3, -4, -4, -2, -2, 3, 3)
word = g + (1, 2, 1, 1, 2, 1)*10 + inv(g) + (4, 2)
orient = (1, -1, -1, 1, 1, -1)
sites = list(range(6))
writhe = 0
for letter in word:
    i = abs(letter)-1
    x, y = sites[i:i+2]
    writhe += (1 if letter > 0 else -1)*orient[x]*orient[y]
    sites[i:i+2] = y, x
assert sites == [0, 2, 1, 4, 3, 5] and writhe == -18


def solutions(r):
    """Use disk-oriented meridians (a,x) acting as z -> az+x."""
    count = 0
    for colors in product(range(5), repeat=3):
        z = []
        for c, sign in zip(colors, orient[::2]):
            a = pow(r, sign, 5)
            z.extend(((a, c), (pow(a, -1, 5), -c*pow(a, -1, 5) % 5)))
        for letter in word:
            i = abs(letter)-1
            (a, x), (b, y) = z[i:i+2]
            if letter > 0:
                z[i:i+2] = (b, ((1-b)*x+a*y) % 5), (a, x)
            else:
                z[i:i+2] = (b, y), (a, (x+(a-1)*y)*pow(b, -1, 5) % 5)
        if all(a*b % 5 == 1 and (x+a*y) % 5 == 0
               for (a, x), (b, y) in zip(z[::2], z[1::2])):
            count += 1
    return count


counts = [solutions(r) for r in range(1, 5)]
print("Unbased color counts", counts)
assert counts == [5, 25, 25, 5]

# Spin representation. Work on six-bit strings and accumulate Laurent terms.
cup = {"01": (1, 0), "10": (-1, 2)}
cap = {"01": (-1, -2), "10": (1, 0)}
state = {}
for pairs in product(cup, repeat=3):
    n = pairs.count("10")
    state["".join(pairs), 2*n] = (-1)**n
for letter in word:
    i = abs(letter)-1
    sign = 1 if letter > 0 else -1
    out = defaultdict(int)
    for (bits, power), coeff in state.items():
        out[bits, power+sign] += coeff
        pair = bits[i:i+2]
        if pair in cap:
            c, s = cap[pair]
            for new, (d, t) in cup.items():
                out[bits[:i]+new+bits[i+2:], power+s+t-sign] += coeff*c*d
    state = {k: v for k, v in out.items() if v}
closed = defaultdict(int)
for (bits, power), coeff in state.items():
    for j in (0, 2, 4):
        c, s = cap.get(bits[j:j+2], (0, 0))
        power += s
        coeff *= c
    closed[power-3*writhe] += coeff*(-1)**abs(writhe)

# Divide by the circle value -A^2 - A^-2 from the top degree down.
jones = {}
lower = min(k for k in closed if closed[k])
while any(closed.values()):
    k = max(k for k in closed if closed[k])
    assert k >= lower+4 and (k-2) % 4 == 0
    jones[(2-k)//4] = -closed[k]
    closed[k-4] -= closed[k]
    closed[k] = 0
print("Jones in ascending degree from", min(jones), "to", max(jones))
print([jones.get(i, 0) for i in range(min(jones), max(jones)+1)])
assert len(jones) > 1
R = [1, -6, 17, -29, 25, 17, -99, 186, -219, 156, -14, -137, 225,
     -223, 159, -84, 32, -8, 1]
formula = defaultdict(int, {0: 1})
for i, v in enumerate(R):
    formula[i-37] += v
    formula[i-7] -= v
assert formula == jones
assert [sum(c*i**j for i, c in enumerate(R)) for j in range(6)] == [0]*5+[480]
assert [sum(v for k, v in jones.items() if k % 10 == i)
        for i in range(10)] == [1]+[0]*9
assert [sum(v*k**i for k, v in jones.items()) for i in range(5)] == [1]+[0]*4
assert [sum(v*pow(16, -k, p) for k, v in jones.items()) % p
        for p in (19, 59)] == [8, 0]
