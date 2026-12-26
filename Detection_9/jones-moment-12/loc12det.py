"""Four-strand bracket at A^(-2)=-i, so each scaled turnback is -i e_j."""
identity = tuple(range(4, 8)) + tuple(range(4))


def append(data, index, value, keep=True):
    result = {}
    def add(key, re, im):
        u, v = result.get(key, (0, 0))
        result[key] = (u + re, v + im)
    a = 3 + index
    b = a + 1
    for p, (re, im) in data.items():
        if keep:
            add(p, re, im)
        x, y = p[a], p[b]
        if x == b:
            continue  # closed loop, delta=0
        q = list(p)
        q[x], q[y] = y, x
        q[a], q[b] = b, a
        add(tuple(q), im * value, -re * value)
    return result


def one_circle(p):
    x = 0
    for j in range(1, 5):
        x = identity[p[x]]
        if x == 0:
            return j == 4
    return False


def close(data):
    terms = [(re, im) for p, (re, im) in data.items() if one_circle(p)]
    return sum(re for re, _ in terms), sum(im for _, im in terms)


def exterior(b, start):
    data = {identity: (1, 0)}
    for j in reversed(range(start + 2)):
        data = append(data, 1 + j % 2, -1)
    for i, exponent in [(3,2*b), (2,6*b), (1,1), (2,1), (3,1), (2,-6*b), (3,-2*b)]:
        data = append(data, i, exponent)
    for j in range(start):
        data = append(data, 1 + j % 2, 1)
    return data


def measurements(b, start):
    data = exterior(b, start)
    assert sum(x*x for x in close(
        append(append(data, 1 + start % 2, 1), 2 - start % 2, 1))) == 1
    output = [close(data)]
    for i in (1, 2):
        j = 3 - i
        e = append(data, i, 1, False)
        output.extend([close(e), close(append(e, j, 1, False))])
        for sign in (1, -1):
            braid = append(data, i, sign)
            output.extend([close(braid), close(append(braid, j, 1, False)),
                           close(append(e, j, sign))])
    return output


if __name__ == '__main__':
    for start in range(3):
        values = [measurements(b, start) for b in range(2, 7)]
        assert len(values[0]) == 17
        vectors = []
        for col in zip(*values):
            assert all(re == 0 for re, im in col) or all(im == 0 for re, im in col)
            col = [re + im for re, im in col]
            sign = 1 if col[0] > 0 else -1
            delta = [sign*x for x in col]
            coeff = []
            while delta:
                coeff.append(delta[0])
                delta = [y-x for x, y in zip(delta, delta[1:])]
            vectors.append(coeff)
            assert min(coeff) >= 0 and coeff[0] > 1, coeff
        print(start, 'minimum Newton coefficients', [min(row) for row in zip(*vectors)])
