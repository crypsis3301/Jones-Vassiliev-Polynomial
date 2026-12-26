# A bridge obstruction beyond every fixed finite-type order

[Main result and notation](README.md) · [Local four-strand certificate](local.py) · [Six-point examples](lift.py)

Let $V$ denote the ordinary normalized Jones polynomial of an oriented classical knot. Use $t=x^2$ and $D=t+2+t^{-1}$ as in the [ideal theorem](README.md#a-restriction-from-exact-unity).

**Theorem.** Fix any knot $K$, any integer $m\ge0$ and any odd $b=2r+1\ge3$ for which $K$ admits a $b$-bridge position and $11\nmid r$. There is a knot $L$ in $b$-bridge position with all the following properties.

* All finite-type invariants of order at most $m$, even with values in arbitrary abelian groups, agree on $K,L$. Also $V_L(-1)=V_K(-1)$ exactly.
* In the full matching module the two tangle vectors of the indicated presentation become proportional at **both** $t=2$ and $t=6$ modulo 11. With standard closing caps $u$ the normalized opposite column is $(-1)^r u$ at both values. Consequently
  $$
  V_L(2)=V_L(6)=1\pmod{11}.
  $$
* Nevertheless $V_L\ne1$.

The choice of $b$ imposes no condition on $K$ if one may choose the bridge number of the presentation. A bridge position may always be perturbed to a higher one.

**Why exact unity is excluded.** At both values $D=-1$ and the points are reciprocal. If $V_L=1$, the ideal inclusion $F_{2r}(D)\in I\bar I$ would force a repeated zero there, since both ideals vanish. But $-1$ is a simple root of $F_{2r}$ in characteristic 11, and the derivatives of $t+2+t^{-1}$ at $2,6$ are nonzero. Passing to $x$ preserves simplicity. This is the step that excludes unity. The scalar values alone agree with those of the unknot.

The same obstruction has a scalar consequence. Before dividing the Gram determinant by $D-1$, its numerator is $D^{2r}-V_L(t)V_L(t^{-1})$. Both reductions force it to have zero derivative at $2$. Thus
$$
 V_L'(2)-3 V_L'(6)\equiv 4r\pmod{11}.
$$
In particular, this particular test also follows from first derivatives at two points away from $1$. The construction shows why no fixed finite-type order at the unknot determines its outcome.

For $K=U$ take $b=3$. This gives prime knots of bridge number three, determinant one, invisible to all finite-type invariants through any specified order. Indeed they are nontrivial by the obstruction, and every nontrivial two-bridge knot has determinant greater than one. For the latter fact use [alternation of two-bridge knots](https://msp.org/pjm/1972/40-3/pjm-v40-n3-p06-s.pdf#page=2) and the [spanning tree formula](https://arxiv.org/pdf/math/0611025#page=1). A nonempty connected reduced alternating diagram has a loopless bridgeless checkerboard graph with more than one spanning tree. A composite knot of bridge number three would be a sum of two two-bridge knots by [Schubert's formula](https://arxiv.org/abs/math/0111032), contradicting multiplicativity of the determinant.

There are infinitely many distinct such prime knots even for any fixed lower bound on $m$. Otherwise one of finitely many nonunit Laurent polynomials would have to agree with 1 through unbounded order at 1. To see the agreement directly, each pure braid matrix is the identity at $x=1$, and the commutators below make its difference from the identity divisible by arbitrarily high powers of $x-1$. No one knot in the construction is claimed to work at every order.

## 1. A word on four strands

Write braid words in order of application. Let $\rho$ be the pair of simultaneous matching actions at $t=2,6$ in characteristic 11, with the factors from $x^2=t$ adjoined. Use the stripped generators $R_i=1-xE_i$. In either specialization $R_i^5=1$ since the two eigenvalues $1,-t$ are distinct fifth roots. This is an identity in the diagram algebra because $E_i^2=dE_i$.

On four consecutive strands denote the three generators by $a,b,c$ within this section, and put
$$
 A=(ab)^6,\qquad B=(bc)^6,\qquad
 D_0=ABA^{-1}B^{-1},\qquad E_0=aD_0a^{-1}.
$$

In the following word use capital D and E for $D_0,E_0$ and lowercase for inverses. Then
~~~
                 DDeeedEDDEdEdeDED
~~~
has exactly the same image as $ac^{-1}$ in **both** specializations. At $t=-1$ the images of $A$ and $B$ are the identity over the Gaussian integers.

Here is a small reproducible arithmetic proof. Initialize the vertical matching with coefficient one. For each appended generator of sign $\epsilon$ on positions $i,i+1$, send each matching $p$ to $p-x^\epsilon p'$ where $p'$ is obtained by joining these two lower ends and joining their former partners. If already paired, instead send $p$ to $-t^\epsilon p$. Reduce $x^2=t$ after each step. For the word above the only surviving diagrams, in order $1,E_1,E_3,E_1 E_3$, have coefficients
$$
 (1,-x,-x/t,1)
$$
at each of the two residues. This is the product $R_1 R_3^{-1}$. [local.py](local.py) performs the 832-letter multiplication from scratch and also checks the two 12-letter words at $-1$. The check uses the complete four-strand diagram algebra, so the identity extends unchanged in any larger diagram, including when a specialized pairing is singular.

## 2. Deep pure corrections

Return to $s=2b\ge6$ strands. Let $N$ be the normal closure in the braid group $B_s$ of the square of a full twist on the first three strands. It consists of pure braids. Write $G=\rho(B_s)$ and use primes for commutator subgroups. We claim
$$
                       \rho(N')=G'.
$$

Indeed the preceding word belongs to $N'$ because it is formed from $D_0$ and its conjugate. Hence modulo the normal subgroup $\rho(N')$ the first and third braid generators agree. Cycling the strands gives equality of generators $i$ and $i+2$ for all valid $i$ (conjugation by a product of the consecutive generators or its inverse shifts those indices). The first generator commutes with the fourth. In the quotient the fourth equals the second. The braid relation between commuting elements makes the first and second equal. Thus the quotient is cyclic, proving the claim.

Moreover $G'$ is perfect. For the first two generator images $a,b$ choose the fourth $z$, commuting with both. Then $[a,b]=[az^{-1},bz^{-1}]$ lies in $G''$, since all braid generators have the same abelianization. The first commutator normally generates $G'$ by the same shift argument. Consequently $G''=G'$. In particular, for every $j\ge1$,
$$
                       \rho(N^{(j)})=G',
$$
where $N^{(j)}$ is the $j$th derived subgroup. No limit of infinite braid words is needed. For each prescribed depth there is a finite word. The proof gives lifts recursively by writing products of conjugates of generator differences and commutators.

## 3. The phase and the closing matching

Choose
$$
 v=(12)(34)\cdots(2b-1,2b),\qquad
 u=(23)(45)\cdots(2b,1).
$$
Present $K$ by a pure braid $\beta$ acting on $v$ and closed by $u$. For clarity, the two endpoint pairings form a single alternating cycle because $K$ is a knot. On the closing side, permuting the arcs and exchanging their ends within the trivial tangle permits the other endpoint pairing to be arranged as $v$. These permutations are realized by interchanging adjacent cap neighborhoods and turning caps over. The braid giving the opposite tangle now has permutation preserving $v$. Precomposing with the inverse permutation realized on that cap system makes the braid pure. Both adjustments preserve the marked gluing up to homeomorphism.

Give the strands their alternating orientations. Let $e$ be the exponent sum and $w$ the oriented writhe of $\beta$. For a pure braid each pair of strands crosses an even number of times, so $e$ is even and $e-w$ is divisible by four. The normalization of the stripped action is therefore multiplication by $t^\ell$ with $\ell=(3w-e)/4$, from $A^e(-A^3)^{-w}$. Both $e$ and $w$ are additive on pure braids with these fixed orientations. Any correction from $N'$ has zero values for both.

Use the words $M=\sigma_2\sigma_1^2\sigma_2$ and $\lambda=\sigma_1\cdots\sigma_{2b-1}$. In the stripped action
$$
 \sigma_1^2 v=t^2 v,\qquad Mv=t v,\qquad
 \lambda v=-t(-x)^{b-1}u=-t^{r+1}u .
$$
The first two follow by reconnecting four ends. For the third, the first generator gives $-t$. At step $j$ the moving pair is $(1,2j)$ and the next pair is $(2j+1,2j+2)$. Applying $\sigma_{2j},\sigma_{2j+1}$ in that order replaces these by $(1,2j+2),(2j,2j+1)$ with coefficient $-x$, because the original matching cancels.

Set $W=\sigma_1^{2k}M^h\lambda$. Choose $k,h$ so that
$$
\begin{aligned}
 2k+4h+4r+1&\equiv e\pmod 5,\\
 \ell+2k+h+r+6&\equiv5r\pmod{10}.
\end{aligned}
$$
Subtracting modulo five fixes $3h$ there. The second equation fixes the parity of $h$, then determines $k$ modulo five. This always works. The first equation gives $\rho(\beta)^{-1}\rho(W)\in G'$ since $G/G'$ is cyclic of order dividing five. The second gives $t^\ell\rho(W)v=(-1)^r u$ at both residues since $t^5=-1$. The auxiliary word $W$ need not be pure. Only its simultaneous image is prescribed.

Choose $j\ge1$ with $2^j>m$. Append a correction $\gamma\in N^{(j)}$ so the image of $\beta\gamma$ equals that of $W$, using the order-of-application convention. The resulting braid is pure, has the original normalization and acts just like $\beta$ at $t=-1$. Its normalized column at both residues is as required. Closing against $u$ gives $(-1)^r d^{2r}=1$ there.

## 4. Finite-type verification

Let $J$ be the augmentation ideal of the integral group ring of the pure braid group. If $f-1\in J^p$ and $g-1\in J^q$, then $[f,g]-1\in J^{p+q}$ by subtracting $gf$ from $fg$ before multiplying by inverses. Consequently $\gamma-1\in J^{2^j}$.

Each pure braid difference expands into a sum of translates of single crossing differences. Indeed the pure braid group is normally generated in the braid group by the squares of the generators (imposing the squares gives the symmetric group), and $\sigma_i^2-1=(\sigma_i-\sigma_i^{-1})\sigma_i$. The inverse-square case is obtained by multiplication by a unit and a sign. Telescope products of the conjugates. In each translated term the two resolutions have the same pure permutation. Products of $2^j$ such differences give alternating sums over $2^j$ double points after closure, all resolutions being knots with compatible orientations. Every invariant of order at most $m$ therefore takes equal values on the two knots, without division in the target group. This proves the theorem.

## Reach of the construction

The [earlier finite-test construction](../v2/PROOF.md) preserves a different set of data. Here the two **full tangle columns** at inverse values supply an obstruction to the exact identity. A single column test at one of the values would leave the [integral candidate](plat/README.md) in play. The new argument can force the obstruction in every finite-type class while staying at a chosen admissible bridge width. It gives no mechanism forcing the obstruction on the original knot $K$ itself. The correction typically changes the knot and its full polynomial.
