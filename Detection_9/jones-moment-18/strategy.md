# A prime knot surviving the frozen comparison

**Candidate strict exclusion, for review.** I started from Jones-Vassiliev-Polynomial `9886e08473f894aaa4a4941c458e15037a510631` plus Notes 08–17 and the four Note 18 drafts listed below. Both [global questions](target.md) remain open. The result here is an actual knot excluded by the rational-filling norm condition of [Note 17, Proposition 9](../jones-moment-17/curvature17.tex#L991) despite passing the entire frozen comparison. The obstruction occurs on a cut of the diagram with no preparatory twist boxes. Its determinant curvature also vanishes.

The comparison is exactly the one specified in [Note 14](../jones-moment-14/target.md), retained in [Note 16](../jones-moment-16/target.md) and [Note 17](../jones-moment-17/target.md). In particular its mixed-disk test is the geometric condition with the hypothesis that some twist has determinant greater than one. The stronger disjunction involving equality of whole polynomials in [Note 13, Theorem 12](../jones-moment-13/levels.tex#L925) would itself exclude this example. We distinguish these statements below.

## The example

Use six-plats with adjacent caps, read from top to bottom. Set
\[
 D=(\sigma_1\sigma_2)^3,\quad
 g=[[\sigma_2^2,\sigma_3^2],\sigma_4^2],\quad
 W=[D^{10},gD^{10}g^{-1}]\sigma_2\sigma_4,\qquad
 [a,b]=aba^{-1}b^{-1}.
\]
Let \(K=\operatorname{plat}_6(W)\) and \(f=V_K\). As in the [six-plats of Note 13](../jones-moment-13/levels.tex#L1009), the ending permutation gives a single component and the initial directions are \(+--++-\), with \(+\) downward. All blocks before the last two letters are pure and the commutator contributes zero writhe. The diagram has 322 crossings and writhe two. The exact checks below give
\[
 \min\deg f=-49,\quad\max\deg f=79,\quad\|f\|_1=2419941287,\quad
 f\equiv1\bmod(t^{10}-1).
\]
The logarithmic derivatives \((t\partial_t)^j f\) vanish at \(1\) for \(1\le j\le4\) and at \(-1\) for \(1\le j\le2\). In particular \(K\) has determinant one, \(a_2=0\) and zero curvature. This gives C0. The reduced mod-two Khovanov rank is at least \(2419941287\) by graded Euler characteristic, with occupied half-quantum span at least 128. Thus it passes the rank and span tests as specified in [Note 13](../jones-moment-13/levels.tex#L1069). We have \(128\le c(K)\le322\).

Deleting the central \(D^{-10}\) leaves \(D^{10}\sigma_2\sigma_4\) after cancellation. The initial full twists disappear against the top cap on strands 1 and 2. The resulting two-crossing knot is the unknot. An oriented saddle on those two oppositely directed strands immediately above the central block makes its exponent irrelevant by sliding the new cap through the full twists. More explicitly, rotate a short cap arc with the three punctures at each height of a twist. The arc returns to its original position and only one strand remains, a one-strand braid. Following this saddle by the reverse saddle for the deleted diagram gives a genus-one cobordism to the unknot, as in [Note 13](../jones-moment-13/levels.tex#L1085). Hence \(|\sigma|\le2\). Determinant one forces \(4\mid\sigma\) by the parity of the negative index of a symmetrized Seifert matrix, giving signature zero.

Bridge number at most three gives F1 on every satellite presentation by [Note 13's argument](../jones-moment-13/levels.tex#L1101). A nontrivial companion of absolute winding at least two would demand at least four bridges, and a trivial companion has the required trivial homology quotient. The same bridge bound gives primality, since a composite would have two two-bridge factors, each of determinant one and hence unknotted.

For F2 on **every** pure braid power presentation use [Note 13's propagation proof](../jones-moment-13/levels.tex#L1117) with \(A\)-radius \(316\) in place of \(268\). Here are the checks on its constants. Width one is trivial. At width two the coefficient radii in its three-term identity are at most \(6h_0+6\ell+316\). For nontrivial powers \(\ell\ge2\), so beyond \(B_0=240h_0+864\ell+4\) the center spacing at least \(4|s|\) exceeds twice this radius. At width at least three, with \(d,q,p,C\) of that proof one has \(d\ge6,\ qp\ge180,\ C=6h_0+qp\), so
\[
 C'=\max(6h_0,316)+qp\le5C\le(d-1)C.
\]
Thus the same splitting-degree bound \((d-2)!\) absorbs the enlargement in its Wronskian estimate. Replacements all give \(f\) beyond \(B_0\), which implies determinant one as required.

## A uniform test on all mixed disks

For any mixed disk, write \(f_j\) for the polynomial after \(j\) twists. The two eigenvalues in [Note 13](../jones-moment-13/levels.tex#L925) give
\[
 f_j=f+(t^{-3j}-1)b
\]
with \(b\in\mathbb Z[t^{\pm1}]\) independent of \(j\). Integrality follows by monic division since \(f_1-f\) vanishes at every cube root of one. All knot values at \(i\) are real by the evaluation cited in [Note 16](../jones-moment-16/three-strands.md). First \(j=2\) makes \(b(i)\) real, then \(j=1\) gives \(b(i)=0\).

Suppose \(N=3|j|>0\) and the span of \(f_j\) is less than \(N\). Then \(f_j\equiv f\bmod(t^N-1)\), with at most one term over each residue. Let \(q\) be the folded polynomial in degrees \(0,\ldots,N-1\). For each possible residue \(u\) of the smallest exponent, lift \(q\) to \(a\) with degrees in \([u,u+N-1]\). Then
\[
 f_j=t^{-a'(1)}a.
\]
Indeed the only freedom is an overall shift by a multiple of \(N\), fixed by \(a(1)=1,\ f_j'(1)=0\). This lists all possibilities using \(u\) in the support of \(q\). Require \(f_j(i)=f(i)=1\) and, when \(4\mid N\), also \(f_j'(i)=f'(i)\) by the extra zero of \(b\).

For \(3\le N\le128\) divisible by three, the exact check below leaves just \(N=3,6,15,30\), each with \(f_j=1\). Thus \(b(-1)=0\) by evaluation for odd \(N\) and differentiation for even \(N\), using \(f'(-1)=0\).

For \(N>128\), the support of \(f\) itself fits in an interval of length \(N\). Besides \(f\) itself, all possible lifts have the form
\[
      t^{-mN}\big(f+(t^N-1)P\big),\qquad m=P(1),
\]
where \(P\) is a nonempty proper prefix of \(f\) in increasing degree order. The cut moves exactly this prefix one period to the right, then the derivative fixes the shift. Put \(z=i^N\). Equality at \(i\), or derivative equality there when \(z=1\), implies
\[
 P(i)=[m]_z,\qquad [m]_z=(z^m-1)/(z-1),\quad [m]_1=m .
\]
For \(z=1\) the right hand side is real. For \(z\in\{-1,i,-i\}\) both coordinates have absolute value at most one, including for negative \(m\), by periodicity. All proper nonempty prefixes have nonzero imaginary part at \(i\) and exceed this coordinate bound except the first, with \(P(i)=-i,\ m=1\), also impossible. Thus \(f_j=f\), forcing \(b=0\).

This proves on **each** mixed disk that if any nonzero twist gives span less than \(3|j|\), all twists have determinant one. Span bounds crossing from below. Primality handles the nontrivial summand, and the unknot already satisfies the condition. This is precisely the frozen geometric test. On the displayed central disk \(j=10\) yields the unknot while \(f\ne1\), so the all-polynomials disjunction fails there.

## An explicit rational-filling obstruction

Cut out two parallel arcs on strands 4 and 5 just below the final crossing. Mark the exterior tangle \(T\) so the old closure is \(E\) and the alternate planar reconnection \(I\) inserts the turnback \(e_4\). Multiply both reduced brackets by \((-A^3)^{-2}\), a common unit of norm one. The two outputs are \(f\) and \(Y\). Put \(t=A^{-4}\), \(d=-A^2-A^{-2}\), \(v=1-d^2=-(1+t+t^{-1})\), with the bar inverting the variable. Let \(h\) be the bracket of the six-plat \(W\sigma_4\) multiplied by \((-A^3)^{-1}\), using that exponent purely for phase. Then
\[
 (-A^3)^{-1} h=A f+A^{-1}Y,\qquad
 f-dY=-t^{-1} f-(1+t)h .
\]
The first equation expands the additional crossing. The marking gives \(f=a+db,\ Y=da+b\), so \(v a=f-dY\). By the [norm formula](sparse.md), a rational unit filling would require the following to be a Laurent norm, since \(v^2=v\bar v\).
\[
 P=v^2 Q_{T,E}=v(1-f\bar f)+G\bar G,\qquad G=t^{-1}f+(1+t)h.
\]
The calculation gives degrees \([-130,130]\). Modulo \(13\) and \(t^2-7t+1\),
\[
 t^{130}P=0,\qquad t^{130}(t\partial_t P)=3+10t .
\]
The quadratic is reciprocal and irreducible, since its discriminant is \(6\bmod13\), a nonsquare. It therefore has multiplicity one, impossible in a norm. No rational filling of this cut gives a Jones unit, in any marking.

## Reproduction

Run the following Python from this directory with assertions enabled. It uses only the integer plat smoothing, orientation check and inverse-word routines in [redcheck.py](../jones-moment-13/redcheck.py). Its second argument to `jones` supplies the exponent for writhe correction, including the formal choice for \(h\). The remainder loop implements \(t^2=7t-1\).

```python
from collections import defaultdict
from runpy import run_path

r = run_path('../jones-moment-13/redcheck.py')
inv, jones = r['inverse'], r['jones']

def comm(a, b):
    return a + b + inv(a) + inv(b)

g = comm(comm([2]*2, [3]*2), [4]*2)
D = [1, 2]*30
w = comm(D, g + D + inv(g)) + [2, 4]
assert len(w) == 322 and r['topology'](w) == 2
f = jones(w, 2)
assert (min(f), max(f), sum(map(abs, f.values()))) == (-49, 79, 2419941287)

def collect(pairs):
    a = defaultdict(int)
    for k, b in pairs:
        a[k] += b
    return {k: b for k, b in a.items() if b}

def fold(p, N):
    return collect((k % N, b) for k, b in p.items())

def moments(z, n):
    return [sum(b*k**j*(z if k % 2 else 1) for k, b in f.items())
            for j in range(n+1)]

assert fold(f, 10) == {0: 1}
assert moments(1, 4) == [1, 0, 0, 0, 0]
assert moments(-1, 2) == [1, 0, 0]

def at_i(p, deriv=False):
    x = defaultdict(int)
    for k, b in p.items():
        x[k % 4] += b * (k if deriv else 1)
    return (x[0]-x[2], x[1]-x[3])

assert at_i(f) == (1, 0)
out = []
for N in range(3, 129, 3):
    q = fold(f, N)
    for u in q:
        a = {k if k >= u else k+N: b for k, b in q.items()}
        m = sum(k*b for k, b in a.items())
        assert m % N == 0
        y = {k-m: b for k, b in a.items()}
        if at_i(y) != (1, 0):
            continue
        if N % 4 == 0 and at_i(y, True) != at_i(f, True):
            continue
        out.append((N, y))
assert out == [(N, {0: 1}) for N in (3, 6, 15, 30)]
for u in sorted(f)[1:]:
    a = {k: b for k, b in f.items() if k < u}
    x, y = at_i(a)
    assert y != 0 and (abs(x) > 1 or abs(y) > 1 or
                       (x, y, sum(a.values())) == (0, -1, 1))

h = jones(w + [4], 1)
g0 = collect([(k-1, b) for k, b in f.items()] +
             [(k+j, b) for k, b in h.items() for j in (0, 1)])

def norm(p):
    return collect((j-k, b*c) for j, b in p.items() for k, c in p.items())

P = collect(list(norm(g0).items()) +
            [(k+j, b) for k, b in norm(f).items() for j in (-1, 0, 1)] +
            [(-1, -1), (0, -1), (1, -1)])
assert (min(P), max(P)) == (-130, 130)

def rem(deriv):
    a = b = 0
    for k in range(130, -131, -1):
        c = P.get(k, 0) * (k if deriv else 1)
        a, b = (c-b) % 13, (a+7*b) % 13
    return a, b

assert (rem(False), rem(True)) == ((0, 0), (3, 10))
print('All checks passed.')
```

## Strategic assessment

The [two-variable theorem](sparse.md) and [linear-cost theorem](linear.md) already predict failing cuts on nonunits. The crucial direction for this comparison was to certify a nonunit surviving **all** disk tests of the specified geometric form, then find a small cut obstruction. The first step used the additional zero at \(i\) from Note 16 together with the derivative of a lifted polynomial. It bypasses a search over embeddings of disks. A useful further test is whether a whole family of commutator plats admits a uniform prefix and fold argument. Simply enlarging \(10\) to \(20\) fails the same certificate, with a short candidate lift at \(N=57\).

This exclusion does not eliminate a crossing value or rank value across all possible knots or improve the upper count of true prime units. In particular it says nothing about whether \(0<q<\infty\) can occur. The [single-vertex analysis](hyper.md) leaves closed hyperbolic covers, and [higher-width growth](explore.md) requires control of both halves, which a bridge presentation does not supply. In a bridge cut both halves are trivial tangles up to boundary maps, so both reflected doubles have bracket \(d^{n-1}>0\) at the angles of that proposal. A global use of either norm result still needs a topologically forced failing cut on arbitrary nontrivial knots, or a different means of changing the prime support of a given unit. No such step follows from the example.

## Second example with twentieth-root agreement

In the same construction put \(g=[[\sigma_2^2,\sigma_3^{-4}],\sigma_4^4]\) and replace both exponents \(10\) by \(20\). This also passes the entire comparison, with \(f=1\) at all twentieth roots and Taylor agreement through degree eight at one. The argument for signature, primality and F1 is unchanged. The \(A\)-radius for F2 is \(652\), still giving \(C'\le5C\) since \(652<4\cdot180\). In width two the same spacing check with \(652\) holds since \(\ell\ge2\). Its Jones span gives \(262\le c(K)\le610\) and the coefficient mass gives reduced rank at least \(1482595470802655\). The different spans show the two primes are distinct.

For \(N\le262\) the only surviving lifts are \(1\) at \(N=3,6,12,15,30,60\). For larger \(N\) every proper nonempty prefix has nonzero imaginary part at \(i\), and some coordinate exceeds one in absolute value except at \((P(i),m)=(i,1),(1+i,0)\), neither possible. On the same cut the norm obstruction uses \(t^2-31t+1\) modulo \(41\), irreducible since \(14\) is a nonsquare modulo \(41\). With \(P\) now the norm-test polynomial, \(t^{263}(P,t\partial_tP)\) reduces to \((0,32+9t)\).

For exact reproduction in the preceding code replace the two braid lines by

```python
g = comm(comm([2]*2, [-3]*4), [4]*4)
D = [1, 2]*60
```

Use the following corresponding changes, which I tested from this directory.

* Assert \(610\) letters, writhe two, extrema \((-99,163)\) and mass \(1482595470802655\). Test fold modulo \(20\) and moments at \(1\) through order eight. Keep the tests at \(-1\).
* Use the loop `range(3, 263, 3)` and the six successful \(N\) above. In the prefix assertion replace `== (0, -1, 1)` by `in ((0, 1, 1), (1, 1, 0))`.
* Assert extrema \((-263,263)\) of the norm-test polynomial. Use `range(263, -264, -1)` in the remainder loop, change both moduli to \(41\), and use `a+31*b` instead of `a+7*b`. The two remainders are \((0,0),(32,9)\).
