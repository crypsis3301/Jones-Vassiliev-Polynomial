# Detecting the ball and core brackets on adequate companions

This is a follow-up to [the independent review](optimal-review.md) of [§§18–21](closures.tex) at the [project baseline](target.md). I checked the proposed unit test and obtained the core test below.

Let $P$ be a knot pattern admitting an annular diagram with at most $D$ crossings. Use the preferred longitude for satellites. Let $C$ have an adequate diagram of $c>D$ crossings with $s=s_A+s_B$ extreme state circles in total. Write $b=\operatorname{span}_t V_C$. Then

1. $V_{P(C)}=1$ if and only if $\mathcal B_P=\delta$.
2. If $b>D$, then $V_{P(C)}=V_C$ if and only if $\mathcal B_P=z$.

In particular both statements hold for every reduced alternating knot diagram with $c>D$, since then $b=c$. For an adequate diagram the additional criterion is $b=(c+s-2)/2$, or $c-g_T(D_C)$ in terms of the diagram's Turaev genus.

## Degree estimates

Use the normalization in [the review](optimal-review.md). In the Chebyshev basis write $\mathcal B_P=\sum_i p_i e_i$ and $E_i=e_i(C)$, so
$$
\delta V_{P(C)}=\sum_i p_iE_i,\qquad E_0=1,\qquad E_1=\delta V_C.
$$
The indices have one parity. There is one interval $[L,U]\subseteq[-6D-2,6D+2]$ of width at most $4D+4$ such that each $p_i$ is supported in $[L+2i,U-2i]$.

Set $h_j=\deg_A E_j$ and $\ell_j=-\min\operatorname{supp}E_j$. In the notation of [Kalfagianni, §2 and Theorem 3.2](https://arxiv.org/pdf/1601.03307#page=7), use $n=j+1$, $t=A^{-4}$ and $E_j=(-1)^jJ_C(n)$. For companion diagram writhe $w=c_+-c_-$ the adequate equalities become
$$
h_j=2c_-j^2+2(s_A-w)j,\qquad
\ell_j=2c_+j^2+2(s_B+w)j.
$$
Each polynomial is convex and vanishes at $0$. In particular $\operatorname{span}_A E_j=2cj^2+2sj$. At $j=1$ this gives $4+4b=2c+2s$. We also have $s\le c+2$ by the connected state cobordism and $s_A,s_B\ge2$ since both state graphs have at least one edge and no loops.

Both tests compare a nonzero evaluation with either $\delta$ or $E_1$. The reverse implications follow by evaluation. Let $j$ be the largest index with $p_j\ne0$.

## Indices at least three

For $j\ge3$ choose the direction of the exponent axis for which the top degree at $j$ is the larger of $h_j,\ell_j$. Denote the degrees in that same direction by $H_i$ for all $i$. The support bounds still hold, reflecting $[L,U]$ if necessary. Then
$$
H_j\ge cj^2+sj,\qquad H_i\le(i/j)H_j\quad (0\le i\le j)
$$
by convexity. Every lower index in the pattern satisfies $i\le j-2$, hence
$$
H_j-H_i\ge 2(cj+s)>4D+4.
$$
The top of $p_j E_j$ survives since the coefficients all lie in an interval of width at most $4D+4$. Its degree is at least $H_j-6D-2+2j>2$, excluding $\delta$. It also exceeds $H_1$, since
$$
H_j-H_1\ge(j-1)(cj+s)\ge6c+2s>6D+2-2j.
$$
This excludes $E_1$ even without the extra bound on $b$.

## Index two

By parity the only possible lower term is $p_0$. For the unit comparison one would have $p_2E_2=\delta-p_0$. The left side has span at least $8c+4s$. The right side, if nonzero, has span at most $6D+4$. Indeed the endpoints both coming from $p_0$ give at most $4D+4$, both coming from $\delta$ give $4$, and a mixed pair gives at most $6D+4$. This is impossible.

For the core comparison assume $b>D$. Then $4D+4<2c+2s$, so $6D+2<3c+3s-4$. In $p_2E_2=E_1-p_0$ the right side, if nonzero, has span at most
$$
\max\{2c+2s,\ 4D+4,\ 6D+2+\max(h_1,\ell_1)\}.
$$
This bound also holds when $p_0=0$. The degree formulas give $\max(h_1,\ell_1)\le4c+2(s-2)$. Thus the mixed bound is strictly less than $7c+5s-8<8c+4s$, using $s\le c+2$. The first two entries are also smaller than $8c+4s$, again impossible. For alternating diagrams alone there is a shorter comparison. The entire support of $E_1-p_0$ lies in $[-6c-2,6c+2]$ of width $12c+4$, whereas $E_2$ has span $12c+8$.

## Indices zero and one

For $j=1$, only $p_1E_1$ occurs. Its span is at least $2c+2s>4$, excluding $\delta$. Equality to $E_1$ forces $p_1=1$ since the Laurent ring is a domain. For $j=0$, the entire bracket is $p_0$. Equality to $\delta$ gives exactly the ball bracket, and $E_1$ has span $4+4b>4D+4$ under the extra hypothesis, excluding the core comparison. This finishes both proofs.

## Boundary of the result

For a fixed $C,D$ the existence of a scalar-bracket counterexample to the core comparison is equivalent to the existence of a knot with at most $D$ crossings sharing $V_C$. Indeed a scalar bracket evaluates identically on the unknot companion, and capping the annular diagram gives $P(U)$ with at most $D$ crossings. Conversely any such knot tied in a ball gives a scalar bracket distinct from $z$. I have not eliminated this possibility or the index-two case for general adequate companions with $b\le D<c$. These bracket tests imply no isotopy classification of patterns.
