"""Six-plat certificate for Trial 25, third round. Python 3.8+, no dependencies."""


def inverse(word):
    return [-x for x in reversed(word)]


a, b = [2, 2, 4, 4], [-3, -3]
g = a + b + inverse(a) + inverse(b)
word = g + [1, 2] * 30 + inverse(g) + [2, 4]
directions = [1, -1, -1, 1, 1, -1]
assert len(word) == 86


def cap_differences(t, u, v):
    colors = [u, u, v, v, 0, 0]
    d = directions.copy()
    writhe = 0
    for letter in word:
        i = abs(letter) - 1
        x, y = colors[i:i+2]
        writhe += (1 if letter > 0 else -1) * d[i] * d[i+1]
        if letter > 0:
            colors[i:i+2] = (x + pow(t, d[i], 5)*(y-x)) % 5, x
        else:
            colors[i:i+2] = y, (y + pow(t, -d[i+1], 5)*(x-y)) % 5
        d[i], d[i+1] = d[i+1], d[i]
    assert d == directions and writhe == -18
    return [(colors[j]-colors[j+1]) % 5 for j in (0, 2, 4)]


for t in (1, 2, 3, 4):
    rows = [cap_differences(t, 1, 0), cap_differences(t, 0, 1)]
    print("t =", t, "cap differences", rows)
    m, n = rows
    if t in (2, 3):
        assert m == {2: [1, 3, 3], 3: [4, 1, 3]}[t] and n == [0]*3
    else:
        assert (m[0]*n[1]-m[1]*n[0]) % 5


# Work directly at A = 2. Pairings are encoded by the partner of each site.
top = (1, 0, 3, 2, 5, 4)


def turnback(pairing, i):
    j = i + 1
    k, h = pairing[i], pairing[j]
    if k == j:
        return pairing, 1
    p = list(pairing)
    p[i], p[j], p[k], p[h] = j, i, h, k
    return tuple(p), 0


def jones(p):
    A = 2
    loop = (-A**2 - pow(A, -2, p)) % p
    state = {top: 1}
    for letter in word:
        s = 1 if letter > 0 else -1
        out = {}
        for pairing, f in state.items():
            out[pairing] = (out.get(pairing, 0) + pow(A, s, p)*f) % p
            q, extra = turnback(pairing, abs(letter)-1)
            out[q] = (out.get(q, 0) + pow(A, -s, p)*f*loop**extra) % p
        state = out
    bracket = 0
    for pairing, f in state.items():
        common = sum(pairing[i] == top[i] for i in (0, 2, 4))
        circles = {0: 1, 1: 2, 3: 3}[common]
        bracket += f * loop**(circles-1)
    return (bracket * pow(-A**3, 18, p)) % p


assert jones(19) == 8 and jones(59) == 0
print("Jones at 1/16 modulo 19 and 59", jones(19), jones(59))
