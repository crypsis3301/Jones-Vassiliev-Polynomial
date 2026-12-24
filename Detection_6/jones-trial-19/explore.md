# Trial 19, Explorer

Before consulting earlier approaches, I chose to investigate cut tangles. For every ball cutting the knot in four points, the two planar coefficients of the inside tangle pair with the outside coefficients to a Laurent unit by the full Jones identity. Thus the inside vector is unimodular over the entire Laurent ring. Can one use this simultaneously over all cuts to restrict the boundary values of colourings in the involution quandle of the orbifold, and hence bound the number of alternating-group representations of the double cover?

## An exact test using one pair of twists that preserve the count

The starting point is ab17fb76 and Trial 18. Trial 17's Explorer already mentions the cut-vector condition. Here is a converse using just two closures at any **one** chosen two-strand site. The parameter depends on the Jones span alone. No bound on coefficient size is assumed.

Let $K$ be any classical knot and $D\ge1$ any integer upper bound for the span of $V_K$. Choose a ball meeting it in two parallel trivial strands, oriented either way. Write $K_n$ for the result of inserting $n$ full twists there, $K_0=K$. Take a prime $p>4D^2$, an integer $J$ with $2^J>2(p+1)D(D+2)$, and

```math
m=\mathrm{lcm}(30,1,2,\ldots,2D^2,2^{J+D}).
```

Then the three sets of homomorphisms to $A_5$ for $Y_2(K)$, $Y_2(K_m)$ and $Y_2(K_{2m})$ identify via restriction to the common exterior. Moreover

```math
 V_K=1 \quad\Longleftrightarrow\quad
 (V_{K_m},V_{K_{2m}})=\mathbb Z[t,t^{-1}].
```

The right hand side means an integral Laurent Bézout identity. Coprimality over $\mathbb Q$ would lose the resultant condition below.

**Maps.** The cover of the ball is an annulus times an interval, a solid torus. The annulus is the double cover of a disk branched at two points. A full twist acts on its boundary torus by two Dehn twists along the annulus core. Indeed a full twist downstairs is a twist about a curve enclosing both points, whose annular collar lifts to two parallel collars, each mapping homeomorphically. Thus if the unmodified meridian is $\mu$ and the core slope is $\lambda$, the filling relation becomes $\mu\lambda^{\pm 2n}=1$. Every map of the common exterior group to $A_5$ satisfies $\lambda^{30}=1$, so the three filling relations give identical subsets of maps. Extension is unique by van Kampen. This also works for any finite group of exponent dividing $2m$.

**Skein identity.** Put $R=\mathbb Z[t,t^{-1}]$ and $t=A^{-4}$. Choose twist direction so one crossing is $A I+A^{-1}e$ with $e^2=(-A^2-A^{-2})e$. Divide the full twist by $A^2$ to get $U=I+(A^{-2}-A^{-6})e$, so $Ue=t^2e$. Hence

```math
 U^n=I+[n]_{t^2}(U-I),\qquad [n]_x=1+x+\cdots+x^{n-1}.
```

Apply the exterior bracket, normalized by the original writhe, to obtain $F_n=V_K+[n]_{t^2}B$ with $B=F_1-V_K$. Each $F_n$ equals $V_{K_n}$ up to the unit $A^{-2n+6ns}$, where $s=\pm1$ is the oriented sign of the inserted crossings. In particular $B\in R$. Since

```math
 F_{2m}=(1+t^{2m})F_m-t^{2m}V_K,
 \qquad (F_m,F_{2m})=(V_K,[m]_{t^2}B),
```

the forward direction is immediate and the reverse hypothesis implies $(V_K,[m]_{t^2})=R$.

**Why one such $m$ suffices.** Shift $V_K$ by a Laurent monomial to an integral polynomial $f$ with nonzero constant term and degree $d\le D$. It has $f(1)=1$. Each $t^{2^j}+1$ for $J\le j\le J+D$ divides $[m]_{t^2}$, since its roots have order $2^{j+1}>2$ dividing $2m$. Thus every corresponding resultant with $f$ has absolute value one. Indeed multiplication by $f$ is invertible on the free integral module $R/(t^{2^j}+1)$.

Write $M(f)=|a_d|\prod_i\max(1,|\alpha_i|)$ for the Mahler measure, using the leading coefficient and all roots with multiplicity. Replace each $\alpha_i$ outside the unit disk by its reciprocal to get $w_i$ in the closed unit disk. For $r=2^j$ the resultant formula gives

```math
 1=M(f)^r\prod_{i=1}^d |1+w_i^r|.
```

For fixed $w_i$ at most one of these $D+1$ indices has $|1+w_i^{2^j}|<2^{-D-2}$. At every later index $k$ in the range, raising to the even power $2^{k-j}$ would place $w_i^{2^k}$ within $2^{k-j}2^{-D-2}\le 1/4$ of $1$ by telescoping. At some index there are therefore no exceptional roots. This gives

```math
 \log_2 M(f)\le D(D+2)/2^J<1/(2(p+1)).
```

In particular $f$ is monic up to sign. We give the elementary measure gap needed here. If a monic irreducible factor $g$ of degree $h$ has a root which is not a root of unity, write $z_i$ for its roots and $g_p$ for the monic polynomial with roots $z_i^p$. These powers are pairwise distinct since a quotient of distinct roots cannot be a primitive $p$th root, whose degree $p-1$ exceeds $[\mathbb Q(z_i,z_k):\mathbb Q]\le h^2$. They are disjoint from the original roots, since a common root forces $g=g_p$ by irreducibility, and iteration of the resulting permutation would force all roots to be roots of unity. The polynomial $g_p$ is integral and $g_p\equiv g\bmod p$ by symmetric polynomials and Frobenius. Thus the nonzero resultant of $g,g_p$ is divisible by $p^h$, by taking the determinant of multiplication by $g_p$ modulo $g$.

The Vandermonde determinant on the combined $2h$ roots has absolute value at least $p^h$, since the other factors are the square roots in absolute value of two nonzero integral discriminants. Hadamard's row bound gives

```math
 p^h\le (2h)^h M(g)^{(p+1)(2h-1)}.
```

As $p>4D^2$, this implies $\log_2 M(f)\ge\log_2 M(g)>1/(2(p+1))$, a contradiction. All roots of $f$ must therefore be roots of unity. A root of order $b$ has $\varphi(b)\le D$ and $b\le2\varphi(b)^2$ by the prime-power formula. For $b>2$ it is a root of $[m]_{t^2}$, impossible. Order one contradicts $f(1)=1$ and order two would force $2\mid f(1)$. Hence $f=1$. The original Jones monomial is $1$ because $V'_K(1)=0$. This last identity follows by differentiating the normalized skein relation, using the two-component value $-2$ at one, so that the derivative is unchanged by a crossing change.

## Remaining obstruction

For the target over all nontrivial prime classical knots, the test identifies exactly the contributing centers $K$ by an integral relation between two closures with identical representation sets. Neither modified closure is required to be prime. A sufficient and necessary missing assertion in this formulation is that, outside a fixed finite set of rational primes, divisibility of the common count forces the two polynomials to generate a proper ideal. No relation between the offending rational prime and the residue characteristic of such an ideal is required. The two displayed calculations explain the gap. Restriction on the group side identifies the same representation sets for **every** center, whereas the ideal calculation sees the center through $V_K$ and the response $B$. The common representation set alone has supplied no reason for the required simultaneous zero. This is an exact reformulation and does not establish finite prime support.
