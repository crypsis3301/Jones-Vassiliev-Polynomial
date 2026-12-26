# Which Alexander modules can match Jones unity to every finite order?

[Proof with a fixed module](ALEXANDER.md) · [Local surgery check](SURGERY.md) · [Four-strand realization](FOUR.md)

Let $K,J$ be oriented classical knots. Write $s=q-1$, use the reduced Jones polynomial $V_U=1$, and set
$$
 a_2(K)=[z^2]\nabla_K(z),\qquad D_K=\Delta_K(-1)
$$
for the Conway coefficient and the **signed** value of the symmetric Alexander polynomial normalized by $\Delta_K(1)=1$. Thus $|D_K|$ is the ordinary determinant. The integral Alexander module is the first homology of the infinite cyclic cover with its deck action. Both displayed numbers are determined by that module. To match through order $N$ means that the difference belongs to $s^{N+1}\mathbb Z[q^{\pm1}]$.

## The interpolation theorem

For every $N\ge2$, the following are equivalent.

1. There is a knot $L$ with the integral Alexander module of $K$ whose Jones polynomial agrees with $V_J$ through order $N$.
2. One has
   $$
    a_2(K)=a_2(J),\qquad D_K\equiv D_J\pmod{2^{N+2}}.             \tag{1}
   $$

The realization can be taken in the form $K\mathbin{\#}D$ with $D$ smoothly doubly slice and with trivial Alexander module. It can also be taken hyperbolic, with any sufficiently large prescribed meridional rank, bridge number and braid index all equal. These are two separate choices. In either case there are infinitely many distinct full Jones polynomials, and $V_J$ itself may be excluded. If $K,J$ already agree through order $d-1$ for $3\le d\le N+1$, all finite-type invariants of degrees below $d$ can be kept equal to those of $K$.

### Proof

Put $P(q)=(q^2+q+1)(q^2+1)$. The standard Jones evaluations and the skein calculation in [the fixed-module proof](ALEXANDER.md) give
$$
 [s^2]V_K(1+s)=-3a_2(K),\qquad V_K(-1)=D_K .
$$
When two Jones polynomials agree through order 2, their difference is divisible by $s^3P$. Indeed the common value at a primitive cube root is 1. At $i$ both values are signs, and their difference is divisible by $(i-1)^3$ in $\mathbb Z[i]$, which excludes a nonzero difference of two signs.

If $L$ exists, its module gives $a_2(L)=a_2(K)$ and $D_L=D_K$. Agreement with $J$ forces the first equality in (1). The difference $V_L-V_J$ is divisible by $s^{N+1}P$. Evaluating at $-1$ yields the second assertion since $P(-1)=2$.

Conversely assume (1). The difference $V_J-V_K$ is divisible by $s^3P$. Define
$$
 c=\frac{D_J-D_K}{2(-2)^{N+1}}\in\mathbb Z .
$$
Then $V_J-V_K-c\,s^{N+1}P$ still has the factor $s^3P$ and vanishes at $-1$. It is therefore divisible by $s^3(q+1)P$ over the integral Laurent ring. If additional initial coefficients agree, $s^3$ may be replaced by $s^d$. Reducing modulo $s^{N+1}$ and applying [the realization theorem](ALEXANDER.md) gives the required $L$ with the asserted correcting summand. At $N=2$ the determinant condition already follows from equality of $a_2$.

The [single-graph correction](ALEXANDER.md#one-two-loop-graph-in-each-degree) in degree $N+1$ changes that next coefficient by either sign of 12 and preserves everything through degree $N$. Repetition gives infinitely many values. For the hyperbolic choice, take one realization and apply [the simultaneous test theorem](../v2/PROOF.md) to it with Taylor order $N$ at 1 and finite-type degree $N$. Its proof uses [Roberts–Venkatesh full monodromy](https://arxiv.org/pdf/1401.7379#page=11) and [variation in a generic Jones block](../v2/VARIATION.md). It preserves the full module and gives infinitely many distinct polynomials at each sufficiently large rank. This last part is the only use of those results here.

## Consequence for detection

Take $J=U$. For a fixed realizable integral Alexander module the following statements are equivalent.

* For **each** $N$ there is a nontrivial knot $L_N$ in the module with $V_{L_N}\equiv1\bmod(q-1)^{N+1}$.
* The module has $a_2=0$ and $D=1$.

Necessity follows from (1) for every $N$. Sufficiency follows by the same theorem, excluding the one full polynomial 1. The knots can even be taken hyperbolic. At a specified order $N\ge2$, condition (1) decides the question completely. If $a_2=0$ but $D\ne1$, the first impossible order is $v_2(D-1)-1$, where $v_2$ counts factors of two. If $a_2\ne0$ it is order 2.

Thus a proof of detection seeking an additional restriction on the Alexander module of an exact Jones unit must use more than the existence of arbitrarily accurate Taylor matches within that module. The distinction is between $\forall N\,\exists L_N$ and $\exists L\,\forall N$. No nontrivial knot with $V=1$ is exhibited here.

## Two concrete families

For $j\ge0$ take a knot with Conway polynomial $1+2^j z^4$. Then $D=1+2^{j+4}$. Its module allows matching unity through order $j+2$ and forbids order $j+3$. Every finite threshold from three onward occurs.

For the Conway polynomial $1+4z^4+z^6$ we have $D=1+64-64=1$. The polynomial is nonconstant. In its nonzero module, arbitrarily accurate Jones matches exist. No knot in this module is the unknot.

Here are explicit Seifert forms for these examples. For symmetric integer matrices $A,B$ of the same size take
$$
 S=\begin{pmatrix} A&I\\0&B\end{pmatrix}.
$$
Its skew part is the standard symplectic matrix. Such a form is realized by the usual disk with paired bands. After choosing the symplectic basis, full twists vary the diagonal entries independently and clasps between distinct bands vary the corresponding symmetric pairs. With $z=q^{1/2}-q^{-1/2}$ the determinant of $q^{1/2}S-q^{-1/2}S^T$ is $\det(I+z^2 AB)$, by a block determinant or a polynomial identity. For the first family use
$$
 A=\begin{pmatrix}0&1\\1&0\end{pmatrix},\qquad
 B=\begin{pmatrix}1&0\\0&-2^j\end{pmatrix}.
$$
For the second use
$$
 A=\begin{pmatrix}1&0&0\\0&0&1\\0&1&0\end{pmatrix},\qquad
 B=\begin{pmatrix}0&0&1\\0&1&0\\1&0&-4\end{pmatrix}.
$$
Direct expansion gives the two claimed polynomials.

## Run the decisions

From the project root, the first two commands check the finite threshold and unbounded example. The third tests the ideal condition directly on Taylor coefficients rather than on two known knot modules.

~~~sh
python3 -B -m math_explorer interpolate 0 17 0 1 3
python3 -B -m math_explorer interpolate 0 1 0 1 100
python3 -B -m math_explorer fixed-jets '[1,0,0,0,0]' '[1,0,0,12,30]'
~~~

The first two commands assume the supplied pairs arise from knots. The last assumes an actual reference knot jet. The ideal test decides existence, without constructing a diagram for the graph surgeries.
