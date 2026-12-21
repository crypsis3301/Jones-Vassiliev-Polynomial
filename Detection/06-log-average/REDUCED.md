# Reduced shadows and independent connected sums

This supplement to [Bigon signs and logarithmic averages on knot shadows](JVP_log_average.pdf) imposes the no-nugatory-crossing condition. The manuscript's enumeration includes curls. The probability model and numerical estimates below specify what changes after excluding them.

## What the quadratic symbol detects

Let $G$ be the interlacement graph, $M$ its adjacency matrix, and $\varepsilon_i$ the writhe signs of a resolution. In the positive-minus-negative convention for differences, equation (2) gives

$$
\partial_i\partial_j u_2=-3M_{ij},\qquad
u_2(\varepsilon)=c_S-\frac34\sum_{ij\in E(G)}\varepsilon_i\varepsilon_j .
$$

An isolated chord is nugatory. Indeed the two arcs between its visits have no mutual crossings, so a separating curve through that crossing can be drawn by taking a regular neighborhood of one arc and filling the holes away from the other. Conversely a nugatory crossing has no interlacing chord. Thus on a nonempty reduced shadow **every row of the symbol has a nonzero entry**. A single entry vanishes on a nonedge, and $u_2$ itself can vanish at a resolution of a reduced shadow. At a parallel bigon the marked entry is always $-3$.

Theorem 1.1 uses a sequence of auxiliary braid words. Individual deletions need not preserve reducedness. At the first positive bias, restrict to the connected interlacement component containing the two linked crossings. Both conditional laws factor over components, so the bias is unchanged. The resulting shadow is reduced. The linked pair still has identical neighborhoods outside the pair. This proves the sufficiency of testing those pairs on reduced shadows without assuming that every intermediate word was reduced.

## A finite probability certificate

Take independent, uniform resolutions $X_1,\ldots,X_m$ of a fixed nonempty reduced shadow $S$ and let $Y_m$ be their connected sum. Write $U(S)$ and $J(S)$ for the counts of unknot and Jones-unit resolutions. As in [Proposition 1.1 of the connected-sum draft](../02-connected-sums/JVP_sums.pdf),

$$
Q_m(S)=\Pr(Y_m=U\mid V_{Y_m}=1)
=\left(\frac{U(S)}{J(S)}\right)^m .
$$

Knot genus is additive. In a product of integral Laurent polynomials equal to one, each factor is a unit, and the normalization $V(1)=1$, $V'(1)=0$ forces every knot factor to equal one. A descending choice gives a positive denominator. Repeating a single random resolution without resampling instead gives $U(S)/J(S)$ for every $m$.

For every component $H$ let $N_2(H)$ count its resolutions with $u_2=0$, and set $B=\max_H N_2(H)$. If $h$ is the largest component size, then

$$
B\le 3\cdot 2^{h-2}.
$$

Indeed each component has an interlacing pair. For each fixed exterior assignment, the mixed difference $-3$ rules out at least one of the four sign choices. If detection fails on $S$, it fails on a component $H$. A bad vertex and its simultaneous sign reversal are distinct bad vertices, even for an amphichiral knot. Therefore $J(H)-U(H)\ge 2$. Factorization now gives the alternative

$$
Q_m(S)=1\quad\text{or}\quad
Q_m(S)\le (1-2/B)^m\le \exp(-2m/B).
$$

In particular, **one rigorous lower bound** $Q_m(S)>1/2$ with $m\ge\lceil B\log(2)/2\rceil$ proves that every Jones-unit resolution of $S$ is an unknot. One can use $\lceil 3\cdot 2^{h-3}\log 2\rceil$ without computing $N_2$. Empirical success in a finite sample does not establish the required inequality.

For a fixed $S$ even a subexponential lower bound along an unbounded subsequence forces $Q_1(S)=1$. If one counterexample exists, a minimal diagram has a reduced shadow on which $Q_m(S)$ decays exponentially. The universal limit question is therefore equivalent to detection.

## A growing-order deterministic test

Fix a finite set of possible diagrams, for example all resolutions of $S$. Let $P$ have simple roots at zero and all nonzero roots of their Jones polynomials. If $F$ is a product of these polynomials then $PF'/F$ is a polynomial of degree less than $\deg P$. This follows by writing the logarithmic derivative as a sum of simple fractions. If $F$ agrees with one through order $d\ge\deg P$ at one, this polynomial vanishes to order at least $d$. Hence $F=1$.

Consequently for any $d(m)\to\infty$, however slowly, the conditional probability using the single test $Z_{d(m)}(Y_m)$ equals $Q_m(S)$ for all sufficiently large $m$ on a fixed shadow. The required order depends on the allowed diagrams. Proposition 4.1 of the manuscript exhibits nontrivial knots passing every prescribed fixed order on connected, hence reduced, shadows.

For a single sequence testing all reduced shadows, let $k=k(m)$ tend to infinity slowly enough that

$$
1+\sum_{\ell=1}^k \ell\,24^\ell\le d(m),\qquad 24^k\le\sqrt m .
$$

For sufficiently large $m$ one may take the largest such $k$. Sample each summand independently and uniformly from all rooted reduced diagrams with $1$ through $k$ crossings. Equivalently weight each shadow by its number of resolutions and resolve it fairly. The map count and breadth bound in the manuscript show that the first inequality bounds $\deg P$ from above by $d(m)$. Let $T_k$ be the number of allowed diagrams. Then $T_k<2\cdot24^k$. For every sufficiently large $m$ there are two alternatives.

- If detection holds through $k$ crossings, the conditional probability given $Z_{d(m)}$ is one.
- Otherwise at least two allowed diagrams are nontrivial Jones units. The conditional probability is at most $\exp(-2m/T_k)\le\exp(-\sqrt m)$.

Every knot of crossing number at most $k$ has a minimal reduced diagram, with the unknot represented, for example, on the trefoil shadow when $k\ge3$. Thus beating $\exp(-\sqrt m)$ at even one such $m$ would certify detection through $k(m)$ crossings. Doing so along an unbounded subsequence would prove detection for all knots. This argument supplies a deterministic implication. It leaves the lower bound open.

## The logarithmic average under the reduced law

Use a subscript $r$ for the reduced model and count the empty diagram once. Delete the singleton term from the connected-component series of the manuscript,

$$
P_r(x)=P(x)-4x,\qquad A_r(z)=1+P_r(z A_r(z)^2).
$$

The same decomposition at the first letter proves this identity. All nonempty graph components have at least three crossings because every degree is even. The terms of sizes three and four are $12x^3$ and $48x^4$, so the reduced counts are positive in every sufficiently large size. Concatenation is still injective and preserves reducedness. Supermultiplicativity gives an exponential growth constant, with reciprocal $\rho_r>0$. For the limit at all sizes, concatenate copies of any fixed admissible size $b$ and a remainder of size between 6 and $b+5$.

Put $a_r=A_r(\rho_r)$ and $x_r=\rho_r a_r^2$. Differentiation below the radius gives $2xP_r'(x)<A_r(z)$ for $x=zA_r(z)^2$. Since $xP_r'(x)\ge3P_r(x)$, this proves

$$
1+12\rho_r^3\le a_r\le6/5,\qquad
2x_rP_r'(x_r)\le a_r,\qquad x_r>\rho_r .
$$

The interval marking argument of Theorem 2.1 now applies verbatim with reduced components. In particular the limiting free fraction is $2\rho_r P_r'(\rho_r)\ge72\rho_r^3>0$. The limiting log ratio on the selected face is

$$
\Lambda_r=2\sum_{H}U(H)\rho_r^{|H|}\log\frac{J(H)}{U(H)}
$$

where $H$ ranges over reduced connected interlacement shadows. Every counterexample gives a positive summand. With separate component tests, the proof of Theorem 3.1 yields $0\le\Lambda_{r,d}-\Lambda_r\le(\log 2)a_r^{1-2d}$. The uniform estimate in (15) also has an exponential tail, since $\limsup_k(P_{r,k}/A_{r,k})^{1/k}\le\rho_r/x_r<1$ along admissible sizes. These statements establish convergence of the approximation. They do not show $\Lambda_r=0$. The curl-based constants in the original draft apply only to its unrestricted sampling law.
