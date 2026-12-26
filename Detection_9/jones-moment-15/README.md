# Note 15. Jones detection, growth and finite tests

**The Jones unknot problem remains open.** We have neither a nontrivial knot with $V=1$ nor a proof that the set of prime exceptions is finite. The results below concern oriented classical knots in the three-sphere. We use the reduced zero-framed colored Jones polynomials $J_j$ indexed by dimension, with $J_1=1$ and $J_2=V$. A unit is a knot with $V=1$ as an integral Laurent polynomial.

## What can a fixed list of tests miss?

[Note 15A · Exponential growth at fixed braid index](matrices15.pdf) · [TeX](matrices15.tex)

Take any finite set of roots of unity, any fixed nonnegative order $D$ and any ideal $I$ for which the ring $\mathbb Z[q^{\pm1}]/I$ is finite. For example, impose both $q^h=1$ and reduction modulo an integer $k>1$.

**Even at braid index four**, there is a constant $c>0$ such that for every sufficiently large $N$ there are at least $\exp(cN)$ hyperbolic knots of at most $N$ crossings with pairwise distinct third colors, each having Mahler measure at least $\exp(cN)$ and each knot having stable smooth slice genus at least $cN$. They can all agree with the unknot on these tests simultaneously.

* All finite-type invariants of order at most $D$ agree.
* All ordinary Jones derivatives, including the values, through order $D$ at the chosen roots agree.
* Every color agrees modulo $I$, even though the colors are indexed by all positive integers.

[Theorems 1 and 6](matrices15.pdf#page=17) work at **each fixed braid index $m\ge4$**, with data from any knot admitting an $m$-strand presentation. The growth statement works separately for any fixed rational linear combination of the colors with nonzero highest coefficient in dimension at least two. We count distinct functions. Their Mahler measures may coincide. The constants depend on the data. The knots may change with the list. No conclusion about simultaneous exact equality at every root follows.

The key to [the proof](matrices15.pdf#page=15) is a summand of the braid action on which the crossing has its full spectrum. The exponents, after rescaling, are triangular numbers. They cannot be a sum of two nontrivial sets of nonnegative integers containing zero, since one would contain 1 and there are no consecutive positive triangular numbers. This prevents cancellation of the highest color after closure. A triple twist handles the exceptional root $q=-1$. Commutators raise the agreement order. A matrix growth argument then supplies distinct values with large logarithmic means on the same crossing budget.

**Conditional on a nontrivial kernel of the full generic fundamental braid representation**, [Theorem 2 and Corollary 8](matrices15.pdf#page=22) give exponential third-color growth with the exact ordinary polynomial fixed, for every realized polynomial and all sufficiently large fixed braid indices. Each such set also contains an infinite sequence of linearly independent smooth concordance classes, allowing increasing widths. A single ordinary unit supplies a trace constraint. The kernel hypothesis requires an operator identity and remains open.

## What composition actually gives

[Note 15B · What the third color detects](satellite15.pdf) · [TeX](satellite15.tex)

Attach two untwisted bands to a disk in alternate order, one on either side, and tie $L,H$ into them. For the boundary knot $B(L,H)$, [Theorem 2](satellite15.pdf#page=4) gives

$$
1-V_{B(L,H)}
=\frac{q+1+q^{-1}}{q+2+q^{-1}}(J_3(L)-1)(J_3(H)-1).
$$

The output has ordinary value one exactly when at least one input has third color one. This does **not** provide a way to compose arbitrary ordinary units while retaining unity.

* **Recovery for every knot.** [Theorem 3](satellite15.pdf#page=5) recovers $J_r(K)$ from $O(r\sqrt{N+1})$ ordinary Jones polynomials of prime ribbon knots of genus one, Alexander polynomial one and unknotting number at most eight, given an $N$-crossing diagram of $K$. Each query diagram has $O(r^2(N+1)^2)$ crossings. This uses new evaluations on associated knots.
* **Counting prime exceptions.** [Theorem 4](satellite15.pdf#page=7) starts from any nontrivial knot with $J_3=1$. At least $2^{N/4-o(N)}$ prime **ribbon** units through $N$ crossings then have genus one and Alexander polynomial one, with bounded bridge and unknotting numbers. Putting a ribbon double in the fixed band releases both choices of two-bridge knots on the other side. The former ribbon lower exponent $(\log 2)/8$ doubles. The exponent $(\log 2)/4$ without the ribbon requirement was already available in [Trial 24](https://github.com/crypsis3301/Jones-Vassiliev-Polynomial/blob/9886e08473f894aaa4a4941c458e15037a510631/Detection_7/jones-trial-24/RESULTS.md).
* **A second alternative.** If a knot with $J_3=1$ has any color different from one, [Theorem 8](satellite15.pdf#page=11) gives exponentially many distinct third colors with exponential Mahler measure on prime ribbon units under the same topological restrictions. [Theorem 7](satellite15.pdf#page=10) gives unconditional growth on prime ribbon knots when $V$ is free to vary.
* **A test for the missing step.** By [Theorem 5](satellite15.pdf#page=8), a uniform bound on $M(J_3)$ just on all units, or even $\max\log M(J_3)=o(N)$ there through $N$ crossings, is equivalent to the global implication $V=1\Rightarrow J_3=1$. Under any of these hypotheses, ordinary unity, third-color unity and unity in every color are equivalent. Detection by the entire tower is a separate question.
* **If the set of prime units is finite and nonempty**, every nontrivial unit has $M(J_3)>1$. The count excludes $J_3=1$, and the second logarithmic derivative at one excludes measure one. The measure then grows exponentially along connected powers while $V$ stays one.
* [Theorem 9 and Corollary 10](satellite15.pdf#page=12) treat arbitrary satellite patterns and loopless tangles under a growth assumption for each fixed ordinary polynomial and bridge bound. A failure of the stated matching property in any color gives an obstruction to this assumption.

## A global estimate to pursue

[Note 15C · Mahler measure under connected sums](products15.pdf) · [TeX](products15.tex)

Set $M(F)=\exp\int\log|F|$ with normalized angular measure and $E(K)=\sum_j a_j^2$ for $V_K=\sum_j a_jq^j$. The proposed inequality (Q) is $M(J_3(K))\le E(K)$. It is open. Even if each prime passes, the right side need not be supermultiplicative.

[Theorems 3 and 6](products15.pdf#page=4) prove (Q) strictly on each of the following two classes, separately. Repetitions and mirrors are unrestricted within each class.

1. For any sum of $n\ge1$ nontrivial torus knots, $M(J_3)\le30^{n/4}<E$.
2. For any sum of $n\ge1$ knots from the 10,207 table entries with $E\le175$, $M(J_3)<E$. For $n\ge2$, $\log(E/M(J_3))\ge0.35n-0.63$.

There is no assertion here about mixtures across the two lists. [Theorem 7](products15.pdf#page=13) gives a more flexible target. The estimate

$$
M(J_3(K))\le\max_{|q|=1}|V_K(q)|^2
$$

for all knots is equivalent to existence of one probability measure $\nu$ on the circle such that $\int\log|V_K|^2\,d\nu\ge\log M(J_3(K))$ for all knots. This weaker estimate still gives the full unit implication. A useful next test is to search for incompatible angular constraints from ordinary polynomials with the same small energy but different peaks. If the measure does not exist, the theorem guarantees a finite connected sum violating the maximum bound, with exponential violations on repetition. A violation on a nonunit would refute this proposed estimate while leaving detection open.

## Verification and reproduction

These are research drafts with independent model reviews and exact finite calculations. They have no external peer review or formal proof certification. We make no claim of literature priority. The earlier archive was read at revision `9886e08473f894aaa4a4941c458e15037a510631`. The current work is local.

The data source is [KnotInfo's PD table through 16 crossings](https://knotinfo.org/homelinks/database_download.php). The computation is unconditional on the listed diagrams. Identifying this list with the complete census uses its external classification. The table stores coefficient arrays up to monomials and possible inversion, which preserve the estimates. The input archive is external and identified by digest in [Section 6](products15.pdf#page=12).

Run from the extracted directory with Python 3.10 or later, assertions enabled. The second command additionally uses Bash, a C++17 compiler with OpenMP, unzip and the [original archive](https://raw.githubusercontent.com/knotinfo-org/assets/main/PD_3-16.txt.zip).

```bash
python3 -I mixedverify.py extended.jsonl 4
bash replay.sh /path/to/PD_3-16.txt.zip 8
```

The replay screened 1,701,935 diagrams, matched the coefficient file byte for byte and passed the integer certificates. See [the replay log](verification.txt). Independent checks used checkerboard graphs for the full filter and both retained polynomial lists. For the papers run pdfLaTeX three times per source. Keep the three PDFs together for their relative links.
