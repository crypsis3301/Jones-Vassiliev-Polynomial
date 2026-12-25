# Explorer 21 — Independent opening

Goal. Prove finiteness of the nontrivial oriented prime classical knots in the three-sphere with ordinary normalized Jones polynomial identically 1. An infinite collection of such prime knots would be a counterexample.

Recorded before archive comparison. I first considered the following two consequences of exact equality.

* A cut across four strands of an invisible knot produces a two-dimensional Temperley–Lieb vector paired to a Laurent unit by the complementary tangle. Hence its two closure values generate the unit ideal. A complementary vector solving this condition is unique modulo the integral syzygy line. I will test whether this admits a global restriction on the Jones data of all cuts.
* Over the field of two elements, the reduced Bar-Natan complex of a knot gives one free generator and torsion pairs of bidegrees separated by (1,2r) for positive r. The combined signed contributions of the free generator and pairs must cancel away from Jones exponent zero. With the free generator in degree $f$, the pairs contribute $1-t^f$. I will look for additional integral or spectral-sequence constraints on these cancellations that use the whole equality.

These are research directions, not conclusions. I had no exposure to prior project arguments at this point.

## Result after comparison

I compared the two directions with the requested archive at revision `1cef0bf04425265b9c0c4023190469d831350e9f`. The unit ideal of cheaper closures was already treated in `Detection_5/jones-trial-11/global.md`. The second direction encounters the bar identities of `Detection/17-mirror/JVP_mirror.tex` and the compatible formal models of `Detection_5/jones-widths.tex`. I pursued the first direction further.

The result below is a **necessary condition at every four-ended cut of every Jones unit**. It gives an exact formula over the rationals for the least joint span needed on the other side of a cut, and an integral test. It uses the single actual gluing of the cut, without assuming any other unit filling. A counting consequence shows how much this can restrict an unknown word of rational twists even when the exterior varies. The original finiteness question remains unresolved.

### Four-ended cut conventions

Use the bracket with one circle worth one and extra circles worth $\delta=-A^2-A^{-2}$. Put $q=-A^{-4}$. Let $P,Q$ be the two planar matchings, in a basis $e_1=A^{-2}Q$, $e_2=P$. Normalize the inside column by an overall power of $A$ and a sign to give a column $V$ of polynomials in $q$ with minimum joint exponent zero. Here $V$ denotes the column, distinct from the knot polynomial $V_K$. Normalize the exterior row $C$ of closure brackets against $e_1,e_2$ likewise. The joint span is the largest exponent occurring in either entry minus the smallest.

These normalizations exist. Switching one smoothing changes the state weight exponent by two modulo four. If the matching stays fixed, the loop count changes by one, compensating this change. If the matching changes, the loop count stays fixed and the basis shift compensates. This follows by inspecting the two arcs reconnected at the switch. The pairing matrix entries $A^{-4}\delta,A^{-2},\delta$ also have one common residue of exponents modulo four. The equality $V_K=1$ makes the unnormalized bracket a signed monomial in $A$. Hence for $n=\deg V$, $d=\deg C$ we have
$$
                  CV=\pm q^k,\qquad 0\le k\le n+d .
$$
In particular $V$ is coprime over $\mathbb Q[q]$ because its entries have no simultaneous factor $q$. Changing one overall sign and rotating the row into a column gives $\det(X,V)=q^k$ with $X=(C_2,-C_1)^t$ up to sign. Every geometric exterior supplies such an $X$. The reverse geometric realization is not asserted.

### Exact minimum span over a field

The following argument works over any field. Suppose $n\ge1$ and let $V$ be any coprime column of joint support in $[0,n]$ with both endpoint coefficient vectors nonzero. Define $U$ by
$$
        U(0)=0,\quad \deg U\le n,\quad \det(U,V)=q^n.
$$
There is a unique such column. The linear determinant map from columns supported on $1,\ldots,n$ to polynomials supported on $1,\ldots,2n$ is injective. Indeed a kernel element is a polynomial multiple of $V$ by coprimality, hence a constant multiple by degree and zero by the lower endpoint. Dimensions agree.

At zero take $r_0=U_i/V_i$ expanded as a series in $q$ using any entry with $V_i(0)\ne0$. At infinity take $r_\infty=U_j/V_j$ expanded in $q^{-1}$ using an entry of degree $n$. Define a finite sequence by
$$
 s_a=[q^a]r_\infty-[q^a]r_0,\qquad 1-n\le a\le n-1 .
$$
The choices do not matter, by the determinant equation. Indeed $U-r_0 V$ vanishes to order at least $n$ at zero, and $U-r_\infty V$ has degree at most zero at infinity. These assertions also follow by solving for the other component of the column using $\det(U,V)=q^n$.

**Test.** For $0\le d<n$ and $0\le k\le n+d$ there is a polynomial column $X$ supported on $[0,d]$ with $\det(X,V)=q^k$ if and only if
$$
                  s_a=0\quad(d+1-k\le a\le n-1-k).
$$
If it exists, this $X$ is unique.

**Proof.** Over the Laurent ring all solutions are
$$
                X=q^{k-n}U+fV .
$$
Indeed the difference is parallel to $V$ and coprimality makes the scalar $f$ Laurent. At zero the discarded remainder $q^{k-n}(U-r_0 V)$ has order at least $k\ge0$. At infinity $q^{k-n}(U-r_\infty V)$ has degree at most $k-n\le d$. Thus regularity at zero prescribes $[q^j]f=-[q^{j+n-k}]r_0$ for all $j<0$, using a nonzero constant coordinate of $V$. The degree bound prescribes $[q^j]f=-[q^{j+n-k}]r_\infty$ for all $j>d-n$, using a degree-$n$ coordinate. These ranges cover every integer. Their overlap gives exactly the displayed test. Only finitely many prescribed coefficients are nonzero, proving sufficiency and uniqueness.

Consequently if $L$ is the longest run of zero entries of $s$ (zero if none), the minimum joint span over all Laurent complements giving a monomial of coefficient one is
$$
                     n-1-\min(L,n-1).
$$
Indeed for fixed $d$, the tested interval has length $n-d-1$ and all placements in $[1-n,n-1]$ occur as $k$ varies. A Laurent complement can first be shifted to have minimum exponent zero. At $d=n-1$ the tested interval is empty. For $n=0$ the column is constant and the rational minimum is zero.

For integer columns and $d<n$, compute over $\mathbb Q$ and check the unique candidate coordinatewise for integrality. The integral minimum can exceed the rational one. For example $(2,3q)^t$ has rational minimum zero and integral minimum one. When the endpoint vectors of $V$ are both primitive over $\mathbb Z$ and the entries generate the unit Laurent ideal, integrality is automatic. Start with an integral Laurent solution for $U$ and remove successive terms of order $\le0$ by subtracting multiples of $V$. Each bottom coefficient is parallel to the primitive bottom vector by the determinant equation. Then similarly remove degrees above $n$ using the primitive top vector. Neither operation spoils the already satisfied bound on the opposite side when applied in this order. This gives integral $U$. At either end use a constant integral linear combination of the coordinates of $V$ with endpoint coefficient one, and the same combination for $U$, to form the corresponding ratio. The relevant series coefficients are integral by division and are unchanged on the tested range by the determinant equation. In the reconstruction of $f$ only these coefficients occur, since $j<0$ gives $j+n-k\le n-1$ and $j>d-n$ gives $j+n-k\ge 1-n$. This proves the assertion.

There is one further symmetry worth using. The test applies with the actual exterior row as the input column after the determinant rotation, whenever this makes the larger span the input span. It can be applied independently in every residue field after removing vanished endpoint powers and adjusting $k$.

### Exterior-independent restriction on rational words

In the basis above put
$$
 B=\begin{pmatrix}q&1\\0&1\end{pmatrix},\qquad
 D=\begin{pmatrix}q&0\\q&1\end{pmatrix}.
$$
These represent two elementary twists up to common monomials. In the first, $P\mapsto AP+A^{-1}Q$, $Q\mapsto-A^{-3}Q$. Rotating and reversing the crossing gives $Q\mapsto A^{-1}Q+A P$, $P\mapsto-A^3P$. These are the two stated matrices after dividing by $A$ and $-A^3$ respectively. A single crossing applied to $P$ gives the column $(1,1)^t$ up to a monomial.

For a word $W$ of length $n$ in these matrices, take $V=W(1,1)^t$ and $U=W(1,0)^t$. For $n\ge1$, $V$ has degree $n$ with top coefficient one in the first entry, and constant coefficient one in the second. This follows from the matrices by induction. Also $U(0)=0$, $\det(U,V)=q^n$, so $U$ is precisely the column above. In particular the reduction modulo two preserves joint span, coprimality and the determinant equation. The leading first coefficient of $U$ equals one, so $s_0=1$ in all characteristics.

**Counting conclusion.** For $0\le d<n$, among all $2^n$ words there are at most
$$
                   \min\{2^n,(d+1)2^{d+2}\}
$$
that could close to a Jones unit against *any* exterior of joint row span at most $d$, even allowing a different exterior for each word.

To prove this, first observe that the coefficients of $r_0$ in degrees $1,\ldots,n$ reduced modulo two determine the word. Starting with row $(a,b)=(0,1)$ multiply the letters from the left end of the written word to the right, tracking $x=a/(a+b)$. Initially zero, this series becomes $r_0$ at the end. The transformations are
$$
      B\colon x\longmapsto \frac{qx}{1+qx},\qquad
      D\colon x\longmapsto \frac{q}{1+q-x}.
$$
On series of constant coefficient zero, the coefficient of $q$ in the output is zero or one respectively. Each transformation raises the order of a nonzero difference by precisely one, by subtraction of fractions. Thus the last letter is recovered from the first coefficient, and the preceding series through one lower degree is determined. This gives an injection and hence a bijection onto all $n$-bit strings. Likewise $1-r_\infty$ at $q^{-1}=0$ uses the identical rule with letters exchanged, by swapping coordinates and replacing $q$ by $q^{-1}$ in the matrices up to a scalar.

For each $k$, the test requires $n-d-1$ consecutive zeros. Since $s_0=1$ only $0\le k\le d$ or $n\le k\le n+d$ can occur. In each case the required positions are wholly on one side of zero and are among the bits just described. At most $2^{d+1}$ words meet the requirement for each $k$. This proves the conclusion. The argument uses only the existence of the one original integral solution. Reduction modulo two is valid even if some terms of the exterior vanish.

A useful diagram bound is $d\le m+1$ if the exterior is drawn with $m$ crossings. Here is a proof. Write $\ell_A,\ell_B$ for the numbers of interior loops in its extreme states. Close by the planar matching of the all-$A$ state. In a connected projection the closed counts are $\ell_A+2$ and at least $\ell_B+1$, with sum at most $m+2$. The latter bound follows by joining state circles by one saddle per crossing and capping both sets of circles, giving a connected closed surface of Euler characteristic at most two. If disconnected, the two arcs project separately, both state matchings agree and the closed counts sum to $\ell_A+\ell_B+4\le m+4$ by the same argument on both components. Thus $\ell_A+\ell_B\le m$. Each state switch changes the loop count by at most one. Both row entries therefore have $A$-exponents between $-m-2\ell_B-4$ and $m+2\ell_A+2$, accounting for the possible additional closure circle and $A^{-2}$ basis shift. The difference divided by four is at most $m+3/2$ and the span is integral.

For a *fixed* exterior one can decode the whole word along one of two paths, taking $d$ to be the actual row degree. Either $k\le d$ or $k\ge n$, by $s_0=1$ when $d<n$ and trivially otherwise. Change sign so that $CV=q^k$. For $k\le d$, the polynomial $CU$ has degree at most $d$, since $U-r_\infty V$ has degree at most zero. Hence both entries of $CW=(CU,q^k-CU)$ have degree at most $d$. During successive right multiplication of the starting row by $B,D$, the joint degree never decreases. It stays fixed for $B$ only when the first entry has smaller degree, and for $D$ only when the two leading terms cancel in their sum. These alternatives are disjoint. As soon as the degree increases, the first entry strictly dominates the second and every subsequent step increases the degree. Since the starting degree is already $d$, every letter must be the uniquely permitted degree-preserving letter, or this case is impossible. For $k\ge n$, reverse the variable and swap coordinates, normalizing $C$ by $q^d$ and $W$ by $q^n$. This replaces $k$ by $n+d-k\le d$ and exchanges the letters. Thus the two degree rules determine at most two paths independent of word length. The crude bound of two choices at each length also follows by the ordinary subtractive Euclidean algorithm at $q=1$. The degree rules give a separate compatibility check.

### Checks and first gap

I tested all 16,382 nonempty binary words of lengths through 13. At each length both encodings were bijections and the number passing the binary zero-run test respected the bound for every $d<n$. The first six counts at $n=13$ for $d=0,\ldots,5$ were $4,8,24,64,160,384$. To reproduce, for each word start with bit polynomials $(a,b)=(0,1)$, replacing them by $(qa,a+b)$ or $(q(a+b),b)$ modulo two. Divide $a$ by $a+b$ through order $n$ by low-to-high cancellation. Repeat with exchanged letters. Discard the degree-$n$ bit from both outputs. Accept exactly when at least one output has a zero run of length at least $n-d-1$, counting leading and trailing zeros. This checks the finite calculation only. Passing this test does not establish a geometric realization.

The gap formula is universal but only saves information for unequal spans. In particular, at $d=n-1$ the test imposes no vanishing whatsoever over a field. For example $V=(q^n,1)^t$ has a constant complement and exhibits a long gap, showing why coprimality alone cannot force a large minimum span. The rational counting bound is vacuous for $n-d\le 2+\log_2(d+1)$. It still allows only an exponentially small fraction when $d$ is near $n/2$. No step here shows that arbitrary large prime units admit cuts with enough span discrepancy to force simplification, or that compatibility among many cuts gives the needed counting bound when individual spans are comparable. That is the first missing global inference. No individual nontrivial prime Jones unit is constructed or excluded by name, and no polynomial bound for the requested shell statistic follows here.
