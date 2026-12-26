# What can be inferred from the mixed term alone?

Fix an oriented genus-one Seifert surface $F$ with $\Delta_{\partial F}=1$ as in [the target](target.md). Let $q$ be the Jones variable, $d=q+1+q^{-1}$, and $A,B$ the reduced third colors of the two zero-framed kernel curves. Here the two curves represent primitive generators of the left and right kernels of the Seifert form. These are canonical up to signs and isotopy on the surface. Indeed an essential simple closed curve of nonzero primitive slope on a one-holed torus is unique up to unoriented isotopy for that slope up to sign. This also follows from the classification on the capped torus, moving the missing disk back by an isotopy. Use $V$ for the boundary polynomial.

Define the rational function
$$
 R_F=\frac{A+B-1-(d+1)(V-1)/d}{AB}.
$$
By [the disk calculation](explore.md) the numerator can instead be computed as $(1+q^2)T-q^2C$ on the adjoint tangle, with the positive-exchange convention of that note. The quotient depends only on the embedded oriented surface. Different surfaces for the same boundary need not be compared here.

**Invariance.** Tie arbitrary zero-framed local knots into the two bands, with third colors $a,b$. The individual core colors become $Aa,Bb$. The mixed numerator is multiplied by $ab$, since the two added long knots act by scalars on the two adjoint strands. Equivalently substitute [the last identity of the torus calculation](torus.md). Thus $R_F$ is unchanged. In particular, separate local knots on an initially trivial surface leave $R_F=1$.

## A test that does not require the boundary to be a unit in advance

Fix the value $R$ of this invariant on such a surface and all its local variations. Write $X,Y$ for the actual third colors of the resulting kernel curves. Then
$$
 V=1\qquad\Longleftrightarrow\qquad RXY=X+Y-1. \tag{1}
$$

The following conclusions concern the possible **core polynomials** of unit boundaries for a fixed $R$. They make no assumption that arbitrary polynomials passing the tests are realizable as knot colors.

* If $R=1$, one of $X,Y$ must be one and either equality suffices.
* If $R\ne1$, neither may be one. Write $R=P/Q$ in lowest terms in $\mathbb Z[q^{\pm1}]$. The numerator in the definition of $R$ is Laurent integral. Indeed $d$ divides $V-1$ by the $J_2$ instance of the Habiro expansion in [Paper XI, Section 8](../jones-moment-30/third-color.tex), since $X_2-X_1$ in the notation there is $(q-1)^2(q^2+q+1)/q^2$. We may choose $P(1)=Q(1)=1$ since the unreduced fraction has these values. In particular $P,Q$ are primitive.
* Put $D=q^3+q^{-3}-q-q^{-1}$. Each of $X,Y$ is one modulo $D$ by the $J_3$ instance of the same expansion. Hence (1) implies $D^2\mid Q-P$, since $Q\mid XY$ and indeed $Q$ divides the product of the two core colors of **any** representative, so is coprime to $D$. Equivalently use $(Q-P)XY=Q(X-1)(Y-1)$. For a nonzero $Q-P$ of span less than 12 this rules out a unit immediately.
* Clear denominators and factor (1) to obtain
$$
               (PX-Q)(PY-Q)=Q(Q-P). \tag{2}
$$
Thus whenever $P$ has a nonzero root off the unit circle or a repeated nonzero root, there is a terminating algebraic test producing **every** solution of (1) by Laurent polynomials with $X,Y\equiv1\bmod D$.

Here are the algorithm and proof. Ignore Laurent units for the moment and take every signed divisor $F$ of $Q(Q-P)$, normalized to lowest degree zero. This is a finite list by unique factorization. The first factor on the left of (2) is $q^s F$ for some integer $s$. At a nonzero root $\alpha$ of $P$,
$$
             \alpha^s F(\alpha)=-Q(\alpha)\ne0.
$$
For $|\alpha|\ne1$ there is at most one $s$. It can be found without numerical equality decisions. Invert the base if necessary to make its modulus larger than one. Bound the absolute exponent by increasing positive powers until they exceed both the modulus of the right hand ratio and its reciprocal, comparing real algebraic numbers exactly. If $\alpha$ is a multiple root then differentiation gives directly
$$
        s=\alpha\left(\frac{Q'(\alpha)}{Q(\alpha)}
                    -\frac{F'(\alpha)}{F(\alpha)}\right).
$$
In each case check that $X=(q^s F+Q)/P$ and its partner from the complementary factor in (2) are integral Laurent polynomials congruent to one modulo $D$. For a specified starting surface one may require the original $A,B$ to divide $X,Y$ respectively. There is no further ambiguity from the monomial units.

**The polynomial case is unconditional.** If $R$ is Laurent integral and is different from one, take $Q=1$. Once $D^2\mid1-R$ holds, $R(e^h)=1+O(h^4)$. A signed monomial with this property equals one. If all nonzero roots lie on the unit circle and there is at least one, each contributes $1/|1-\alpha|^2>0$ to the second derivative of $\log R(e^h)$ at zero. This contradicts the fourth-order agreement. Thus the algorithm always applies when $R$ is Laurent integral and passes this first test. In particular it applies whenever one representative has two unknotted kernel curves. If $Q=1$, (1) also implies $X\mid Y-1$ and $Y\mid X-1$. They are coprime. If $R$ has poles at both zero and infinity, one of $X,Y$ must be supported in strictly positive powers, the other in strictly negative powers. Indeed at either end at least one must tend to zero by $R=1/X+1/Y-1/(XY)$, and a nonzero Laurent polynomial cannot tend to zero at both ends.

## Completing the algebraic test for arbitrary rational R

Suppose all the nonzero roots of $P$ are simple and on the unit circle. Discard powers of $q$ from $P$. If a primitive irreducible factor $f$ has leading coefficient of absolute value $a>1$, take a root $\alpha$ of $f$ and put $\beta=-Q(\alpha)/F(\alpha)$. Check $s=0$ separately. For $n>0$, testing $s=n,-n$ respectively requires $\alpha^n=\beta,\beta^{-1}$. In each case compute the primitive minimal polynomial $g$ of the proposed right side by linear algebra in $\mathbb Q(\alpha)$. Necessarily

$$
 a^n=|\mathrm{lc}(g)|^{\deg f/\deg g}.
$$

Indeed the resultant in $x$ of $f(x)$ and $x^n-y$ is up to sign $a^n\prod_i(y-\alpha_i^n)$, using the conjugates $\alpha_i$. It is primitive. Modulo each prime the second polynomial remains monic and the first remains nonzero by primitivity. No root of $x^n-y$ over the rational function field can be algebraic over the constant field, so the resultant remains nonzero, even if the degree of the first polynomial drops. This also follows by the determinant of multiplication by $f$ modulo the monic second polynomial. The resultant is therefore a signed power of $g$ with exponent $\deg f/\deg g$. This yields at most one candidate for each sign, to be checked in (2).

Otherwise the normalized $P$ is monic up to sign. Every root is a root of unity. Indeed the monic polynomials with roots the $n$th powers of its roots have integral and uniformly bounded coefficients, so only finitely many occur. As $P$ is squarefree, there is a positive $l$ with $P\mid q^l-1$, obtainable by testing successive $l$ and taking $l=1$ for a Laurent unit. For each signed divisor $F$ put $G=Q(Q-P)/F$. The conditions

$$
 P\mid q^s F+Q,\qquad P\mid q^{-s}G+Q
$$

are periodic modulo $l$. Since $P$ is coprime to $D$ and $Q-P$ is a multiple of $D^2$, the two quotients are one modulo $D$ exactly when $D\mid F$ and $D\mid G$. This condition is independent of $s$. Thus for every $R\ne1$ the algebraic solutions of (1) with integral Laurent $X,Y$ congruent to one modulo $D$ are obtained by a terminating procedure. The output is a finite list or a finite union of formulas indexed by arithmetic progressions. The procedure does not test whether a proposed color is realized by any knot.

**Limit of the test.** There is no proof here that the list is empty for every nontrivial boundary. Even eliminating every $R\ne1$ would leave $R=1$, which includes Note 15B. The mixed invariant and the arithmetic test do not turn one successful boundary into a second successful power of its string link.
