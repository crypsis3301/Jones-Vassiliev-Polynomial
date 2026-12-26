"""Determinant test on adjacent pairs of crossings in closed braids."""


W = [
     4, -3, -4, -3,  4,  2, -3, -2,  4,  3,  3,  4, -3, -4, -3, -3, -4,  2,  2, -3,
    -3, -2, -2,  4,  3, -4, -3, -4, -2,  3,  2,  2,  2,  2,  2, -1, -2, -3, -3, -2,
    -3,  2,  3,  3, -1,  2,  1, -2, -3, -2,  3,  2, -3,  2,  2,  2,  1,  2,  1, -2,
    -1, -3, -2,  3,  4,  3, -4, -4, -3, -4,  3,  4,  4,  3, -4, -3, -4, -3, -4,  3,
     4,  3, -4, -4,  3,  2,  3, -2,  4,  3,  2, -3, -3, -3, -4, -4, -3, -4, -3, -3,
    -4, -4, -4, -3, -3, -4,  3,  4,  3,  3,  4,  4,  3,  3,  4,  3,  4,  3,  4,  3,
    -4,  3,  3,  4, -3, -3,  4,  3,  4, -3, -3,  4,  3,  4, -3, -2, -2, -2,  3,  3,
     3,  2, -1, -2, -1,  2,  2, -1,  2,  1, -2, -1, -2, -2, -1,  2,  2,  2, -1,  2,
     3,  2, -3,  4,  3, -4, -3, -4, -1, -2, -1,  2, -3, -2, -3,  2,  3,  2, -3, -2,
     3,  2,  3,  2,  3,  2, -3, -2, -2, -3,  2, -1,  3,  2, -4, -3,  4,  4,  2,  3,
     2, -3, -2,  4, -3, -4, -4, -3, -4, -4, -3,  4,  3,  3,  4, -2, -3, -1,  2, -3,
    -4, -4,  2,  3, -2, -3, -2, -4,  3,  3,  4, -3, -3, -3, -4,  3,  4,  3, -2, -2,
     3,  4, -3, -4, -1, -2,  1,  2,  1,  1,  2, -1, -2, -4, -3,  4,  3,  4,  2,  1,
    -2, -1,  3,  3,  3,  2, -1, -2, -3,  2,  3, -2, -1, -2,  1,  2, -1, -2,  1,  2,
     1,  1, -3, -3, -3,  4,  3, -4, -3, -4,  2, -3, -2,  3,  2,  3,  3,  2, -3,  2,
    -3, -3,  2,  3,  1,  2,  1, -2, -3,  2,  3, -4, -4, -3, -4,  3,  4,  3,  4,  4,
]
STACK = [1, 2, 1, -2, -1, -2]


def example(n):
    assert n >= 0
    return W[:8] + STACK * n + W[8:]


def inc(r, word):
    """Black regions at odd positions. Returns signed edges and adjacent incidences."""
    positions = [[] for _ in range(r)]
    current = {j: i for i, j in enumerate(range(1, r+1, 2))}
    start = current.copy()
    n = len(current)
    edges = []
    for h, g in enumerate(word):
        i = abs(g)
        assert 1 <= i < r
        sign = 1 if g > 0 else -1
        if i % 2:
            a, b = current[i], n
            n += 1
            current[i] = b
            positions[i-1].append((h, 1, -1))
            positions[i].append((h, 1, -1))
        else:
            a, b = current[i-1], current[i+1]
            sign = -sign
            positions[i-1].append((h, 1, 1))
            positions[i].append((h, -1, -1))
        edges.append((a, b, sign))
    glue = {current[j]: start[j] for j in start}
    for i, (a, b, sign) in enumerate(edges):
        edges[i] = glue.get(a, a), glue.get(b, b), sign
    pairs = []
    for col in positions:
        for (i, _, u), (j, v, _) in zip(col, col[1:] + col[:1]):
            assert edges[i][u < 0] == edges[j][v < 0]
            pairs.append((i, j, u*v))
    return edges, pairs


def inverse(edges, p=1000000007):
    vertices = list({x for a,b,s in edges for x in (a,b)})
    n = len(vertices) - 1
    active = {i:k for k, i in enumerate(vertices)}
    m = [[0] * (2*n) for i in range(n)]
    for i in range(n):
        m[i][n+i] = 1
    for a,b,s in edges:
        a,b = active[a], active[b]
        if a<n:
            m[a][a] += s
        if b<n:
            m[b][b] += s
        if a<n and b<n:
            m[a][b] -= s
            m[b][a] -= s
    det = 1
    for i in range(n):
        k = next(j for j in range(i,n) if m[j][i] % p)
        if i != k:
            m[k],m[i] = m[i],m[k]
            det = -det
        det = (det*m[i][i]) % p
        a = pow(m[i][i], -1, p)
        m[i] = [x*a%p for x in m[i]]
        for j in range(n):
            if j != i and m[j][i]:
                a = m[j][i]
                m[j] = [(x-a*y)%p for x,y in zip(m[j],m[i])]
    assert det in (1,p-1)
    G = [row[n:]+[0] for row in m] + [[0]*(n+1)]
    ends = [(active[a],active[b]) for a,b,s in edges]
    def entry(i,j):
        a,b = ends[i]
        c,d = ends[j]
        return (G[a][c]+G[b][d]-G[a][d]-G[b][c]+p//2)%p-p//2
    return entry


def windows(r,word,p=1000000007,entry=None):
    edges,pairs = inc(r,word)
    if entry is None:
        entry = inverse(edges,p)
    diag = [entry(i,i) for i in range(len(edges))]
    for i,(x,y,s) in enumerate(edges):
        a = diag[i]
        yield (i,), [a, 1-s*a]
    for i,j,uv in pairs:
        if i == j:
            continue
        a,b,c = diag[i],uv*entry(i,j),diag[j]
        s,t = edges[i][2],edges[j][2]
        d = a*c-b*b
        u,v,w = 1-s*a-t*c+s*t*d, a-t*d,c-s*d
        mid = [v,w,v+w-2*b]
        values = [u,d] + mid + [x+k*y for x in (u,d) for y in mid for k in (-1,1)]
        yield (i,j), values


def score(r,word):
    return [(idx,min(abs(x) for x in values)) for idx,values in windows(r,word)
            if any(abs(x) == 1 for x in values)]


def inv(word):
    return [-x for x in reversed(word)]


def reverse_sweep(word):
    w = word[:]
    k = 0
    while k+1 < len(w):
        x, y = w[k:k+2]
        if x < 0 < y:
            if x == -y:
                w[k:k+2] = []
            elif abs(x+y) == 1:
                w[k:k+2] = [y, -x, -y, x]
            else:
                w[k:k+2] = [y, x]
            k = max(0, k-1)
        else:
            k += 1
    return w


def runs(word):
    counts = []
    for j in (1, 2, 3):
        seq = [abs(x) for x in word if abs(x) in (j,j+1)]
        counts.append(sum(a != b for a,b in zip(seq,seq[1:]+seq[:1])))
    return counts


def certificate():
    assert len(W) == 320 and all(1 <= abs(x) <= 4 for x in W)
    assert min(runs(W)) >= 4
    q = [-3]*4 + [-1]*4
    g = inv(q) + W + q + [-4,-3,-2,-1]
    h = reverse_sweep(g)
    assert len(h) == 96
    assert not reverse_sweep([-x for x in h])
    print("word lengths", len(g), len(h), 0, "column transitions", runs(W))
    for n in (0,1,2):
        w = example(n)
        counts = [0,0]
        for idx, vals in windows(5,w):
            assert len(vals) == {1:2,2:17}[len(idx)]
            assert all(x%1000000007 not in (1,1000000006) for x in vals)
            counts[len(idx)-1] += 1
        assert counts == [len(w), 2*len(w)]
        print("copies", n, "crossings and arcs", counts, "tests", 36*len(w))


if __name__ == "__main__":
    certificate()
