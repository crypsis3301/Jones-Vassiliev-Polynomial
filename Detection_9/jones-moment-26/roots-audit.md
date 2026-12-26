# Independent check of the Jones factors and the local construction

I used [the Round 26 target](target.md), based on revision 9886e08473f894aaa4a4941c458e15037a510631 and Papers I–VII. I examined [the draft](integral-factors.tex) through the finite tests in §4. The first three sections and proposed recipe were supplied before my reconstruction. I checked the written §4 afterwards. This is a local verification. Passing from a collection of disjoint balls to the frequency of such collections requires the subsequent counting argument.

For each fixed $n\ge5$ prime to six, I find that $k$ disjoint copies in oriented ambient charts force
$$
         P_n(t)^k\mid V_K(t),\qquad P_n(t)=1+t^2-t^{n+1},
         \qquad V_K\in\mathbb Z[t^{\pm1}].
$$
Both options have the claimed topology and preserve the determinant. With the stated period they preserve the whole fixed test list, for every orientation of the strings compatible with the exterior. No conclusion here requires that the other closure of the three-strand box be recognized as the unknot by its Jones polynomial.

## Closures and skein coordinates

Suppress one $A^{\pm1}$ per signed braid generator. Write $z=A^{-2}$, $x=-z^2$, $d=-z-z^{-1}$, $U=I+zE$ and use $R$ for a quarter turn. In the diagram basis $1,e_1,e_2,e_1e_2,e_2e_1$ of the three-strand algebra, closing just the rightmost strand gives respectively
$$
               dI,\quad dE,\quad I,\quad E,\quad E.
$$
Full closure has weights $d^2,d,d,1,1$. In the displayed two-dimensional representation of the draft these are the ordinary traces on the four nonidentity basis vectors. The identity needs the additional scalar weight $d^2-2$. The four matrices consist of the rows $(d,1)$ and $(1,d)$ in the two possible positions, and the identity is separated by the scalar representation. This remains faithful at $d=0$.

For $B_3=(1+ze_1)(1+ze_2)$ the two-dimensional matrix $T$ has trace $x$, determinant $x^2$ and satisfies $T^2=xT-x^2I$. Thus $T^3=-x^3 I$, and for $n\equiv\epsilon=\pm1\bmod 6$ one has $T^n=x^{n-\epsilon}T^\epsilon$ with trace $x^n$. In the scalar representation $B_3$ acts as one. Consequently full closure gives $-x^{-1}P_n$, and multiplication by $e_1$ kills the scalar part, so that $e_1B_3^n=x^{n-\epsilon}e_1 B_3^\epsilon$. These are identities over Laurent polynomials by injection into the fraction field.

For the partial closure $C_n$, let $s(aI+bE)=a+db$. In the trimmed convention the two closures are exactly
$$
   s(RC_n)=-x^{-1}P_n,\qquad
   s(C_n)=z^\epsilon x^{n-\epsilon},\qquad
   s(X)=-x^{\epsilon-1}P_n.
$$
Indeed $C_\epsilon=-z^{-\epsilon}U^\epsilon$ by the five partial closures above, and $R(U^\epsilon)=z^\epsilon U^{-\epsilon}$. At $x=1$, $B_3^n=B_3^\epsilon$ by faithfulness and therefore $X=-I$ in the trimmed convention.

The cap of $X=U^\epsilon R(C_n)$ absorbs the outer twist as a curl. Undoing the quarter turn makes the two joining arcs the remaining two side closures of $C_n$, so the actual branch knot is $T(3,n)$ up to the crossing convention. The third strand already closed on the right is part of the same cycle. At $\epsilon=-1$ the braid order is reversed on inversion, but the lone crossing involving the third strand is still a curl after its closure.

## From one zero to a divisor

Both $a$ and $s$ are characters under stacking, and
$$
 d(a_{RT},s_{RT})=(s_T-a_T,s_T-(1-d^2)a_T).
$$
Modulo $P_n$ the element $d$ is invertible, since $zd=x-1$ and $P_n(-1)=1$. Put $v=1-d^2$. Then $x^n=1+v$ in the quotient. The two columns of $Z=R(UX)$ and $R(U^n)$ are proportional to $(1,v)$ and $(v,1)$ respectively. Their product has equal coordinates, so $Y=R(ZR(U^n))$ has first coordinate zero. Consequently $YX$ has both coordinates zero, hence both original entries zero in the quotient.

All orientation-preserving changes to the marking act by invertible linear maps on the relative bracket module, up to framing units. A mirror chart would give the reciprocal factor. Expanding simultaneously on disjoint balls gives the product of the factors without any division by a circle value. Each full state has weight $d^{c-1}$ with $c\ge1$. The normalization and omitted scalars are units. If $P_n^k$ divides the resulting Jones polynomial over $\mathbb Z[A^{\pm1}]$, writing the quotient in the free basis $1,A,A^2,A^3$ over $\mathbb Z[t^{\pm1}]$ shows that the zeroth coordinate already gives the desired quotient.

An independent check on the marking uses the matrices on $(a,b)$,
$$
    U=\begin{pmatrix}1&0\\z&x\end{pmatrix},\qquad
    R=\begin{pmatrix}0&1\\1&0\end{pmatrix},\qquad
    R U^{-1}R U^{-1}R=z^{-1}x^{-1} U.
$$
Replacing both copies of $X$ by $I$ gives $Z=z U^{-1}$ as a tangle. Hence $H$ becomes $x^{-1}I$ for every $n$, and $H'$ becomes $x^{D-1}I$. This checks the order of the turns in the recipe. At $x=1$ the two signs from the two copies of $X=-I$ cancel.

I also expanded in the five diagram words directly using $e_i^2=de_i$ and $e_i e_j e_i=e_i$ for $i\ne j$. For all 17 positive $n\le49$ prime to six, including reference exponent one, this gave the three displayed closure values, $X=-I$ modulo $1+z^2$, coefficientwise divisibility of $B,H,H'$ by $1+z^4-z^{2n+2}$, and $H=H'=I$ modulo $1+z^2$ for $D=2$. These are exact sample checks. The identities above apply for general $n$.

## Topology of the box and the two rows

The permutation of $B_3^n$ is a three-cycle. Splicing the third output to the third input leaves the transposition on the other two labels, with no circle. Both closures of $C_n$ are knots. Any local knot in $C_n$ would be a summand of the prime torus knot, hence have its nonunit Jones polynomial. It would also be a summand of the closure with unit bracket, a contradiction by multiplicativity. This argument uses torus-knot primeness and makes no detection assumption. In an order-two spherical cut the ordinary sphere meets the two strings zero or two times by parity and orbifold Euler characteristic. The side inside the ball is empty in the first case and has a trivial arc in the second. Bad suborbifolds are excluded by the manifold cover. The irreducibility argument of [Paper IV, §2.2](../jones-moment-22/ordered-products.tex) thus applies with the same covering theorem. Changing the boundary marking from $C_n$ to $X$ preserves these properties.

The cap closes $X$ into a nontrivial knot of determinant one. Its cover is an integral homology sphere. Removing the filling solid torus leaves first homology $\mathbb Z$ generated by its meridian, viewed on the remaining boundary. Compressibility would make the irreducible cover a solid torus, yielding a genus-one homology sphere, hence $S^3$ in this filling. This contradicts the branched-cover characterization of the unknot used in Paper IV.

For a proof using only the knot version of the determinant formula in [Paper I, §5.1](../prime-jones-distribution/prime-jones-distribution.tex), write the kernel as $(q,p)$. The cap gives $|p|=1$. Rotation preserves the crossed matching of $C_n$ and $U^\epsilon$ exchanges the top endpoints, so $X$ has matching $I$. The rational fillings at $+1,-1$ therefore both give knots. At $x=1$ their absolute reduced brackets equal those of the same fillings of $I$, namely one. The two distances give $|q-p|=|q+p|=1$, forcing $q=0$. This bypasses a minor citation issue in the original §3, where the link determinant formula was attributed to a passage stating the knot case.

In the oriented row coordinates of Paper I, the relations on section circles and fiber are $p_i x_i+q_i f=0$. The vector
$$
          (-q_1p_2,-q_2p_1,p_1p_2)
$$
has relatively prime entries when the primitive inputs have coprime denominators. Its entries are the signed maximal minors. This gives infinite cyclic homology, and $x_1+x_2,f$ generate because their images have relatively prime values. The first row adds $-1$ and $-1/n$, and the turned result $n/(n+1)$ is then added to zero. The first collar has base an annulus with cone order $n$, the second a pair of pants. Both have negative orbifold Euler characteristic. The finite surface cover and gluing argument of Paper IV gives irreducibility and boundary injection. The rational child's multiplicity is the distance $n$ to the fiber. The reflected product description of Paper I applies to the same two collars.

The final operations on $n/(n+1)$ yield $-1/(n+1)$, $n+1$, then zero. They send the outer fiber to $(-(n+1),1)$, and the optional change sends this to $(-(n+1),1+D(n+1))$. Their distance is $D(n+1)^2$, and each fiber maps to $n+1$ times a generator up to sign. The endpoint pairings can be checked directly. The two crossed tangles in the inner product stack to the vertical matching, which turns into the two caps. Appending $X$ and one twist preserves that cap matching. Rotation and the even twist then restore $I$. The optional operation preserves it as well. None of these stacks joins a cap to a cup to produce a closed component.

## Fixed tests and orientations

At any finite-ring unit use the entire finite free extension adjoining $A^4=t^{-1}$. The inclusion of the original ring is injective, also with nilpotents. The actual braid elements $AU$ and $A^2 B_3$ and the scalar $-A^3$ are units in finite algebras and thus have finite orders. At a complex root of unity away from $-1$, the two eigenvalues $A,Ax$ of the actual two-strand crossing are distinct roots of unity. For the three-strand pair away from primitive cube roots the two faithful actions give finite order because the matrix cube is scalar and both scalars have finite order. At a primitive cube root choose $A=e^{\pm i\pi/3}$ of the appropriate sign, so $d=A+A^{-1}=-A^3=1$. Every closed bracket state has circle weight one, giving the normalized value one.

Choose $D$ even and divisible by the indicated orders at the tests where each is needed. For $n-1$ divisible by $6D$, the extra three-strand braid consists of $(n-1)/3$ pure full twists. Each crosses every labelled pair twice. If their orientation signs along the braid are $\eta_i=\pm1$, the writhe per full twist is
$$
      2(\eta_1\eta_2+\eta_1\eta_3+\eta_2\eta_3)\in\{6,-2\}.
$$
The same signs recur on each pure block. The extra two-strand crossings have constant oriented sign along each block, including the negative-exponent block and the optional $D$ crossings. Every writhe difference is a multiple of $D$, and unchanged permutations preserve the orientations elsewhere. Thus both the raw bracket and the writhe normalization agree with the exponent-one reference. There $X$ is isotopic to $I$, the two inner crossings are inverse to $U$, and the resulting rational tangle has fraction zero. At complex $-1$ the boundary homology kernel and surjectivity preserve the determinant by Mayer–Vietoris. Alternatively the trimmed skein calculation above gives equal absolute brackets. Since $V_K(t)-1$ is divisible by $(t-1)^2$, its value at $-1$ fixes $V_K(-1)\equiv1\bmod4$, resolving the sign.

## Roots and implications for the global question

In fact every root of every $P_n$ here is simple and off the unit circle. For $|t|=1$, the equation forces $|1+t^2|=1$, hence $t^2$ is a primitive cube root. Now $t^{n+1}$ is a cube root whereas $1+t^2$ is primitive sixth. With $m=n+1$ a multiple root would satisfy $t^{m-2}=2/m$ and $t^2=-m/(m-2)$, incompatible in modulus. The family $P_n(t),P_n(t^{-1})$ is pairwise root-disjoint. Indeed each equation writes $1+t^2=t^{1\pm n}$, and equality of distinct powers at a nonzero point forces a root of unity. A finite selection therefore gives divisibility by the power of its product by unique factorization. This does not require a Bézout identity over the integral Laurent ring.

There is a unique real positive root above one because $t^m-1-t^2$ is strictly increasing there, and its negative is a root too. For $n=5$ this root is the square root of the positive root of $y^3-y-1$. Multiplicativity of Mahler measure and the integral quotient bound give $M(V_K)\ge\rho^{2k}$. For a disk meeting the unit circle choose an interior unit point $u$ with $|1+u^2|\notin\{0,1\}$. On a small closed disk about $u$, a chosen logarithm of $1+t^2$ and its derivative are bounded. The draft's exponential map differs uniformly from $u$ by $O(1/m)$ and has derivative $O(1/m)$. It maps the disk into itself contractively, and the sign of $\log|1+t^2|$ there determines which side contains the fixed point. Conjugate reciprocation gives the other side. Reflection acts on the test list by inversion, so a common period works. Fix $n$ before increasing the crossing budget.

Assuming the later counting input for each fixed marker, a finite union bound and the minimum of the multiplicity constants give the simultaneous statements. No bound uniform over infinitely many choices follows. Even a global exponential gap leaves the connected powers of a hypothetical exceptional prime possible. The local verification ends here and does not establish detection, finiteness of prime exceptions, or the frequency of the disjoint balls.
