# Independent review of the bar pairings

**Verdict.** Equations (1)–(4) of [algebra.md](algebra.md) hold as stated in the version with (2) equal to $n(h-1)((h+1)/2)^{n-1}/2$. The bound in (2) improves to $((h+1)/2)^n-1$, with a further parity refinement below. The eight-vertex example gives equality in the improved estimate at every power. The result bounds actual bars left after pairing, while the total number of bars can be much larger.

I started with [target.md](target.md) at sibling revision `1cef0bf04425265b9c0c4023190469d831350e9f` and read the candidate before checking the cited tensor and grading rules. The target is $\log h(K)=o(c(K))$ uniformly for oriented classical knots in $S^3$ with $V_K=1$. This review does not establish it or the proposed $O(\sqrt N\log(2+N))$ upper bound for $c(K)\le N$.

## The tensor count

Use the marked reduced complex over $\mathbb F_2[H]$ as in [Detection 17, Section 2](../../Detection/17-mirror/JVP_mirror.tex). The connected sum tensors it over the coefficient ring because the marked component has the quotient label at each smoothing. At a crossing in one summand the saddle acts there, with the marked merge evaluating at zero and the marked split inserting $X+H$. The shifts add. The normal form and its one free summand are inputs.

For bars $x\to H^b y$ and $u\to H^a v$ with $b\le a$, the vector $w=yu+H^{a-b}xv$ is homogeneous of degree $\deg(yu)$. Directly,
$$
 d(xu)=H^b w,\qquad d(w)=0,\qquad d(xv)=H^b yv .
$$
The basis change is triangular even for $a=b$. Iterating with the leftmost shortest bar distinguished gives exactly the family $F_b^k\times F_{b-1}^{n-1-k}$. Distinct labels remain distinct even when the bidegrees coincide. For each factor choose a maximum admissible index matching and flip the first matched coordinate of a word. This preserves length and starting row and moves the cohomological degree by an allowed displacement. The distinguished bar and the chosen coordinate stay fixed under the flip. Counting the remaining words proves (1) for arbitrary $S$ without the Jones condition. The unrestricted word count follows by telescoping since $h_{b-1}-h_b=2m_b$. It gives $(h^n-1)/2$ even for $n=1$.

## A sharp upper bound at finite powers

Take $S$ to include every positive odd number through the cohomological span of the original normal form. That span is at most $c(K)$ by the cube. Each row at each original cutoff admits all opposite-parity pairs, giving $e_t(S)=\|V_t\|_1$. Deleting $h-h_t$ signed terms from $V_0=1$ yields
$$
 e_t(S)\le\min(h_t,h+1-h_t).
$$
This step uses the full coefficient cancellation. The weaker assumption $\|V_0\|_1=1$ suffices, and replacing $1$ by $\|V_0\|_1$ works in general. The matching in the tensor argument only needs small shifts on the original factors, even though the power may have much larger span.

Even adding three vanishing derivatives at $1$ to the determinant condition is insufficient in the formal model. Take one free origin and $\binom{2}{r}$ copies of the pair $I(r,r,4),I(r+3,r+2,4)$ for $0\le r\le2$. In each pair place unit Floer arrows from the first source to the second source and from the first target to the second target. These are disjoint jumps $(3,2)$, preserving the separate equal-variable comparison with the free origin. We get $h=17$ and
$$
 V_0=1+(1-z)^2(1-z^2)(1-z^4).
$$
Thus $V_0(-1)=1$ and $V_0-1$ is divisible by $(1-z)^4$. At $z=\exp(3\pi\mathrm i/4)$ we have $V_0(z)=1+2\sqrt2(2+\sqrt2)>9=(h+1)/2$. Equation (4) for the only length gives $U_n\ge(|V_0(z)|^n-1)/2$ even for unrestricted shifts. This eventually exceeds (2). The eight bars can also be repeated on top of any fixed formal unit completion, retaining the listed polynomial conditions and its separate equal-variable complex. The same exponential separation then holds for sufficiently many copies by telescoping (4) to the final free monomial. This example makes no assertion about a knot realization, signature or other geometric constraints.

Write
$$
 h=4q+1+2\delta,\qquad \delta\in\{0,1\},\qquad R=2q+1 .
$$
All $h_t$ are odd. The concave function $E(x)=\min(x,h+1-x,R)$ therefore majorizes $e_t(S)$ at $x=h_t$. For any nonnegative concave majorant $E$ on $[1,h]$, the term in (1) for $m_b>0$, with $u=h_{b-1}$ and $v=h_b$, is bounded by
$$
 \frac{u-v}{2}\sum_{k=0}^{n-1} E(v)^k E(u)^{n-1-k}
 =\frac n2\int_v^u L(x)^{n-1}\,dx
 \le\frac n2\int_v^u E(x)^{n-1}\,dx ,
$$
where $L$ is the chord between the endpoint values of $E$. The equality is integration of a power of an affine function and holds also for a horizontal chord. The intervals partition $[1,h]$. Both slopes of the displayed majorant contribute $(R^n-1)/2$ each and the plateau has width $2\delta$. Consequently
$$
 \boxed{U_n(S)\le R^n-1+\delta nR^{n-1}\le ((h+1)/2)^n-1.}
$$
The last comparison follows by expanding $(R+\delta)^n$. This includes $h=1$, $n=1$, and $h=3$, in which last case the bound is $n$. For $h>1$ the escaping fraction is at most $2(((h+1)/2)^n-1)/(h^n-1)\le 2(2/3)^n$. The original fraction $n(2/3)^{n-1}$ also follows from (2) since $(h^n-1)/(h-1)\ge h^{n-1}$.

## One shift for all powers

For $h>1$ fix a matching of $F_0$ leaving exactly one index, guaranteed by the row balances. Let $D$ count its distinct shifts, so $1\le D\le\lceil c(K)/2\rceil$, and put $A=(h-1)/(D+1)$. With the candidate's notation, $x_t+2(M_d-l_d(t))$ is a lower bound on $h-e_t(\{d\})$ by retaining surviving pairs. If each shift had a witness $t_d$ at which the bound was below $A$, at $T=\max t_d$ we would have
$$
 x_T<A,\qquad \sum_d l_d(t_d)\le\sum_d l_d(T)\le x_T,\qquad
 \sum_d x_{t_d}\ge x_T.
$$
The middle inequality uses disjointness in the original matching. The sum of the witness bounds would be at least $h-1-x_T>DA$, a contradiction. Thus one shift works simultaneously for all cutoffs and powers. This proves (3). Its exponential fraction follows from $(1-A/h)^{n-1}\le\exp(-(n-1)A/h)$.

One may round $A$ up to $a=2\lceil A/2\rceil$ since all $h-e_t$ are even. Applying the same chord estimate with $E(x)=\min(x,h-a)$ gives
$$
 U_n(\{d\})\le \frac{(h-a)^n-1+n a(h-a)^{n-1}}2 .
$$
This is an improvement without a claim of optimality for one displacement.

## Unrestricted shifts

For all positive odd displacements the minimum residual count at each length and row is the absolute signed imbalance, proving the norm equality in (4). Each bar contributes $(-1)^i z^j(1-z^b)$, giving the second equality by cutoff multiplicativity. With $\rho=\max_{t,|z|=1}|V_t(z)|$, choose a maximizing cutoff and point. Telescope (4) on both sides of that cutoff. The initial polynomial is $1$, and the final polynomial is $z^f$, so both have modulus one. Each side has variation at least $\rho^n-1$, and a length contributes at most $2\|A_{n,b}\|_1$. In particular
$$
 U_n\ge\rho^n-1.
$$
The upper argument uses the support length $1+(n-1)J$ for the product of the $n-1$ cutoff polynomials alone. Multiply its Parseval and Cauchy–Schwarz bound by $\|A_{1,b}\|_1\le m_b$ using convolution. This gives $U_n\le n(h-1)\sqrt{1+(n-1)J}\,\rho^{n-1}/2$ and verifies the claimed root limit for $\rho>1$.

For $\rho=1$, integrality, Parseval and $V_t(1)=1$ imply $V_t=z^{s_t}$. In $\mathbb Z[z^{\pm1}]/(1-z^b)$ two monomials agree exactly when their exponents agree modulo $b$. The quotient of their $n$th-power difference by $1-z^b$ has coefficient norm $n|s_b-s_{b-1}|/b$, including reversed and equal exponents. Thus the displayed linear formula holds and the identically zero case is possible.

## Formal equality and scope

For the four bars of the candidate, the length-one contribution is $-(1-z)(1-z^3)$ and the length-three contribution is its negative. Each of the four extra Floer arrows uses a distinct source and target, and all eight endpoints are covered. Their jumps are $(5,4)$ twice and $(3,2)$ twice. These give exponent zero and satisfy the odd jump restriction in [Detection 5, marked hypothesis and Theorem 6](../../Detection_5/jones-widths.tex). The direct sum of four unit arrows is graded contractible. Appending $p$ blocks to a fixed completion in rows $0,\ldots,4$ therefore preserves that separate comparison, with $h=h_{\rm old}+8p$ and $V_1(-1)=V_{1,\rm old}(-1)+4p$, so $\rho/h\to 1/2$. This use assumes a given completion and requires no quantitative bound on its size. The enlarged completion need not obey the size estimate of the existence theorem. For the free origin plus $p$ blocks alone, $\rho=R=1+4p$. The lower and upper bounds coincide at every $n$, including for shifts capped at the original span.

The parity-refined bound is sharp for every odd $h$ in the class of formal Bar–Natan normal forms alone. Write $q=2p+\epsilon$ with $\epsilon\in\{0,1\}$. Start with $p$ blocks and the free origin. If $\epsilon=1$, add $I(0,0,3)$ and $I(1,2,1)$ and move the free term to row $2$. The added Euler polynomial is $1-z^2$. If $\delta=1$, add $I(0,2\epsilon,2)$ and move the free term up two further rows. Again $V_0=1$. At $z=-1$ the four successive cutoffs are $1,R,R,1$. Lengths one and three contribute at least $(R^n-1)/2$ each by (4). The optional length-two bar contributes at least $nR^{n-1}$ by evaluating $A_{1,2}\sum_{k=0}^{n-1}V_2^k V_1^{n-1-k}$ there. This reaches the upper bound, with no assertion that these optional additions have the separate Floer comparison or a knot realization.

I reran `python3 -IB jones-moment-05/algebra_check.py` successfully on 21 formal examples. I also constructed the preceding forms for all odd $1\le h\le33$ and used the script's tensor rule through $1\le n\le8$. Summing absolute signed start counts grouped by $(j,b)$ agreed with the sharpened formula in all 136 cases.

The last implication in the candidate is valid. For a fixed unit of rank $h>1$ the specified matching leaves $o(h^n)$ bars, so $P_n(\{d\})/h^n\to1/4$ for the shift supplied by (3). A subexponential upper bound on these paired counts for every fixed allowed shift would then force rank one and hence detection by reduced Khovanov unknot detection. No such upper bound has been established. The estimates control the complementary count, and bounded bar length by itself imposes no formal limit on the number of copies.
