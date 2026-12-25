# Exact Jones cancellation and Bar–Natan intervals

I started from the supplied target at 1cef0bf in the sibling checkout and the target file alone. For every classical oriented knot with normalized Jones polynomial identically one, the desired conclusion is a uniform sublinear bound on the logarithm of the reduced mod-two Khovanov rank in terms of crossing number. Even such a bound along the powers of one knot forces its rank to be one by multiplicativity. The actual torsion multiplicity is half the excess rank over one.

## Independent approach recorded before archive comparison

Use the reduced Bar–Natan complex in a variable of quantum degree minus two. In half quantum grading a torsion bar has endpoints $(i,j)$ and $(i+1,j+k)$ with $k>0$. The signed interval sum obtained from the Euler characteristic by dividing by $1-z$ equals the string from zero to the free shift. This controls a net flow. A pair of identical bars shifted by one homological unit has zero net flow and still contributes four to rank. Tensor powers of this example still obey the Jones condition. Thus I will keep track of actual endpoint capacities from a finite model for the complex. In particular every positive quantum column and every negative quantum column has exactly equal total homologically even and odd endpoint demand, while the zero column has excess one. Two tests are to combine these capacities with the directed bar constraints, and to ask what can be learned from additional constraints on mod-two endpoint pairings, including vertical integral torsion. Any bound must allow for bars invisible to the Euler characteristic.

## What the baseline already gives

Detection drafts [17, Sections 2–3](../../Detection/17-mirror/JVP_mirror.tex) and [19, Sections 4–5](../../Detection/19-pairings/JVP_pairings.tex) already establish the graded tensor product rule, signed interval relations, prefix inequalities on the mirror double and bounds via endpoint capacities. I use the graded tensor product rule below. The paired-shift upper estimates and sharpness calculation are the additions here. The [five-row completion](../../Detection_5/jones-widths.tex) allows a test with a separate equal-variable complex. The length bound in [cuts, Theorem 1](../jones-moment-04/cuts.tex) applies throughout but will not be needed. I do not claim priority outside this project.

## Uniform upper bound on the unpaired part

Let $K$ be any oriented classical knot with $V_K=1$. Use the reduced Bar–Natan normal form over $\mathbb F_2[H]$ with $H$ of degree $(0,-1)$ in cohomological and half-quantum coordinates $(i,j)$. It has one free term at $(0,f)$ and bars
$$
I(i,j,b)\colon (i,j)\xrightarrow{H^b}(i+1,j+b),\qquad b>0.
$$
At $H=0$ its basis indices are the endpoints and free term. Let $m_b$ count length-$b$ bars and $h=1+2\sum_b m_b$ be the total reduced Khovanov rank. For $t\ge0$, keep just the free term and endpoints of bars longer than $t$. Write $F_t$ for this multiset, $h_t$ for its size and $V_t(z)$ for its signed Euler polynomial with signs $(-1)^i$. In particular $V_0=1$. Write $K_n=K^{\# n}$.

A pair of bars must have the same length and the same starting $j$. Require the absolute difference of the starting $i$ values to lie in a prescribed set $S$ of positive odd integers. Let $U_n(S)$ be the smallest number of bars of $K_n$ left outside disjoint such pairs. Count individual bars with multiplicity. Let $e_t(S)$ be the corresponding smallest number of *indices* left unmatched in $F_t$, requiring equal quantum degree and cohomological difference in $S$, with no length restriction on indices. All pairings are of direct summands or basis indices in a normal form. No natural cobordism or further differential is asserted.

For every $n\ge1$ and every $S$ one has
$$
 U_n(S)\le \sum_{b\ge1}m_b\sum_{k=0}^{n-1}e_b(S)^k e_{b-1}(S)^{n-1-k}. \tag{1}
$$
In fact this inequality holds without any Jones assumption.

To prove it, split the tensor product of $n$ reduced normal forms using the first occurrence of a bar of minimum length $b$. Factors to its left are free or have lengths strictly greater than $b$. Those to its right are free or have lengths at least $b$. The all-free choice gives no bars. A distinguished length-$b$ bar tensored with any length-$a$ bar for $a\ge b$ gives two length-$b$ bars shifted by the two endpoint bidegrees of the latter bar. Indeed, for generators $x,y$ and $u,v$ in source-target order, replace $yu$ by $yu+H^{a-b}xv$. The two resulting differentials have coefficient $H^b$. A free factor simply shifts by its sole index. The connected-sum identification is the reduced marked-arc tensor product of draft 17.

Thus with $k$ factors to the left each distinguished bar yields a family indexed by
$$
 F_b^k\times F_{b-1}^{n-1-k}.
$$
The start degrees add. Match the first coordinate belonging to one of the chosen disjoint index pairs, leaving all others unchanged. This involution pairs bars in the required manner. The unpaired words have all coordinates unpaired, proving (1). Without the restriction to unpaired coordinates the count is exactly
$$
 \sum_b m_b\sum_{k=0}^{n-1}h_b^k h_{b-1}^{n-1-k}=(h^n-1)/2.
$$

### All shifts bounded by the crossing number of the original knot

Take $S$ to consist of all positive odd numbers at most $c=c(K)$. Cohomological span is at most $c$ by the cube grading. Thus at each cutoff one can match all but the signed imbalance in every quantum degree, giving
$$
 e_t(S)=\|V_t\|_1\le \min(h_t,1+h-h_t)\le (h+1)/2.
$$
Here $\|\cdot\|_1$ sums the absolute values of Laurent coefficients. The second bound in the minimum uses **exact Jones unity**. The deleted indices have signed polynomial $1-V_t$ and number $h-h_t$. Consequently
$$
 \boxed{\displaystyle U_n(S)\le \frac{n(h-1)}2\left(\frac{h+1}2\right)^{n-1}.} \tag{2}
$$
For $h>1$ at most the fraction $n(2/3)^{n-1}$ of all bars escapes this pairing. The displacement bound is $c(K)$ independently of $n$. For a general knot the same proof uses $\|V_K\|_1$ in place of $1$ in the bound on $e_t$. A signed value at $-1$ alone does not control the sum of absolute values.

### A single allowed shift

Suppose $h>1$, put $D=\lceil c/2\rceil$, and take $A=(h-1)/(D+1)$. There exists **one** positive odd $d\le c$, independent of $n$, such that
$$
 \boxed{\displaystyle U_n(\{d\})\le \frac{n(h-1)}2 (h-A)^{n-1}.} \tag{3}
$$
Indeed, take one full matching of $F_0$ leaving a single index by $V_0=1$. Group its pairs by displacement, with counts $M_d$, so $2\sum_d M_d=h-1$. At cutoff $t$, write $x_t=h-h_t$ and $l_d(t)$ for the number of original pairs of displacement $d$ that have lost at least one endpoint. The counts are nondecreasing, $\sum_d l_d(t)\le x_t$, and
$$
 h-e_t(\{d\})\ge x_t+2(M_d-l_d(t)).
$$
If every $d$ failed to have the right side at least $A$ for all $t$, choose a witnessing $t_d$ with right side less than $A$ for each of the $D$ shifts. For $T=\max_d t_d$ we have $x_T<A$ and $\sum_d l_d(t_d)\le x_T$. Summing the strict inequalities gives
$$
 h-1<DA+2x_T-\sum_d x_{t_d}\le DA+x_T<(D+1)A=h-1.
$$
This proves the uniform bound on one choice of $e_t$, hence (3). The resulting fraction is at most $n\exp(-(n-1)(1-1/h)/(D+1))$.

## The exact exponential rate with unrestricted odd displacement

Put $U_n=U_n(\{1,3,5,\ldots\})$ and
$$
 \rho=\max_{t\ge0}\max_{|z|=1}|V_t(z)|\le (h+1)/2.
$$
For every $b$ define $A_{n,b}(z)$ as the signed polynomial of the starting indices of length-$b$ bars on $K_n$. Then
$$
 U_n=\sum_b \|A_{n,b}\|_1,\qquad
 (1-z^b)A_{n,b}=V_{b-1}^n-V_b^n. \tag{4}
$$
The first identity pairs every positive occurrence with a negative occurrence at the same start row and length wherever possible. The second follows from cutoff multiplicativity, or from the same partition as for (1).

If $\rho>1$, then $\lim_n U_n^{1/n}=\rho$. Indeed, telescoping (4) from $V_0=1$ yields $2U_n\ge\rho^n-1$. Conversely
$$
 A_{n,b}=A_{1,b}\sum_{k=0}^{n-1}V_b^k V_{b-1}^{n-1-k}.
$$
Each product has support in an interval of at most $1+(n-1)J$ integer points for $J$ the span of occupied quantum degrees of $K$. Cauchy–Schwarz and Parseval bound its coefficient norm by $\sqrt{1+(n-1)J}\,\rho^{n-1}$. Summing gives the required upper exponential rate. This extends draft 17's dichotomy for signed excesses on mirror doubles to an exact rate for the counts left after pairing on powers of the original knot.

If $\rho=1$, Parseval and $V_t(1)=1$ force $V_t=z^{s_t}$ for each $t$. In this case
$$
 U_n=n\sum_{b\ge1}\frac{|s_b-s_{b-1}|}{b}.
$$
In fact (4) at $n=1$ implies $b\mid s_b-s_{b-1}$ by reduction modulo $1-z^b$, and (4) is a geometric sum for every $n$. The formula allows zero.

## Formal sharpness with the separate Floer comparison

Take the following four bars as an eight-vertex block, with no free term in this block.
$$
 (i,j,b)=(-1,0,1),\ (6,3,1),\ (2,0,3),\ (3,1,3).
$$
It contributes zero to the full Euler polynomial and $(1-z)(1-z^3)$ to each of the cutoffs $t=1,2$. One free term at $(0,0)$ and $p$ copies of this block give $h=1+8p$ and $V_1(-1)=1+4p=(h+1)/2$. By (4) the exponential base of (2) cannot be lowered on this formal example, even with unrestricted displacements.

Each block also admits a separate equal-variable transfer consisting entirely of unit pivots. In coordinates $(i,j)$ take
$$
 (-1,0)\to(4,4),\quad (2,0)\to(7,4),\quad
 (0,1)\to(3,3),\quad (3,1)\to(6,3).
$$
These use precisely the eight endpoints. The jumps are $(5,4)$ and $(3,2)$, so $1+\Delta j-\Delta i=0$, as required for constant entries. They are disjoint and square to zero. Thus the block can instead be appended to any fixed five-row completion from Detection_5, Theorem 6, with a genuine equal-variable Floer input as in that theorem. The equal-variable homotopy type remains unchanged. The normalized base $\rho/h$ tends to $1/2$ as more blocks are appended, regardless of the fixed completion. The row span stays four, and the added Bar–Natan lengths are at most three. The block is formal and has no asserted realization by a knot or by all saddle maps.

## Remaining issue

If $P_n(S)$ is the maximum number of disjoint pairs of bars, then
$$
 h^n=1+4P_n(S)+2U_n(S).
$$
For a nontrivial unit, (2) and (3) force $4P_n(S)/h^n\to1$ for the indicated sets of displacements. In particular even the estimate $\log(1+P_n(\{d\}))=o(n)$ for each fixed unit and each fixed odd shift at most its crossing number would settle detection. No upper bound of that order for paired bars follows here. The tensor construction explicitly accounts for their abundance. Bounded length, separate Euler data and the marked equal-variable formal restrictions permit these examples with arbitrarily many copies. This leaves the desired uniform $o(c)$ bound on $\log h$, including the proposed $O(\sqrt N\log(2+N))$, unresolved.

## Reproduction

Run `python3 -IB algebra_check.py` from this directory. The script tensors normal forms directly on 21 formal examples through four to seven powers. It tests the counts in (1) for each allowed single shift and for unrestricted displacement, the cutoff bounds in (2)–(3), telescoped signed identities at two points, the sharp block and the marked pivot bidegrees. These finite checks verify no knot realizations.
