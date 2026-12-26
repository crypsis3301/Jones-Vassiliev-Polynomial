"""Find a large alternating action certificate in a finite permutation action."""
from math import isqrt
from .compatibility import (cycles, component, three_cycle, rotation_orbit,
                            initial, words, comm)


def primes_for_bound(n):
    """Two primes beating half the degree leave two letters for parity."""
    def prime(k):
        return all(k % j for j in range(2, isqrt(k)+1))
    top = []
    for k in range(n-2, max(2, n//2), -1):
        if prime(k):
            top.append(k)
            if len(top) == 2:
                break
    return top


def probe(gen, trigger, attempts=1024, seed=501):
    """Sufficient test for Alt and invisibility to small linear tests.

    trigger is the induced permutation of a proposed normal generator.
    Search is reproducible. Exhausting its budget is inconclusive.
    """
    n = len(gen[0])
    ident = list(range(n))
    if n < 5 or any(sorted(f) != ident for f in [*gen, trigger]):
        raise ValueError("Expected permutations of a common set of size >=5")
    if list(trigger) == ident:
        return {"status": "trigger fixes all labels"}
    if any((n-len(cycles(f))) % 2 for f in gen):
        return {"status": "outside even-generator criterion"}
    # A fixed generator of candidate words makes replay independent of
    # library-specific random-generator choices.
    letters = list(range(-len(gen), 0)) + list(range(1, len(gen)+1))
    for j in range(attempts):
        word = []
        for _ in range(3+j//16):
            seed = (1664525*seed + 1013904223) % 2**32
            word.append(letters[(seed*len(letters))//2**32])
        hit = three_cycle(gen, word)
        if not hit:
            continue
        exponent, support, lengths = hit
        if component(gen, support) != n:
            continue
        primes = primes_for_bound(n)
        return {"status": "alternating", "degree": n, "attempts": j+1,
                "word": word, "power": exponent, "support": support,
                "cycle_lengths": lengths, "primes": primes,
                "matrix_bound": primes[1]-2 if len(primes)==2 else None}
    return {"status": "no certificate within budget", "attempts": attempts}


def discover():
    from .compatibility import word_action
    gen, _, _ = rotation_orbit(initial())
    d = comm(*words())
    return probe(gen, word_action(gen, d))
