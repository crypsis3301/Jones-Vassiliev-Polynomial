# Checks for Sections 19 and 20

This records the independent algebra and state-sum checks from a fresh model context. The first twenty pages of the manuscript agree in rendering with the version reviewed for Sections 11–18. The new sections are independent of the structural and volume arguments.

## Normalization and scope

In the coordinates of Section 1, the phase of the determinant of the two columns is $A^{k-j-2}$. Its second term after dividing by this phase is $-A^4\bar g h=-t^{-1}\bar g h$. This gives the required integral Laurent factor. An independent remarking preserves each reflected double, and mirroring replaces $H$ by itself. Thus the obstruction is independent of the gluing. In characteristic two the denominator contains the third cyclotomic factor, which must be taken out before testing that factor. It is coprime to the fifth cyclotomic factor used in the example. The quotient is nonzero in every characteristic by its value at $-1$.

## Check of the example

The rotation system and opposite-pair traversal give sixteen faces and one component. The fourth tuple marks the two smoothings by joining $2$ to $12$ and $3$ to $11$, or $2$ to $11$ and $12$ to $3$. The complementary tangle in Section 20 was checked from all 8192 smoothings independently by graph components. The two rational inputs come from quarter-turned negative twists. Their stack has slope coordinates $(6,5)$, then $(1,5)$ and $(1,0)$ under the successive shears in $B$. The removed-crossing complement has coordinates $(1,0)$. Both sheared inputs to the final stack, the stack itself and its final shear also have $(1,0)$. These are tangle operations in the ball.

The $E$-closures of the two sheared inputs have curvatures $48$ and $1584$. The stack before the last shear has curvature $1632$ on closing, and the last shear gives zero. For the resulting polynomial $P$ with the monomial removed as in [the exact output](normcheck.txt), and $D_t=t\,d/dt$, the three values at $-1$ of $P,D_t P,D_t^2 P$ are $-1,-55,-3025$. Thus $(D_tP)^2-PD_t^2P$ vanishes there. The span is 18.

The coefficients of the quotient and all six positive lower certificates agree with the independent calculation. In the mod-two numerator the counts of exponents in residue classes modulo five are $3,3,3,1,1$. Hence the value at a primitive fifth root vanishes. The derivative $t^{14}(1+t)^2$ does not vanish there. By inversion and the order of two modulo five this is an obstruction to the norm in Section 19.

This separates the integral norm test from determinant one, zero angular curvature and nonnegativity on the circle, considered for the displayed cut. There is no assertion that the example survives every other method. Indeed the shear family in [the auxiliary calculation](curvcheck.md) has curvature $1632-816j$ before setting $j=2$. Only that filling survives the curvature calculation, and its positive span also excludes it by direct evaluation. The [full comparison](target.md) stays unchanged.
