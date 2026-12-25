"""Replay the signed three-braid word from adversary.md with exact arithmetic."""

def inverse(word):
    return [-letter for letter in reversed(word)]


def comm(x, y):
    return x + y + inverse(x) + inverse(y)


a, b = [1, 1], [2, 2]
word = [1, 2] + comm(comm(a, inverse(b)), comm(comm(b, a), inverse(b)))
assert sum(1 if j > 0 else -1 for j in word) == 2


def evaluate(t, modulus=None):
    q = -1 if t == -1 else pow(t, -1, modulus)
    generators = {1: (-t, 1, 0, 1), -1: (-q, q, 0, 1),
                  2: (1, 0, t, -t), -2: (1, 0, 1, -q)}
    a, b, c, d = 1, 0, 0, 1
    for letter in reversed(word):
        x, y, z, w = generators[letter]
        a, b, c, d = x*a+y*c, x*b+y*d, z*a+w*c, z*b+w*d
    row = (a, b, c, d, t*(t+q+a+d))
    return row if modulus is None else tuple(x % modulus for x in row)


for t, expected in [(-1, (-4992, -3199, 8191, 5249, -255)),
                    (2, (1, 4, 10, 21, 3)), (12, (11, 21, 16, 6, 4))]:
    row = evaluate(t, None if t == -1 else 23)
    print(t, row)
    assert row == expected
assert pow(2, 11, 23) == 1 and 2*12 % 23 == 1
assert evaluate(2, 23)[4] * evaluate(12, 23)[4] % 23 == 12
