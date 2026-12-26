"""Check the universal local move in the full four-strand diagram algebra.

Each coefficient is a pair (a,b) for a+b*x, x^2=t. Specializations 2,6
are over F_11. The test at -1 is over the Gaussian integers.
"""
from collections import defaultdict
from itertools import product

ONE = {tuple(range(4, 8)) + tuple(range(4)): (1, 0)}
CERTIFICATE = "DDeeedEDDEdEdeDED"


def inverse(word):
    return word.swapcase()[::-1]


def reconnect(m, i):
    """Append a turnback on bottom slots i and i+1."""
    j = i + 1
    if m[i] == j:
        return m
    n = list(m)
    n[i], n[j] = j, i
    n[m[i]], n[m[j]] = m[j], m[i]
    return tuple(n)


def step(A, letter, t):
    i = 4 + 'abc'.index(letter.lower())
    # x^(-1)=x/t. An upper-case letter denotes the inverse.
    f = (1 if letter.islower() else
         (-1 if t == -1 else pow(t, -1, 11)))
    C = defaultdict(lambda: [0, 0])
    for m, (a, b) in A.items():
        n = reconnect(m, i)
        if n == m:
            # 1 - x^(+/-1)d = -t^(+/-1).
            C[m][0] -= t*f*f*a
            C[m][1] -= t*f*f*b
        else:
            C[m][0] += a
            C[m][1] += b
            C[n][0] -= t*f*b
            C[n][1] -= f*a
    if t != -1:
        C = {m: [a % 11, b % 11] for m, (a, b) in C.items()}
    return {m: tuple(c) for m, c in C.items() if any(c)}


def diagram(word, t):
    A = ONE
    for c in word:
        A = step(A, c, t)
    return A


def verify():
    A, B = 'ab'*6, 'bc'*6
    D = A+B+inverse(A)+inverse(B)
    E = 'a'+D+'A'
    alphabet = {'D': D, 'E': E, 'd': inverse(D), 'e': inverse(E)}
    word = ''.join(alphabet[c] for c in CERTIFICATE)
    for t in (-1, 2, 6):
        for c in 'abc':
            assert diagram(c*5 if t != -1 else c+c.upper(), t) == ONE
        if t == -1:
            assert diagram(A, t) == diagram(B, t) == diagram(word, t) == ONE
            print('t = -1 over Z[i]. Both triple twists squared are the identity.')
        else:
            assert diagram(word, t) == diagram("aC", t) != ONE
            print("t =", t, "over F_11. Verified", len(word), "letters = aC:",
                  diagram(word, t))
    for r, e, phase in product(range(10), repeat=3):
        # W = a^(2k) (baab)^j (a...); target scalar (-1)^r.
        choices = [(k, j) for k, j in product(range(5), range(10))
                   if (2*k+4*j+4*r+1-e) % 5 == 0
                   and (phase+2*k+j+r+6-5*r) % 10 == 0]
        assert len(choices) == 1
    print("All exponent and phase adjustments verified.")


if __name__ == '__main__':
    verify()
