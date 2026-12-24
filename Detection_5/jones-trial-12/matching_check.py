"""Direct checks on small reduced cubes with the two prescribed curls.
No graph at the general sufficient threshold is constructed.
"""
from collections import Counter, defaultdict, deque
from math import log
from pathlib import Path
from runpy import run_path

circles = run_path(str(Path(__file__).with_name('strategy_check.py')))['circles']


def graph(m):
    # Close the 3-braid (sigma1 sigma2)^m. Place both curls on arc 0.
    # Each extra mask records an arc in a curl. The mark is on the second.
    c = 2*m + 2
    l, r = 1 << (6*m), 2 << (6*m)
    cells, rows, levels, q = [], [], [], []
    for s in range(1 << c):
        cs = list(circles(m, s >> 2))
        if s & 1:
            cs.append(l)
        else:
            cs[0] |= l
        if s & 2:
            cs[0] |= r
        else:
            cs.insert(0, r)
        assert cs[0] & r
        cells.append(set(cs))
        rows.append(defaultdict(list))
        for mask in range(1 << (len(cs)-1)):
            # The marked circle carries X. The mask selects circles carrying 1.
            i = s.bit_count()
            j = i + 2*mask.bit_count() - len(cs) + 1
            ones = sum(v for b, v in enumerate(cs[1:]) if mask >> b & 1)
            rows[s][j].append((len(q), ones))
            q.append(j)
            levels.append(i % 2)
    adj = [set() for _ in q]
    for s, cell in enumerate(cells):
        for b in range(c):
            t = s | (1 << b)
            if t == s:
                continue
            assert abs(len(cell)-len(cells[t])) == 1
            fixed = sum(cell & cells[t])
            # On a saddle the compatible homogeneous extensions are precisely
            # those agreeing off the affected circles.
            for j, ls in rows[s].items():
                for x, a in ls:
                    for y, z in rows[t].get(j, ()):
                        if not ((a ^ z) & fixed):
                            adj[x].add(y)
                            adj[y].add(x)
    seen = set()
    rows_seen = set()
    euler = Counter()
    for x, j in enumerate(q):
        assert 1 <= len(adj[x]) <= 2*c
        euler[j] += (-1)**levels[x]
        if x in seen:
            continue
        assert j not in rows_seen
        rows_seen.add(j)
        stack = [x]
        while stack:
            a = stack.pop()
            if a in seen:
                continue
            assert q[a] == j
            seen.add(a)
            stack.extend(adj[a] - seen)
    assert len(seen) == len(q) <= 4**c
    return adj, levels, sum(map(abs, euler.values()))


def unmatched(adj, side):
    # Breadth-first augmenting paths.
    mate = {}
    for root, h in enumerate(side):
        if h or root in mate:
            continue
        parent = {}
        todo = deque([root])
        while todo:
            x = todo.popleft()
            for y in sorted(adj[x]):
                if y in parent:
                    continue
                parent[y] = x
                if y in mate:
                    todo.append(mate[y])
                    continue
                while True:
                    x = parent[y]
                    z = mate.get(x)
                    mate[x], mate[y] = y, x
                    if z is None:
                        break
                    y = z
                todo.clear()
                break
    assert all(mate[y] == x and x in adj[y] for x, y in mate.items())
    return len(adj)-len(mate)


for m, expected in [(1, 1), (2, 3), (4, 3), (5, 3)]:
    adj, side, norm = graph(m)
    assert norm == expected
    delta = unmatched(adj, side)
    assert delta == norm
    print('two curls, m =', m, 'vertices =', len(side), 'J =', norm, 'unmatched =', delta)
    if m == 1:
        n = len(side)
        square = [{i*n+y for y in adj[j]} | {x*n+j for x in adj[i]}
                  for i in range(n) for j in range(n)]
        miss = unmatched(square, [x ^ y for x in side for y in side])
        assert miss == norm**2
        print('Cartesian square, vertices =', n*n, 'unmatched =', miss)

for c in range(2, 1001):
    n = 256*c*c
    assert log(16*c*n*(n+1)) - (n-1)/(8*c) + 5*c*log(2) < 0
print('Endpoint estimates passed for 2 <= c <= 1000.')
