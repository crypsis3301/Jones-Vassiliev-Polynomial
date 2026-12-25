# Uniform visibility for varying Khovanov row laws

Trial 21, developer. Input Jones-Vassiliev-Polynomial at `1cef0bf04425265b9c0c4023190469d831350e9f`, beginning with `Detection_6/README.md` and `Detection_6/jones-intervals.tex`. This is a proposed proof, self-checked. The target remains to show that **some** finite $D$ has $Z_N=O(N^D)$ along an unbounded sequence of integers. By the interval theorem this would prove finiteness of the oriented nontrivial prime knots in $S^3$ with $V_K=1$. The estimates below apply across all crossing numbers, with no fixed prime, genus or primeness assumption. They leave the count unresolved.

## A positive upper bound

Let $X_K$ be the half-quantum row of a uniform reduced mod-two Khovanov basis element. Use the following notation.

$$
 s_K=\operatorname{Var}(X_K),\qquad h_K=\dim\widetilde{\mathrm{Kh}}(K;\mathbb F_2),
 \qquad C_K=\sum_j\Pr(X_K=j)^2,
$$

$$
 F_K=\max\left\{\frac{1-h_K^{-2}}4,\ \frac9{125 C_K^2}-\frac1{12}\right\}.
$$

Thus $C_K$ is a collision probability on a single copy. Write $K=\#_i P_i$ with oriented prime factors repeated with multiplicity, and put

$$
 L_K=\max\left\{F_K,\sum_i F_{P_i}\right\}.
$$

For any **nontrivial unit** $K$ of crossing number at most $B$, uniformly over $n\ge n_B=256[2(B+1)]^6$,

$$
 \boxed{\displaystyle
 y_n(K)=n p_n(K)^2\ \le\ \frac{1+O((\log B)^{3/2}/B)}{4\pi L_K}.} \tag{1}
$$

In particular $F_P\ge 2/9$, and $F_P\ge (9/125-25/972)C_P^{-2}$ because $C_P\le5/9$. The bound incorporates dispersion in every individual factor, however large its complexity. If there are $m$ factors it gives at most $(1+o(1))9/(8\pi m)$. A factor satisfying $C_P\le1/r$ incurs a cost of order at least $r^2$, even if other factors have concentrated rows.

The global consequence, using the exponentially small nonunit tail of `Detection_6/jones-intervals.tex`, is

$$
 Z_N\le O(e^{-bN^2})+\frac{1+o(1)}{4\pi}
 \sum_{\substack{N<c(K)\le 2N\\V_K=1}}\frac1{L_K},\quad b>0. \tag{2}
$$

All sums count unoriented types with distinct mirrors separate. Both terms in the maximum defining $L_K$ are orientation independent. The error in (1) is uniform **before** summation. No hypothesis on how many exceptional knot types there are enters its proof.

The key issue in obtaining (1) is whether a large variance really reduces visibility at the prescribed power $n_B$. A vanishing fraction of ranks might carry all the information that the row lattice has small step. The following formula captures this effect.

## A uniform residue formula

The knot-theoretic inputs from Sections 2–3 of `Detection_6/jones-intervals.tex` are the span bound $\operatorname{span}X_K\le c(K)$, the atom bound $(1+1/h_K)/2\le2/3$ for nontrivial knots from the reduced Bar–Natan pairs and rank-one detection, and the independent sum rule under connected sum. They imply $1/6\le s_K\le B^2/4$. Exact unity makes the zero row the **only** visible row of the mirror power, so that the whole probability in question is a return probability.

Set $X=X_K$, $s=s_K$, $D=X-X'$ for independent copies, $\phi(u)=\mathbb E\cos(uD)=|\mathbb E e^{iuX}|^2$ and $T(u)=1-\phi(u)$. Choose any $1\le d\le B$ with $\Pr(|D|=d)\ge1/(3B)$. Such a distance exists since $\Pr(D\ne0)\ge1/3$. For $u_j=2\pi j/d$, let

$$
 R=\sum_{j=0}^{d-1}\phi(u_j)^n
   =d\Pr(D_1+\cdots+D_n=0\bmod d)
$$

with independent $D_i$. This is a positive number between $1$ and $d$. Uniformly over the same range,

$$
 \boxed{\displaystyle p_n(K)=
 \frac{R}{\sqrt{4\pi n s}}\left(1+O\left(\frac{B^2(\log n)^{3/2}}{\sqrt n}\right)\right).} \tag{3}
$$

For a fixed row law $R$ tends to the gcd of the occupied row differences. For varying row laws it retains the mass of all nearly maximal frequencies. For a fixed finite list of prime factors the gcd formula of Trial 16 follows from (5) below, using the individual factors including repetitions. Equation (3) requires no list or lower bound on a positive row mass.

### Proof of (3)

By Fourier inversion $p_n=\int_{-\pi}^{\pi}\phi(u)^n\,du/(2\pi)$. Work modulo $2\pi$ and write $u=u_j+v$ with $|v|\le\pi/d$. Then

$$
 T(u)\ge\frac{1-\cos(dv)}{3B}\ge\frac{2d^2v^2}{3\pi^2B}.
$$

Outside $|v|\le a=100\sqrt{B\log n/n}/d$ the entire integral costs $O(n^{-40})$. On each retained arc split the draws of $D$ by whether $u_jD$ is in $2\pi\mathbb Z$. On the complementary event $E_j$ the chord $|1-e^{iu_jD}|$ is at least $4/d$, so that

$$
 \Pr(E_j)\le d^2T(u_j)/8,\qquad
 1-\cos((u_j+v)D)=(1-\cos(u_jD))(1+O(d B |v|))
 \quad\text{on } E_j.
$$

Indeed the chord changes by at most $B|v|$ and $dBa=o(1)$. Thus if $T_j=T(u_j)>100\log n/n$, the integrand is $O(n^{-40})$ throughout the retained arc. Discarding these centers also costs at most $d n^{-100}$ in $R$.

For the remaining centers, the second moment lost on $E_j$ is at most $B^4T_j/8=o(1)$. The full second moment is $2s\ge1/3$. Since $B a=o(1)$, the complementary draws alone give $T(u_j+v)\ge s v^2/4$ on the arc for all sufficiently large $B$. Cut again to $|v|\le b_0=20\sqrt{\log n/(ns)}$. The portion removed costs $O(n^{-100})$ in the integral. This inner interval fits inside the first one since $2s\ge d^2/(3B)$.

On the inner interval Taylor expansion on $E_j^c$ and the chord estimate on $E_j$ give

$$
 T(u_j+v)=T_j+s v^2+
 O\left(B^2|v|T_j+B^4 v^2T_j+s B^2v^4\right).
$$

After multiplication by $n$ the error is $O(B^2(\log n)^{3/2}/\sqrt n)$, which tends to zero uniformly. The logarithmic expansion adds only $O((\log n)^2/n)$, so the integrand is

$$
 \phi(u_j)^n e^{-ns v^2}
 \left(1+O\left(B^2(\log n)^{3/2}/\sqrt n\right)\right).
$$

Integrate the Gaussian and sum. The discarded absolute errors are negligible relative to $R/\sqrt{4\pi ns}$ because $R\ge1$ and $s\le B^2/4$. This proves (3).

## A common modulus for every summand

Let $g$ be the lcm of the denominators in lowest terms of all $j/d$ with $T_j\le100\log n/n$, including $0/1$. Then $g\mid d$ and

$$
 R\le g+d n^{-100}. \tag{4}
$$

For **each** independent summand $X_i$ of $X$, or for $X$ itself, $|\mathbb E e^{iu X_i}|^2\ge\phi(u)$ by multiplicativity and the bound one. For each retained denominator $r$, two independent $X_i$ draws therefore disagree modulo $r$ with probability at most $r^2(100\log n/n)/8$. This follows from the same chord bound. A union bound over at most $B$ centers gives disagreement modulo $g$ at most

$$
 \epsilon=13B^3\log n/n.
$$

Consequently at least $1-\epsilon$ of the law of $X_i$ lies in one residue modulo $g$, since the greatest residue mass dominates the sum of squared residue masses. The same $g$ works simultaneously for every factor, including when the number of summands grows. No union bound over the factors is needed.

Condition $X_i$ to lie in its heaviest such residue of mass $p\ge1-\epsilon$. After translating and dividing by $g$ the conditional law is integral, with largest atom at most $(1+1/h_i)/(2p)$ and collision probability at most $C_i/p^2$. Denote its random variable by $Y$. Then $s_i\ge p g^2\operatorname{Var}(Y)$.

Two elementary variance bounds suffice. For atom cap $A\in[1/2,1]$, the collision probability is at most $A^2+(1-A)^2$ by convexity. The difference of unequal integers has absolute value at least one, so $\operatorname{Var}(Y)\ge A(1-A)$. Applying this at the conditional cap gives the first term of $F_i$ up to relative error $O(\epsilon)$.

For a law of collision probability $C$, smooth by independent uniform noise on $[-1/2,1/2]$ and center. The resulting density $f$ has $\int f^2=C$ and variance $v=\operatorname{Var}(Y)+1/12$. By Cauchy–Schwarz, for $a>0$,

$$
 1-v/a^2\le\int f(x)(1-x^2/a^2)_+\,dx
 \le \sqrt{16 a C/15}.
$$

Put $a=\sqrt{5v}$ and square to get $v\ge9/(125C^2)$. Thus $s_i/g^2\ge 9p^5/(125 C_i^2)-p/12$. The relative error in replacing $p$ by one is $O(\epsilon)$ because $C_i\le5/9$ on every nontrivial summand. It follows that

$$
 s_i\ge (1-O(\epsilon))g^2 F_i.
$$

Summing over prime factors and applying the same argument to $X$ itself gives $s\ge(1-O(\epsilon))g^2 L_K$. Combining (3) and (4) proves (1), since $B^2(\log n)^{3/2}/\sqrt n=O((\log B)^{3/2}/B)$ on the stated range. In fact, one may maximize $L_K$ over sums of $F$ for any partition of the factors into nonempty connected sums, by applying the same argument to each group. All prime factors of a unit are units by multiplicativity and the monomial normalization, as in the starting paper.

## A rank threshold from a cyclic graph

There is also a bound in terms of the actual occupied rows, with **no** residue condition on their multiplicities. Select any nonempty collection $I$ of factors of $K$, or use $K$ alone. Write $G_I$ for the gcd of all within-factor occupied row differences in this collection, $H=\max_{i\in I}h_i$, $g_0=\gcd(d,G_I)$ and $m=d/g_0$. Then

$$
 \boxed{\displaystyle
 R\le g_0\sum_{k=0}^{m-1}\exp\left(-\frac{2nk^2}{H m^2}\right)
 \le g_0+d\sqrt{\frac{\pi H}{8n}}.} \tag{5}
$$

In particular, taking $I=\{K\}$ gives $g_0=G_K$ since $d$ is an actual difference. There are exactly $G_K$ centers with $\phi=1$. Thus uniformly for $h_K=o(B^4)$ the formula is $y_n=(1+o(1))G_K^2/(4\pi s_K)$. A relative excess bounded away from zero over this prediction requires $h_K=\Omega(n G_K^2/d^2)$, in particular $\Omega(B^4 G_K^2)$. A single varying factor of rank $O(B^4)$ and bounded lattice step forces $y_n=O(1/s_K)$ irrespective of all other factors. This extends the fixed-prime control in Section 6 of the interval paper.

**Proof.** Use $1-x\le e^{-x}$ on the selected factors. For each $i$ let $S_i$ be its occupied row set and draw independent reference rows $x_i$ with their actual laws. Every occupied mass is at least $1/H$. Hence

$$
 \phi(u)^n
 \le \exp\left(-n\sum_{i\in I}(1-\phi_i(u))\right)
 \le \mathbb E_{x}\exp\left(
 -\frac{n}{H}\sum_{i\in I}\sum_{a\in S_i}
        (1-\cos(u(a-x_i)))\right),
$$

by convexity of the exponential, with $\phi_i=|\mathbb E e^{iuX_i}|^2$. For fixed references build a multigraph on $\mathbb Z/d$ by adding an undirected edge from $v$ to $v+a-x_i$ for every $v,i,a$, keeping multiplicities. Loops cost zero. The Fourier vectors diagonalize its Laplacian, with eigenvalues twice the inner sum over $i,a$ at $u_j$. Thus summation over $j$ gives the trace of the exponential of $-n/(2H)$ times the Laplacian.

The steps generate the subgroup of multiples of $g_0$ since differences from the chosen reference generate every within-factor difference. Each of the $g_0$ components has $m$ vertices and contains a spanning path. To see this, add the steps one by one starting with a single vertex. If a new step enlarges the current subgroup by index $l$, traverse copies of the previous path in the $l$ consecutive cosets along the new step, reversing traversal on alternating copies. This joins the copies by edges of that step.

Discard every edge outside the paths. This decreases the Laplacian as a quadratic form, hence decreases every ordered eigenvalue by the min-max principle. The path eigenvalues are $2-2\cos(\pi k/m)\ge4 k^2/m^2$ for $0\le k<m$, as is also seen by the eigenvectors $\cos(\pi k(v+1/2)/m)$ on $0\le v<m$. This proves the first bound for every reference choice. Bounding the positive-index sum by the Gaussian integral from zero proves the second.

## Why the residue correction matters

Take a formal six-generator block at bidegrees $(i,j)$ given in order by

$$
 (0,0),(6,3),(4,7),(3,0),(1,3),(7,7).
$$

This block is from `Detection_5/jones-trial-13/explore.md`. The two signs cancel in each row. There are increasing-row pairs with cohomological jumps one on $(1,5),(2,6),(4,3)$ and odd jumps at least three on $(1,6),(4,2),(5,3)$. Multiplying all $j$ by a positive integer preserves these facts.

Take one survivor at $(0,0)$, one block unchanged and $H=2^{\lfloor B/4\rfloor}$ blocks with rows multiplied by $d_0=\lfloor B/7\rfloor$. These formal data have Euler polynomial one, row span at most $B$ and support gcd one. The row variance is $(74/9+o(1))d_0^2$, from the variance of the uniform law on $0,3,7$. At $n=n_B$, the probability that any of the $2n$ draws comes from outside the scaled blocks is $O(n/H)$. Thus the return probability differs by $O(n/H)$ from that for the fixed uniform three-point law, since a common scaling preserves equality of sums. The fixed-law calculation or (3) gives

$$
 y_{n_B}\to 9/(296\pi)>0.
$$

Hence substituting the exact support gcd for $R$ in (3) can miss a factor of order $B^2$ in $y$, even with the separate pair tests and exact Euler cancellation. No realization by knots is asserted. In the other direction, for many roughly equally populated consecutive rows (1) supplies a quadratic saving in their count. This follows from $C_K=O(1/r)$ for $r$ such rows when they exhaust the law.

**The exponent four is sharp for these formal tests.** Let $H$ vary in the same block construction, retaining $h=6H+7$ and $d_0=\lfloor B/7\rfloor$. Take $d=3d_0$, a heavy distance. At the centers $u=2\pi k/d_0$ only the two exceptional residues $3,7$ differ from zero modulo $d_0$ for large $B$, each of mass $2/h$. Reducing $X$ to these representatives first gives

$$
 T(u)\le u^2\operatorname{Var}(X\bmod d_0)\le\frac{464\pi^2 k^2}{h d_0^2}.
$$

Thus every $1\le k\le (d_0/100)\min(1,\sqrt{h/n})$ contributes at least $1/2$ to $R$ by $(1-T)^n\ge1-nT$. Combining with the zero center and (5) proves

$$
 R\asymp 1+d_0\min(1,\sqrt{h/n}).
$$

For example $H=\lceil 10000n_B/d_0^2\rceil$ has $h=\Theta(B^4)$ and $R\ge 2$ for large $B$, although $G_K=1$ in the formal model. The threshold in (5) therefore cannot be raised using only these formal hypotheses.

**Finite checks.** Run `python3 -IB positive_check.py` from this directory. Exact rational computations verified the variance bounds on 10,920 four-atom laws. On six formal examples at $B=350$ the two local quadratures of the return integral agreed to absolute tolerance $10^{-10}$ after scaling by $\sqrt n$. The predicted values from (3) agreed within relative tolerance $10^{-8}$, including cases with $R$ near $1$, $16.36$ and $50$. These checks use truncated integration as a diagnostic. The proofs above supply the tail control.

## Remaining obstruction

For any actual unit $L_K=O(c(K)^2)$, since the unsmoothed variance inequalities above apply at $g=p=1$ and variances add. Also $L_K\ge2/9$. Thus (2) improves the weight uniformly but cannot by itself control how many prime directions occur. The missing estimate is a bound on the summed mass of **distinct types**. Even one formal prime at each sufficiently large cost, all with the same fixed row law and additive costs, permits arbitrarily large fixed lists of factors. Their multisets give arbitrarily high powers of the budget in (2) and in the visibility sum. Consequently the positivity and independent sum rules used here alone cannot give a polynomial bound. No restriction on realizable prime multiplicities has been proved here.
