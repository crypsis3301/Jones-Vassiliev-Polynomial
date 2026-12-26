# Correcting any fixed number of Jones coefficients

This is a local argument for [Round 24](target.md), based on the supplied Papers I–V through Round 23 and the sibling revision 9886e084. It concerns one step toward prime population comparisons. It does not settle detection.

Fix $k\ge2$ and a finite list $S$ as in [IV, Section 1](../jones-moment-22/ordered-products.tex). Call an oriented knot admissible if $|V_K(-1)|=1$ and $V_K(a)=1$ for every test $a\in S$, where the tests are complex roots of unity or units of finite commutative rings with identity. Include the unknot and allow composites. Put
$$
  J_j(K)=j![h^j]\log V_K(e^h),\quad
  J(K)=(J_2(K),\ldots,J_k(K)),\qquad
  B(v)=\max_{2\le j\le k}|v_j|^{1/j}.
$$

**Claim.** The image $G$ of admissible knots under $J$ is a finite-index subgroup of $\mathbb Z^{k-1}$. Every $v\in G$ is realized by an admissible knot at crossing cost at most $C_{S,k} B(v)$. Conversely every realization, even without the tests, costs at least $c_k B(v)$ for some $c_k>0$.

In particular, if a list of knots has admissible connected sum, total crossing cost $N$ and maximum individual cost $m$, one can append an admissible knot of cost $O_{S,k}(\sqrt{Nm})$ to bring the product of the Jones polynomials to $1\bmod (t-1)^{k+1}$. For a fixed finite alphabet this costs $O(\sqrt L)$ in word length $L$. The estimate is sublinear in $N$ whenever $m=o(N)$.

## Uniform coefficient bounds

By [I, proof of the determinant-one evaluation](../prime-jones-distribution/prime-jones-distribution.tex), $V_K(1)=1$ and $V'_K(1)=0$. Thus the logarithm starts in degree at least two. All $J_j$ are integers since the derivatives at zero of $f(h)=V_K(e^h)$ are integers and one can compare successive derivatives in $f'=f(\log f)'$ with $f(0)=1$. They are additive under connected sum. Vanishing through order $k$ is equivalent to the stated Laurent divisibility by formal change of parameter, since $e^h-1$ has linear coefficient one and the coefficients in the expansion at $t=1$ are integral.

For links with at most $r$ components drawn with at most $q$ crossings,
$$
       |[h^j]V_L(e^h)|\le C_{j,r}(1+q)^j .
$$
For $j=0$ this follows by crossing changes to the unlink. For $j>0$, change at most $q$ crossings to reach an unlink by descending order, traversing the components in sequence. The skein relation
$$
       e^{-h}V_+-e^h V_-=(e^{h/2}-e^{-h/2}) V_0
$$
expresses the difference $V_+-V_-$ as $(e^{2h}-1)V_-+e^h(e^{h/2}-e^{-h/2})V_0$. Its degree $j$ coefficient is $O_{j,r}((1+q)^{j-1})$ by induction for all $r$, since the smoothed link has at most $r+1$ components. Sum the differences and use the bounded coefficients of the unlink. Taking the formal logarithm for knots gives
$$
                  |J_j(K)|\le C_j c(K)^j, \tag{1}
$$
including the crossing-free case. This proves the lower cost estimate.

## A three-strand calculation with all the tests

Use the bracket and writhe conventions of [I, Section 5](../prime-jones-distribution/prime-jones-distribution.tex). In the Temperley–Lieb diagram algebra write $t=A^{-4}$, $\delta=-A^2-A^{-2}$ and $e_i$ for the cup-cap. A positive generator on parallel oriented strands has normalized operator
$$
 R_i=(-A^3)^{-1}(A\,1+A^{-1}e_i)=-A^{-2}1-A^{-4}e_i .
$$
Closing a product uses a single circle of value one and factor $\delta$ per additional circle. The resulting functional on braids gives the ordinary oriented Jones polynomial.

Write $E=e_1,F=e_2$ and let $Z=(R_1R_2)^3$ be the full twist. With $W=\delta(E+F)-EF-FE$ one has
$$
 Z=t^3 1+t^4(t-1)W,\qquad
 W^2=(\delta^2-1)W,\qquad
 (Z-t^3 1)(Z-t^6 1)=0 . \tag{2}
$$
Indeed, expanding the six factors, using $E^2=\delta E$, $F^2=\delta F$, $EFE=E$, $FEF=F$, gives coefficients
$A^{-12}$ for $1$, $A^{-14}-A^{-22}$ for each of $E,F$, and $A^{-16}-A^{-20}$ for each of $EF,FE$. Also $WE=(\delta^2-1)E$ and likewise for $F$. Use $\delta^2-1=t+1+t^{-1}$ for the last identity. These identities require no division.

Choose an even positive integer $M$ so that $Z^M=1$ simultaneously at $-1$ and the tests other than complex primitive cube roots. At a complex root of unity $t$ with $t^3\ne1$, the two roots in (2) are distinct roots of unity, and at $-1$ one has $Z^2=1$. At $t=1$ use (2) directly. For a finite ring $R$, work in the injective finite free extension $R[A]/(A^4-t^{-1})$. The diagram algebra on three strings is finite over this finite ring and $Z$ is invertible, so its order is finite. In particular this also covers any finite-ring analogue of the exceptional complex arguments.

At a complex primitive cube root choose $A$ with $\delta=1$ by switching $A$ to $iA$ if necessary. Then $A+A^{-1}=-A^3$. All closed states have weight one and the normalized positive and negative crossing expansions both sum to one. Thus every knot already passes the test. It follows that in any braid closure which is a knot, arbitrary products of conjugates of the full twist to powers divisible by $M$ may be inserted without changing the required evaluations, including the one at $-1$.

## Five strands produce both signs in every degree

Set $A=e^{-h/4}$. Products are in a free diagram module over $\mathbb Q[[h]]$ whose multiplication specializes at $h=0$ to that with loop value $-2$. At zero put $P_{i,i+1}=1+e_i$. These elements represent the simple transpositions of the symmetric group, since $R_i(0)=-P_{i,i+1}$ satisfies the braid relations and $P_{i,i+1}^2=1$. Write $P_\sigma$ for this representation and abbreviate $P_{(ab)}=P_{ab}$. Then
$$
        Z=1+h(6\,1-P_{12}-P_{13}-P_{23})+O(h^2)
$$
by (2) and $P_{13}=1+E+F+EF+FE$ at zero.

For each three-element subset $Q\subset\{1,\ldots,5\}$ conjugate the full twist braid on the first three strings by a fixed braid whose permutation carries those strings to $Q$. Denote the resulting pure braid by $Z_Q$, also using the same letter for its operator. The first derivative conjugates by the permutation at zero because the constant term is the identity. For a pair $p$ set $w_p(Q)=2$ if $|Q\cap p|\in\{0,2\}$ and $w_p(Q)=-1$ otherwise. Form, in any fixed order,
$$
           D_p=\prod_{|Q|=3} Z_Q^{M w_p(Q)} .
$$
The weights sum to $2$. Summing over triples containing a given pair $p'$ gives $6$ when $p'=p$, $2-1-1=0$ when the pairs meet once, and $-1-1+2=0$ when disjoint. Consequently
$$
             D_p^n=1+6Mn h(2\,1-P_p)+O(h^2) . \tag{3}
$$
These pure braids have length $O_S(n)$ for $n\ge1$.

Let $X=D_{12}^n$, $Y=D_{23}^n$, $T=D_{34}^n$, using pair subscripts. For group commutators $[A,B]_{\rm gr}=ABA^{-1}B^{-1}$ define
$$
   C_1=Y,\qquad C_{r+1}=[X,C_r]_{\rm gr},\qquad
   H_d=
   \begin{cases}
     C_d & d\text{ even},\\
     [T,C_{d-1}]_{\rm gr} & d\text{ odd}
   \end{cases}
      \qquad(d\ge2).
$$
If operators starting at $1$ have first corrections $h^a U,h^b V$ with $a,b\ge1$, their group commutator is $1+h^{a+b}(UV-VU)+O(h^{a+b+1})$. This follows by multiplying the difference of the two ordered products by the two inverses. The leading bracket uses only the specialized algebra at zero, even though multiplication varies with $h$.

Put $x=P_{12}$, $y=P_{23}$, $z=P_{34}$ and write $[u,v]=uv-vu$. Since $x^2=1$ one has $\operatorname{ad}_x^3=4\operatorname{ad}_x$. By (3),
$$
  H_d=1+(-6Mn)^d h^d
  \begin{cases}
       4^{(d-2)/2}[x,y] & d\text{ even},\\
       4^{(d-3)/2}[z,[x,y]] & d\text{ odd}
  \end{cases}
  +O(h^{d+1}). \tag{4}
$$

Close $H_d$ or $H_d^{-1}$ against $\beta=\sigma_1\sigma_2\sigma_3\sigma_4$. The closure of $\beta$ is an unknot by successive destabilizations. Both new closures are knots since $H_d$ is pure and $\pi=(12345)$ is a five-cycle. Both have $V(-1)=1$ and pass $S$. At $h=0$ the operator of $\beta$ is $P_\pi$. If $\ell(\sigma)$ counts cycles including fixed points, closing $P_\sigma$ at zero gives $2^{\ell(\sigma)-1}$. Indeed a braid lift has normalized operator $\operatorname{sgn}(\sigma)P_\sigma$ and closes to a link of value $(-2)^{\ell(\sigma)-1}$ at $1$. The signs cancel on five strands.

For a check, the closure values for $P_\pi$ times each indicated word are

| word | $xy$ | $yx$ | $zxy$ | $zyx$ | $xyz$ | $yxz$ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| value | 1 | 4 | 2 | 8 | 2 | 2 |

Thus the two bracket expressions in (4) close against $P_\pi$ to $-3$ and $-6$ respectively. The additional transposition $z$ is important in odd degree. For example $[x,[x,y]]=2(y-xyx)$ closes against $P_\pi$ to zero because each transposition splits the five-cycle in two.

Subtract the unmodified closure before taking the degree $d$ term. The difference begins in degree $d$, so the closure functional and $\beta$ may both be specialized to zero in this leading term. Inverting $H_d$ changes its sign. The result, with the signs labeled suitably, is
$$
 \log V_{K_{d,n}^{\pm}}(e^h)
       =\pm b_d n^d h^d+O(h^{d+1}),\qquad
 b_d=3\cdot 2^{d-2}(6M)^d,\qquad
 c(K_{d,n}^{\pm})\le C_{S,d}n . \tag{5}
$$
The cost follows by expanding the fixed-depth commutators and adding the four crossings of $\beta$. All coefficients above degree $d$ through degree $k$ satisfy the bounds $O_{S,k}(n^j)$ in degree $j$ by (1).

## From the leading terms to exact additive inverses

The set $G$ is initially an additive monoid. Put $a_d=d!b_d>0$. For each $d$ consider its projection to coordinates $2,\ldots,d$. Induct on $d$ starting with the empty projection. Given an element of this projection, say $u$, find $w$ in the projection canceling all its earlier coordinates by induction. Write $u+w=s e_d$, with $e_d$ the last coordinate vector. Both signs of $a_d e_d$ occur in this projection by (5) with $n=1$. Therefore
$$
              w+(a_d-1)(u+w)-s a_d e_d
$$
belongs to the projection and equals $-u$. This proves the group assertion. Taking one positive vector from (5) per degree at $n=1$ gives a triangular lattice of index $\prod_{d=2}^k a_d$, so $G$ has finite index as well.

To bound the cost, take $v\in G$ nonzero and set $B=B(v)\ge1$. Work in increasing order $d$, starting with residual $v$ and subtracting jets of admissible knots. At the start of stage $d$ the residual has zero earlier coordinates and each coordinate $j\ge d$ is $O_{S,k}(B^j)$. Among elements of $G$ with earlier coordinates zero, preselect a realizing knot for each attainable residue of coordinate $d$ modulo $a_d$. There are only finitely many choices to make. Subtract the matching jet at bounded cost. The remaining coordinate is $a_d q$ with $|q|=O_{S,k}(B^d)$.

Expand $|q|=\sum_r u_r (2^d)^r$, $0\le u_r<2^d$. Use $u_r$ copies of (5) at $n=2^r$ with the sign of $q$. This clears coordinate $d$ exactly. The cost is $O_{S,k}(\sum_r u_r 2^r)=O_{S,k}(|q|^{1/d})$ by the geometric sum through the last nonzero digit, with zero cost if $q=0$. The total change in any higher coordinate $j$ is $O_{S,k}(B^j)$ by (1), since sums of $j$th powers of costs are bounded by the $j$th power of their sum. This proves the induction. Join the selected diagrams. The cost is $O_{S,k}(B)$ and the jet is $v$. For $v=0$ use the unknot.

Finally for a word as in the claim, (1) gives
$$
 \left|\sum_i J_j(K_i)\right|\le C_j m^{j-1}N,\qquad
 (m^{j-1}N)^{1/j}\le\sqrt{mN}\quad(j\ge2,\ m\le N).
$$
Realize the negative of its jet, which belongs to $G$ by admissibility of the product and the group argument.

## Use with prime letters and limits of the claim

If prime letters are needed, decompose the correcting knot only. By [Lackenby’s Theorem 1.1](https://arxiv.org/pdf/0805.4706), their total minimum crossing cost is at most $152$ times that of the correction. All factors have determinant one. The $S$ evaluations have product one, though individual factors need not pass $S$. The input of [IV's ordered construction](../jones-moment-22/ordered-products.tex) permits this. For a fixed original word length, appending a chosen correction as a suffix preserves distinctness of the input words.

This argument controls the product before prime closure. IV's ordinary marker only guarantees preservation at the finite tests and the determinant. To use the jet estimate for prime populations requires separate control of the final replacement through order $k$. The constants above are for fixed $S,k$ and the finite choice of residual representatives is existential. No implication from finite order vanishing to a Jones unit is used or obtained.

The checks here are a self-review. Direct Laurent multiplication on the five three-string basis elements gives the displayed coefficients in (2). Counting cycles for the six products with the five-cycle gives the table and checks both parities independently of any large degree computation.
