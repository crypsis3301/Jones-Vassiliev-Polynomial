# How much can the ordinary Jones polynomial hide?

[Paper XI](third-color.pdf) · [TeX](third-color.tex) · [Round 30 objective](target.md) · [Research record](STATE.json)

Write $J_j$ for the reduced, zero-framed colored Jones polynomial in dimension $j$, so $J_2=V$. Write $M$ for Mahler measure and $c$ for minimum crossing number. A Jones unit is a knot with the exact Laurent identity $V=1$. Unknot detection and finiteness of exceptional prime units remain open.

## What changed for detection

[Theorem 1](third-color.pdf#page=1) disproves the proposed inequality (Q) of [Note 15C](../../Detection_9/jones-moment-15/products15.pdf). Even replacing the right hand side by **any fixed positive power of the sum of the absolute coefficients** fails. For every $a>0$ there is $b>0$ such that for all large $N$, at least $e^{bN}$ prime knots through $N$ crossings have pairwise distinct ordinary polynomials, determinant one, zero curvature at the determinant, and

$$
M(J_3(K))>e^{bN}\left(\sum_i |v_i|\right)^a,\qquad V_K(t)=\sum_i v_i t^i .
$$

These examples have positive ordinary span. The proof uses a winding-one satellite with a fixed multiplier $W$ of span 37 and determinant one, [printed on page 6](third-color.pdf#page=6). Its third color depends on higher colors of the companion. Iterating and taking connected powers makes the difference in growth arbitrarily large. The multiplier differs from the one in Note 08.

[Corollaries 3 and 8](third-color.pdf#page=16) give a separate consequence of *one* hypothetical nontrivial unit. At least one of the following must occur.

* There are at least $2^{N/4-o(N)}$ prime ribbon units through $N$ crossings of genus one with Alexander polynomial one. This is [Note 15B, Theorem 4](../../Detection_9/jones-moment-15/satellite15.pdf) if $J_3=1$.
* There are at least $bN^2$ distinct third colors with $\log M(J_3)\ge bN$ on prime knots through $N$ crossings having **exactly $V=W$**, for some $b>0$. If some unit differs from the unknot in any color, this conclusion holds. At $W^d$ the exponent becomes at least $d+1$ for every fixed $d$, and $2d-C$ for all sufficiently large fixed $d$.

A bound of $o(N^2)$ for the count in the second alternative, at every positive linear threshold, would force every Jones unit to agree with the unknot in all colors. An upper exponential rate strictly below $(\log 2)/4$ in the first alternative would then complete detection. [Neither upper bound is proved](third-color.pdf#page=18). In particular the paper gives no new absolute upper bound for the number of prime Jones units.

## Two tests on a single knot

[Theorem 2](third-color.pdf#page=2) gives fixed patterns $S_d$ for every knot $K$. Their ordinary values are $W^d V_K$. Let $K_k$ be the connected sum of $k$ copies of $K$. The limits of $\log M(J_3(S_d(K_k)))/k$ vanish at every depth if and only if all colors of $K$ equal one. They are eventually positive in depth otherwise. The proof handles ties of moduli on the entire unit circle by [varying its radius](third-color.pdf#page=8).

[Theorem 7](third-color.pdf#page=13) counts distinct third colors when the number of connected copies and disk twists at each of $d$ layers ranges from zero to $n$. For a fixed finite list of starting knots, the count is of order $n^{d+R_d}$. The increments of $R_d$ eventually equal the multiplicative rank of the full colored sequences of the starting knots. This rank records independent multiplicative relations across all dimensions. It is unrelated to Khovanov rank. For one starting knot the limiting exponent per layer is one if all colors are one and two otherwise. The upper count applies to this construction. The lower bounds also apply to counts through minimum crossing number after rescaling.

## What happens at finite order

[Theorem 9](third-color.pdf#page=17) starts with a knot agreeing with the unknot through any prescribed finite type order $m$ from [Paper X](../jones-moment-29/modular-growth.pdf). For any $a>0$ and all large $N$, at least $N^a$ prime knots through $N$ crossings have **one common ordinary Jones polynomial** and pairwise distinct third colors with logarithmic measure at least linear in $N$. They agree through order $m$ even after any common knot satellite operation. A comparison knot at $W^d$ passes the same tests with bounded third-color logarithmic measure.

The common ordinary polynomial of the large family is $W^d V_H^{s_N}$ with $V_H\ne1$ and $s_N$ growing linearly. The comparison value $W^d$ stays fixed. This distinction is why the finite order construction leaves the exact question open.

## Checks and related explorations

The paper supersedes the preliminary [finite examples](synth.md) and [torus estimate](mah.md). Local reviews cover the [annular calculation](ladder-review.md), [torus and curvature argument](separation-review.md), [limit](limit-review.md), [first manuscript](final-review.md), and [rank and finite type extensions](d-review.md). The two section references in the first report and the scope of the agreement in Theorem 9 have been clarified. These are internal checks. The previous structural results remain inputs.

Run from the Detection_10 directory with Python 3, assertions enabled and the earlier files from [the recorded revision](https://github.com/crypsis3301/Jones-Vassiliev-Polynomial/tree/86ed3865ded031693776f7a9decb3c9e98f73b95). The planar computation is self-contained. Two tensor computations also use the word in Note 08. The first check reads the printed coefficients directly from the TeX.

~~~sh
set -eo pipefail
for test in check-paper ladder-review mah-ordinary annulus pairs forward synth-cable synth-bound synth-odd
do
  python3 -IB "jones-moment-30/$test.py" | cmp - "jones-moment-30/$test.txt"
done
python3 -IB ../Detection_9/jones-moment-17/curvcheck.py
(cd jones-moment-30 && sha256sum -c SHA256SUMS)
~~~

The [joint crossing tests](pairs.md) and [review](pairs-review.md) show how minimum diagrams of one knot can differ, and why local agreement alone need not give an immediate simplification. The census identification uses Note 26. The [formal plat examples](forward.md) and [review](forward-review.md) separate integral isometries from conditions needed for braid realizability. Neither argument excludes an additional knot under the inherited comparison. The files `ladder.py` and `forward-search.py` are exploratory. The TeX compiles with three passes of pdflatex.
