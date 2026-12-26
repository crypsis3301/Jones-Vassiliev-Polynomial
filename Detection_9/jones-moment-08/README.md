# Jones units as companions of prime knots

[Research draft, 25 pages](companions.pdf) · [TeX](companions.tex) · [Exact checks](verification.txt) · [Research record](STATE.json)

**No second unit twist is assumed.** We give a construction on every oriented knot in the three-sphere. A single nontrivial knot with ordinary normalized Jones polynomial one would force at least a constant times $G$ distinct prime knots of each sufficiently large Seifert genus $G$, all at a single explicit polynomial $W$ and with at most $15G$ crossings. These primes have determinant 293. The construction does not produce any prime with polynomial one or decide how many such primes exist.

## How it works

The [five-strand construction](companions.pdf#page=4) uses the braid words of [Bigelow](https://arxiv.org/pdf/math/9904100) and the one-cup calculation of [Ren](https://arxiv.org/pdf/2609.11084). The pattern has winding one, wrapping three and annular bracket degree one. Its two-parallel has degree six. For every knot $C$ and integer twist $m$ we obtain

$$
V_{P_m(C)}=W V_C.
$$

For nontrivial $C$ the output is prime and its oriented type [recovers both inputs](companions.pdf#page=11). The twist changes genus by an integer function with a finite interval of minima and slope one in absolute value off this interval. No presentation of $C$ or twisting behavior of $C$ is required. [Theorem 2](companions.pdf#page=3) also counts prime knots at $W^k V_J$ for any fixed knot $J$ by iteration.

## Three counts with different scopes

* [Theorem 1](companions.pdf#page=2) allows any pattern of absolute winding one and wrapping three with a three-point cut in an annular diagram of at most 60 crossings. One output with value $W$ on the connected sum of 64 copies of $K$ forces $V_K=1$. The explicit pattern works on all units. The power is a convenient bound in a polynomial degree argument. No optimality is claimed.
* [Theorem 11](companions.pdf#page=20) uses the single fixed pattern with arbitrary nontrivial companions, without powers. If prime units are finite in each genus, the genus series of these prime outputs at $W$ is the product of a rational series and the Euler product of prime units with its constant term removed. For $0<q<\infty$ oriented prime units with genera $d_1,\ldots,d_q$, their outputs number $2G^q/(q!\prod_i d_i)+O(G^{q-1})$ at genus $G$. Each knot is counted once. The two small constants in the rational series are characterized by a finite list of genera and have not been numerically evaluated.
* [Theorem 14](companions.pdf#page=23) requires no satellite presentation. Let $D_N$ count all oriented knots at $W$ with minimum crossing number at most $2N$ and each prime summand of minimum crossing number at most $N$. Let $S_N$ count the primes among them. The argument uses irreducibility of $W$ and also works for any realized nonunit irreducible Jones polynomial. With $q$ possibly infinite, it gives

$$
\lim_{N\to\infty}\frac{\log(D_N/S_N)}{\log N}=q.
$$

The two crossing restrictions matter. [Section 23](companions.pdf#page=24) gives a bivariate Euler product with finite coefficients and a separate weighted identity for the reduced Khovanov rank. The latter drops the total crossing cutoff. We have no independent bound deciding the limit or convergence of the reciprocal rank sum.

## Reproduction and review

Use Python 3.8 or later and a TeX installation with pdfLaTeX, Palatino and TikZ. From the source directory run

```sh
python3 -IB fresh.py
python3 -IB pattern_check.py
python3 -IB factor.py
pdflatex -interaction=nonstopmode -halt-on-error companions.tex
pdflatex -interaction=nonstopmode -halt-on-error companions.tex
```

The first two programs independently compute the same 33 coefficients using planar matchings and tensors. The third proves irreducibility modulo 37 by finite field arithmetic. Compare with [the transcript](verification.txt). A separate matrix calculation is in [the ratio audit](ratio-review.md).

The draft contains the controlling statements and proofs. The source bundle includes intermediate research notes and independent model reviews, some of which refer to earlier weaker constants. These reviews and finite checks do not constitute formal verification or external peer review. The comparison revision is [9886e08](https://github.com/crypsis3301/Jones-Vassiliev-Polynomial/tree/9886e08473f894aaa4a4941c458e15037a510631). Local work only.
