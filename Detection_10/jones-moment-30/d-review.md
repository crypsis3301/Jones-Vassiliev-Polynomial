# Independent powers in Theorem 7

## Theorem 9 on finite type agreement

The proof on page 17 of revision `01e58bd2de7a` passes for the
family $Q$ and the comparison $C_N$. Paper X Theorem 3 allows a
fixed budget with $D>m$ and hence a determinant-one $H$ of positive
span agreeing with $U$ after every common pattern. With one twist
vector fixed, Section 13 still gives $\gg p^{R_d}$ values. Pigeonholing
their totals costs at most one power of $p$, so $R_d-1>a$ suffices.
Setting all powers to zero gives bounded log measure by the fixed
coefficient mass bound on $[3]J_3$ and $\mathfrak m([3])=0$.
Replacing copies individually uses only compositions of preferred
patterns, giving the claimed agreement. Say “the knots $Q$ and $C_N$”
to avoid including $H$ itself in “all knots in the display.”

## Review of the revised manuscript

I checked §§12–15 directly at SHA-256
`b7ccc5c26f37a36dbea73bd4d77aa41ec14c4798c7899444eebe71b42196343e`.
**Theorem 7 and Corollary 8 pass.** These replace the earlier
Theorem 7 reviewed in [the original report](final-review.md).
The exact rank proof below agrees with the revised text. In particular
the upper estimate is for the prescribed parameter box, while the
lower estimate transfers to a minimum crossing budget at fixed depth.

The revised statement defines $r$ using **all** colors. This agrees
with odd-sequence rank. Once $L_j=M_j$ for unbounded odd $j$, fix
any $s$. Habiro congruences on each knot give $L_s-M_s$ divisible
by $X_j-X_s$ for arbitrarily large $j>s$. Unbounded span forces
equality. Every kernel used here is saturated because a rational
function of finite multiplicative order taking value one at one
is identically one. This justifies stabilization and the iterated
limit without a uniform estimate in depth.

The radius argument in §15 allows real limiting weights. For clarity,
a punctured interval of sufficiently small $u$ avoids all log moduli
of roots of the finitely many bases. The differences of limiting log
moduli are then real analytic in angle. Distinct derivatives at angle
zero as functions of $u$ ensure these differences are nonzero there
for small nonzero $u$, so angular ties are finite. This supplies the
almost everywhere dominance needed for Lemma 5.

Corollary 8 uses a possibly changed witness from Note 15 Theorem 5
with $J_3\ne1$. Its singleton list has $r=1$ and the constant path
forces $R_d\ge1$ for every $d$. Eventually $R_d=d-C$ with $C\ge0$
since there are only $d$ power coordinates. The upper parameter
bound can be chosen proportional to $N$ at each fixed depth,
preserving a linear log measure and the indicated exponents. The
same proof gives $(1+r)d-C$ for any positive number $r$ of
independent units. It does not establish that such units exist.

## Earlier single-witness proposal

**Verdict.** The proposed strengthening of [Theorem 7](third-color.tex)
works. For the witness $K$ supplied by Note 15, put
$f_j(A)=J_j(K;A^{-4})$, so $V_K=1$ and $f_3\ne1$. Let $m\ge1$ be
least with $f_{2m+3}\ne f_3$. Otherwise the divisors $X_j-X_1$ for
arbitrarily large odd $j$ would all divide the fixed nonzero $J_3-1$.
The proposed exponent is
$$
d+\max\{1,d-\max(m-2,0)\}.
$$

One may even replace $m$ by the least path length $h$ from index 2
to an index $r$ with $f_{r+1}\ne f_3$. Lemma 4 gives $h\le m$.
For $m\ge2$ the nonzero $2\to6$ entry of the second parallel followed
by increments of two gives $h\le m-1$. Thus $m\le3$ suffices for
exponent $2d$. The proof below works with either a shortest path or
the original path of $m$ successive increments.

Set $Q_{d+1}=U$ and $Q_i=P_{l_i}(K^{\# k_i}\# Q_{i+1})$ in reverse
order. Every companion is nontrivial, every output prime,
$V_{Q_1}=W^d$, and the diagram cost is $O_{K,d}(s)$ for
$s\le k_i\le2s$ and $l_i=O_{K,d}(s)$. Reduced multiplicativity
at each intermediate index gives the path summand of $[3]J_3(Q_1)$
$$
g_\pi A^{v_\pi\cdot l}\prod_{i=1}^d f_{r_i+1}^{k_i}.
$$
The unshifted exponent ranges divided by $s$ are uniformly bounded.
Choose $l/s$ in a small closed box with interior about a sufficiently
large positive generic vector. The finitely many path bands are
disjoint across all allowed parameters.

On a subsequence with $(k/s,l/s)\to(a,w)$ the radial limit for each
path is $(v_\pi\cdot w)u+\sum_i a_i\log|f_{r_i+1}(e^{u+i\theta})|$.
At angle zero its derivative at $u=0$ is $v_\pi\cdot w$, distinct
across paths. Thus sufficiently small nonzero shifts in log radius give
unique dominance almost everywhere. Lemma 5 applies since the exponent
range and log mass are $O_{K,d}(s)$. Returning to $u=0$, the constant
path bounds the limiting normalized mean below by
$(\sum a_i)\mathfrak m(J_3(K))>0$. Compactness gives the uniform bound.

For equal polynomials compare the same band and cancel $g_\pi$
**before** differentiating, since it may vanish at one. Each remaining
factor $f_j$ has value one and derivative zero there, so the derivative
extracts $v_\pi\cdot l$. A sole rise $2\to4$ at $i$ gives $16l_i$.
The constant path recovers $T=\sum k_i$ by span. For $h\le t\le d$
place the shortest path in positions $t-h+1,\ldots,t$, using diagonal
entries elsewhere. All indices before reaching $r$ have color $f_3$.
After removing the shift the product is
$$
f_3^T(f_{r+1}/f_3)^{\sum_{i=t}^d k_i}.
$$
The rational quotient is nonconstant since it differs from one and
takes value one there. Its powers are distinct, so all these tails
are recovered. If $h=1$ vary all $d$ powers. For $2\le h\le d$
vary $k_1,k_h,\ldots,k_d$, fixing the rest. For $d<h$ vary only
$k_1$. With the $d$ twists this gives the displayed exponent with
$h$ in place of $m$. Taking $s$ a small fixed multiple of $N$ gives
the claimed count and positive linear log measure for all large $N$.
The hypothesis about the existence of a unit with a nontrivial color
remains essential to this argument.

## Several independent units

Suppose the odd-color sequences of ordinary units generate a group of
multiplicative rank at least $r\ge1$. Choose $r$ independent sequences
from units $K_a$, including one with $J_3(K_a)\ne1$. Indeed positive
rank implies that some unit has a nontrivial color, so Note 15
Theorem 5 supplies the latter unit. Its sequence has infinite order,
and extending it to an independent set of size $r$ uses ordinary
linear algebra after tensoring with $\mathbb Q$. All functions here
are normalized to one at one, excluding nontrivial torsion.
Write $f_{a,j}=J_j(K_a;A^{-4})$.

For odd $j\ge5$ define the homomorphism
$$
R_j(n)=\prod_{a=1}^r (f_{a,j}/f_{a,j-2})^{n_a},
\qquad n\in\mathbb Z^r.
$$
Let $\rho_t$ be the rank of the joint map $(R_5,\ldots,R_{2t+3})$.
Then $\rho_t=r$ for all $t$ beyond a fixed threshold $M$, including
$t=M$. In fact any vector in the common kernel gives a product of
colors constant across all odd $j\ge3$ by telescoping. Separate
positive and negative powers as $G_j/H_j=G_3/H_3$. Since both $G_j$
and $H_j$ are congruent to one modulo $X_j-X_1$, cross multiplication
gives $X_j-X_1\mid H_3-G_3$ for unbounded $j$. Thus $G_3=H_3$,
contradicting independence unless the vector is zero. The same holds
for rational kernel vectors by clearing denominators. Nested subspaces
of $\mathbb Q^r$ with zero intersection reach zero at a finite stage.

Replace the summand at layer $i$ by the connected sum of
$K_a^{\# k_{i,a}}$ over $a$, with all powers in $[s,2s]$.
The band, derivative and compactness arguments above apply verbatim
with $\prod_{i,a}f_{a,r_i+1}^{k_{i,a}}$ in each term. In particular
the constant path gives a positive uniform lower bound on the
normalized mean since every individual logarithmic measure is
nonnegative and one dimension-three measure is positive.

After cancelling path coefficients and shifts we can read every
$R_j(k_t)$ with $j\le2t+3$. Reach index $j-3$ by time $t-1$, padding
the front by diagonal steps. Compare two paths, one rising to $j-1$
at $t$, the other staying at $j-3$ at $t$ and rising at $t+1$.
Keep both paths at $j-1$ thereafter. For $t=d$ simply end the paths
at the two different indices, cancelling their respective known
terminal quantum dimensions as part of $g_\pi$. Lemma 4 guarantees
every required rise. The two lists of indices differ only at $t$,
so their quotient reads exactly $R_j(k_t)$, with no induction.

At each $t$ vary $\rho_t$ independent coordinate columns of the joint
map, fixing the other coordinates. Combined with the twists this gives
exponent
$$
d+\sum_{t=1}^d \rho_t\ \ge\ d+r(d-M+1)\qquad(d\ge M).
$$
In particular every coordinate of $k_d$ can vary for $d\ge M$.
If desired, at layer 1 enlarge the selected columns to an independent
set for the joint map $(R_5,\,n\mapsto\prod_a f_{a,3}^{n_a})$.
Once all later powers are known, the constant path determines this
additional product for layer 1. This can improve the additive constant.
The rank hypothesis concerns actual units, and this argument gives
no unconditional positive lower bound for that rank.

## Exact count for a finite list of knots

The following argument also covers an arbitrary finite list of $q$
knots. For $n\in\mathbb Z^q$ let $B_j(n)=\prod_a f_{a,j}^{n_a}$.
Define $\Phi_d(k)$ to have entries $\prod_t B_{r_t+1}(k_t)$ for
all paths, one entry per path, and put $R_d=\operatorname{rank}\Phi_d$.
The rank of the full odd sequence map $n\mapsto (B_j(n))_{j\text{ odd}}$
is denoted by $r$.

For all power and twist parameters in $[0,N]$ the number of distinct
third colors is $\Theta(N^{d+R_d})$ at fixed $d$. The image of the
power box has $O(N^{R_d})$ elements by coordinates in a basis of the
finitely generated torsion-free image. There are $O(N^d)$ choices
of twists. Conversely vary a maximal independent set of power columns
in $[s,2s]$, freeze the others at $s$, and choose the twists in the
scaled box above. With $s$ a sufficiently small fixed fraction of $N$
the parameters and crossing cost fit the budget. Disjoint bands
recover the shifts by differentiation and then all of $\Phi_d(k)$.
The lower family is prime whenever at least one listed knot is nontrivial.
The upper bound concerns this parameter box.

There is also an exact formula for the rank. Write $\Lambda_t$ for
the kernel of the joint map of $B_{p+1}/B_3$ for all indices $p$
reachable at step $t$, and $\sigma_t=q-\operatorname{rank}\Lambda_t$.
For an edge $p\to p'$ at step $t$, delay it by one step in a second
path as above. This recovers $B_{p'+1}/B_{p+1}$ on $k_t$. The proof
also works for $t=d$ by stopping at the two endpoints. By padding
at the start, every earlier edge can be tested at step $t$. Telescoping
along a path recovers every endpoint ratio on $k_t$. These data
and the constant path $B_3(\sum k_t)$ determine all path values.
As $\Lambda_t$ decrease, $\sum_t\Lambda_t=\Lambda_1$. Thus for $d\ge1$
$$
R_d=\sum_{t=1}^d\sigma_t+\operatorname{rank}B_3(\Lambda_1).
$$
The divisibility argument above identifies the intersection of these
kernels with the full sequence kernel. Hence $\sigma_t=r$ eventually
and $R_d$ is eventually affine of slope $r$.

Finally $R_d>0$ suffices for a positive uniform linear log measure
in the lower construction, even for arbitrary knots. A zero limiting
integral would force every weighted path to have zero mean log modulus
and equal modulus to all others, by nonnegativity and continuity.
Every weight is positive. Thus each participating individual color
has measure one. The root calculation for dimension three implies
$H_{a,1}(1)\ge0$ for each knot. Compare the constant path to a sole
rise at $d$ by their quadratic terms at angle zero. This gives
$\sum_a \lim(k_{d,a}/s)H_{a,1}(1)=0$ on the selected subsequence,
so every $H_{a,1}(1)$ vanishes. The same root calculation forces
all participating colors to equal one, contrary to $R_d>0$.
