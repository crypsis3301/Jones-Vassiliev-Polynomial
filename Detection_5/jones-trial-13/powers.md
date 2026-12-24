# Missing coefficients of powers in characteristic zero

Work over the complex numbers. Shift off the least exponent and compress exponents by their gcd. Write the resulting polynomial as $P(z)$ of degree $D>0$ with nonzero constant coefficient and exponent gcd one. Normalize its constant to one. Write $d$ for the number of distinct roots, all nonzero.

**Theorem.** Among indices from $0$ through $nD$ at most $O_P(n^{1-\epsilon})$ coefficients of $P(z)^n$ vanish, where $\epsilon=1/(1+d2^{d-2})$ for $d\ge2$. For $d=1$ none vanish.

## A short block with nonzero entries

For all sufficiently large $n$ the support contains $d$ consecutive integers, chosen independently of $n$. Indeed write $P-1=z^m U(z)$, $U(0)\ne0$. For each residue class modulo $m$, there is an $\ell$ in that class such that $[z^\ell]U^b$ does not vanish identically as a function of integers $b\ge0$. Otherwise projection by $m$th roots of unity annihilates the corresponding component of all powers, contradicting the Vandermonde determinant for $U(\zeta z)$ over $\mathbb C(z)$ as $\zeta$ ranges over those roots. These functions are distinct by the gcd condition, including when $m=1$. After removing $U(0)^b$ the coefficient is a polynomial in $b$, so for every sufficiently large $k$ in the class take $b=(k-\ell)/m$ to obtain a nonzero $[z^k](P-1)^b$. The binomial expansion of $[z^k]P^n$ in the independent basis $\binom nb$ is therefore nonzero as a polynomial in $n$. Choose $d$ consecutive such $k$ and avoid finitely many $n$.

## A recurrence over a rational function field

Fix such $n$, put $c_j=[z^j]P^n$ (zero outside), and write $a_1,\ldots,a_d$ for the distinct roots. Set $R=\prod_i(z-a_i)=\sum r_lz^l$ and $S=zRP'/P=\sum s_lz^l$. Both have degree at most $d$, with $s_0=0$. The logarithmic derivative gives
$$
 \sum_{l=0}^d (r_l(j-l)-ns_l)c_{j-l}=0.
$$
Define vectors over $\mathbb C(x)$ for integer $h$ by
$$
 v_h(i)=\sum_{k=0}^{nD}\frac{c_k a_i^{k-h}}{k-h-x}.
$$
They obey the same recurrence with $j=x+h$, replacing $c_{j-l}$ by $v_{h-l}$. Indeed rewrite $x+h-l=k-(k-h-x+l)$ in each summand. The polynomial part vanishes by $R(a_i)=0$ and grouping the fractions by $k+l$ gives zero by the coefficient recurrence.

The invertible semilinear shift $T$ sending $v_h$ to $v_{h+1}$ substitutes $x+1$ for $x$ then multiplies coordinate $i$ by $a_i^{-1}$. Every forward arithmetic progression of these vectors spans the whole space. Suppose a nonzero linear functional killed $v_{b+pm}$ for all $m\ge0$, $p>0$. Specialize $x$ to a generic nonintegral complex number $y$ keeping the functional nonzero, with coordinates $\alpha_i$. Group by the distinct values $\lambda=a_i^{-p}$. The resulting relation is
$$
 \sum_{\lambda}\lambda^m
 \sum_{i:a_i^{-p}=\lambda}\alpha_i\sum_k
 \frac{c_k a_i^{k-b}}{k-b-pm-y}=0 .
$$
Hence every rational multiplier of $\lambda^m$ is zero. Clear denominators and apply powers of the forward shift minus each other base to isolate each polynomial times its exponential. Taking residues at the distinct poles for $k$ gives $\sum_{i:a_i^{-p}=\lambda}\alpha_i a_i^{k-b}=0$ for every nonzero $c_k$. The consecutive block proves $\alpha_i=0$ by Vandermonde, a contradiction. In particular $v_0,\ldots,v_{d-1}$ are a basis since the recurrence generates all later vectors from them.

## Counting dependent offsets

A proper subspace $W$ of dimension $s\ge1$ contains at most $C_s H^{1-2^{1-s}}$ vectors indexed by a block of $H$ consecutive integers, counting indices. A line contains at most one, since otherwise it is invariant by a positive shift power and contains a spanning progression. If $W$ is visited, $W\cap T^{-p}W$ has dimension at most $s-1$ for every $p>0$, for the same reason. Each pair of visits at distance $p$ begins in this intersection. Thus for $m$ visits,
$$
 \binom m2\le H C_{s-1} H^{1-2^{2-s}} .
$$
This proves the claim by induction with constants independent of $n$.

Consider each offset pattern $0=h_1<\cdots<h_d<H$ whose vectors are independent over $\mathbb C(x)$. Express them in the basis using the forward recurrence. Their coordinate determinant is nonzero, and multiplying each coordinate row by $\prod_{i=d}^{H-1}r_0(x+i)$ clears denominators with degrees at most $H$ by induction on the index. Thus the determinant has at most $dH$ exceptional starting indices $j\ge0$. At every other such $j$ the actual coefficients $c_{j+h_i}$ cannot all be zero for $j+H-1\le nD$: that would force the $d$ initial coefficients to vanish, and the forward recurrence would contradict $c_{nD}\ne0$. The argument works whenever the last queried index is at most $nD$, irrespective of the rest of the block.

Over all patterns at most $O_d(H^d)$ starting positions are exceptional. Delete these positions from the zero set. In each block of $H$ consecutive positions the remaining zeros must index vectors in a proper subspace, since an independent $d$-tuple could be translated to its first index by the invertible semilinear shift and would force an exceptional start. For $d\ge2$ put $\delta=2^{2-d}$. The total zero count is $O_P(H^d+nH^{-\delta})$ for $d\le H\le n$. Taking $H$ of order $n^{1/(d+\delta)}$ proves the stated exponent. For one distinct root the binomial formula gives full support.

## Knot consequence

For a fixed classical knot let $b$ be the breadth of its ordinary Jones polynomial, $g$ the gcd of exponent differences when $b>0$, and $W,G$ the analogous quantities for the set of half-quantum degrees of reduced Khovanov homology over $\mathbb F_2$. For a nontrivial knot $W>0$ by reduced deformation and rank-one detection. The number of occupied half-quantum rows of its nth connected power is $(W/G)n+O_K(1)$ by the elementary sumset lemma. Indeed normalize the support to contain $0,L$ with gcd one. Each residue modulo $L$ has a fixed nonnegative sum representative. Add copies of $L$ and pad with zeros to reach all but bounded end intervals. Thus the fraction of occupied rows whose Euler coefficient is nonzero tends to
$$
 (b/g)/(W/G)
$$
when $b>0$, with power saving. If $b=0$ then $V=1$ and there is just one visible row at every power. A nontrivial Jones unit would have a vanishing fraction. A positive limit on every nontrivial knot remains equivalent to detection.
