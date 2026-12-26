"""Connected component inside a ball at a primitive cube root of unity."""

from collections import deque

BOUND = 500
ZERO = (0, 0)
ONE = (1, 0)


def plus(x, y):
    return x[0] + y[0], x[1] + y[1]


def minus(x, y):
    return x[0] - y[0], x[1] - y[1]


def norm(x):
    a, b = x
    return a*a - a*b + b*b


def forward(x):
    # Multiply by -t, where t^2+t+1 = 0.
    return x[1], x[1]-x[0]


def backward(x):
    # Multiply by -1/t.
    return x[0]-x[1], x[0]


def canonical(x):
    # F is always a unit. Multiply by its conjugate, then sort both blocks.
    # Here 1+t = -1/t.
    a, b = plus(plus(x[0], x[1]), backward(plus(plus(x[2], x[3]), x[4])))
    assert norm((a, b)) == 1
    y = [(c*(a-b) + d*b, d*a - c*b) for c, d in x]
    return tuple(sorted(y[:2]) + sorted(y[2:]))


def neighbors(x):
    total = plus(plus(x[2], x[3]), x[4])
    for b in (0, 1):
        for i in (2, 3, 4):
            rest = minus(total, x[i])
            y = list(x)
            y[b] = forward(plus(x[b], rest))
            y[i] = minus(forward(x[i]), x[1-b])
            yield y
            y = list(x)
            y[b] = minus(backward(x[b]), rest)
            y[i] = backward(plus(x[i], x[1-b]))
            yield y


def component():
    start = canonical([ZERO, ONE, ZERO, ZERO, ZERO])
    goal = canonical([ZERO, (-1, 0), ZERO, (3, 0), (-2, 0)])
    seen = {start}
    queue = deque([start])
    while queue:
        x = queue.popleft()
        for y in neighbors(x):
            if sum(map(norm, y)) > BOUND:
                continue
            z = canonical(y)
            if z not in seen:
                seen.add(z)
                queue.append(z)
    assert goal not in seen
    print(f"Height at most {BOUND}, {len(seen)} classes, reduced target absent")


if __name__ == "__main__":
    component()
