# Removing any common bound on size when the ranks stay bounded

Use the definitions from [the size theorem](spectrum.md), [the factorial tower](nested.md) and [the rank theorem](rigidity.md). Take as input this **lift condition** for a knot with $\Delta=1$. Let $F_d(q)$ be the Habiro invariant of $Y_d$ multiplied by its image under $q\mapsto q^{-1}$. For each fixed $l$, the coefficient of $y^l$ in $\log F_d(1+y)$ agrees for all sufficiently large positive integers $d$ with a Laurent polynomial in $d$ of highest exponent at most one. The threshold may depend arbitrarily on $l$. See [the check on the lift](lift.md).

**Claim using this input.** Suppose on the same infinite set of prime levels that $h_r(K)$ is bounded by a fixed $R$ and $H_r(K)<\infty$ at each level. There is no assumed common upper bound on $H_r$. Then all $b_{r,d}$ are one and all reduced colored Jones polynomials are identically one.

**Step 1.** By [rigidity](rigidity.md), $\Delta_K=1$ and the number of distinct nonzero eigenvalues is at most $R$. The cyclic covers are integral homology spheres. At each selected level, finiteness of $H_r$ implies that the nonzero eigenvalues are roots of unity by [spectrum, Section 1](spectrum.md). Their degrees over $\mathbb Q(\mu_{24r})$ are bounded by $R$ even without bounding multiplicities, since every conjugate over that field occurs as an eigenvalue. The totient argument of Section 2 there gives one integer $N$ such that each eigenvalue is $\beta w^e$ with $\beta^N=1$ at all the selected sufficiently large levels $r$ prime to $N$.

**Step 2.** For each fixed $l$ put $f_l(d)=[y^l]F_d(1+y)\in\mathbb Z$. This function is polynomial of degree at most $l$ on each residue class modulo $N$, for *all* positive $d$ in that class. To see this, at a selected prime $r>l+1$ use $w^2=1+y$ as in [spectrum, Section 3](spectrum.md), in the reduction of
$\mathbb Z[\mu_N,w]$ modulo $r$. This ring is $(\mathbb Z[\mu_N]/r)[y]/(y^{r-1})$ by coprimality of the conductors and the square-root change with constant term one. Along a fixed residue class, each $\beta^d$ is constant, and the coefficient of $y^l$ of the full product of traces with their conjugates is polynomial of degree at most $l$ in $d$ by the binomial formula. The weights need no fixed support for this calculation. Consequently the $(l+1)$st finite difference of $f_l$ of step $N$ at each fixed starting degree is zero modulo infinitely many primes. It is zero over $\mathbb Z$. This proves the assertion by Newton interpolation. Since $f_0=1$, each logarithm coefficient is likewise a polynomial on each residue class over $\mathbb Q$.

**Step 3.** Such a polynomial on a residue class agreeing eventually with a single Laurent polynomial must agree identically with it, by clearing powers of $d$. The lift condition therefore makes every logarithm coefficient affine in $d$ for every $d\ge1$. As $Y_1=S^3$, its value at one vanishes. Hence
$$
              F_d(1+y)=F_2(1+y)^{d-1}\qquad(d\ge1).
$$
The Taylor map is injective on the Habiro ring by [Habiro–Lê, Section 1.2](https://arxiv.org/pdf/1503.03549#page=6), so the identity holds before evaluation too.

**Step 4.** At a selected level the sequence $B_{r,d}$ is periodic because all contributing eigenvalues are roots of unity. In the positive embedding, take a positive period $m$. Then $F_2(w^2)^m=F_{1+m}(w^2)=1$. Since $F_2(w^2)$ is nonnegative real, it equals one. This holds on infinitely many primes. By [injectivity of evaluation at that set](https://arxiv.org/pdf/math/0605314#page=3), $F_2=1$ in the Habiro ring. Thus all $b_{r,d}=1$, and the size dichotomy gives the color conclusion. In particular a nontrivial example would yield infinitely many prime Jones units.

The assumptions about rank and finiteness at individual levels are separate. Neither has been deduced for general knots of ordinary Jones polynomial one.

## A consequence phrased in terms of growth

Fix a knot $K$ and a positive integer $R$. If for infinitely many prime levels $r$ one has simultaneously
$$
 h_r(K)\le R,\qquad
 \limsup_{d\to\infty} b_{r,d}(K)^{1/d}\le1,
$$
then all its reduced colored Jones polynomials equal one. In particular if there are only finitely many prime Jones units, **every fixed nontrivial knot** at all sufficiently large primes has either $h_r>R$ or $\limsup_d b_{r,d}^{1/d}>1$. The level threshold may depend on $K,R$. The latter alternative means exponential growth along a subsequence in degree, with the level held fixed.

Indeed invert the fixed Vandermonde system in [the size proof](spectrum.md#1-recovering-a-bound-on-the-multiplicities) on consecutive blocks at each embedding. If a base has modulus $\rho>1$, then a nonzero constant times $\rho^d$ is bounded by a constant times the largest absolute value in a block of fixed length starting at $d$. The limsup condition forbids this. Thus all bases in all embeddings have modulus at most one and $H_r$ is finite. Apply the joint result above and the [cable consequence](../jones-trial-22/colors.md).
