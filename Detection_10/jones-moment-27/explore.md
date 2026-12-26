# Independent approach recorded before archive comparison

For every classical oriented knot in the three-sphere with ordinary normalized Jones polynomial identically one, the target is triviality. I will look for a global integral obstruction by interpolation of the HOMFLY polynomial in the variable x equal to the square of its framing variable. Its difference from one vanishes at the two rank-one points and, by hypothesis and symmetry, the two rank-two points. Specializing the resulting monic divisor to x=1 (Alexander) should give simultaneous constraints at t=1 and t=-1, including higher-order vanishing. I will test whether another specialization or integral congruence can improve those constraints and search the assigned archives for overlap.

## A coefficient gap for every pair of equal Jones polynomials

I found that the interpolation itself occurs in the archive. The new step below concerns the sum of the absolute values of *all* the coefficients, with no restriction on the number of columns, genus, braid index or diagram.

Use the HOMFLY skein convention
\(v^{-1}P_+-vP_-=zP_0\), \(P_U=1\). For a knot, put \(X=v^2\), \(z^2=t+t^{-1}-2\) and write \(P_K(X,t)\) for the resulting Laurent polynomial. The norm here is taken **after** this substitution. For any two classical oriented knots with equal normalized Jones polynomial, set
\[
 H=P_K-P_L,\qquad D=\sum_{x,y}|[X^xt^y]H|.
\]
Then either \(D=0\), \(D=12\), or \(D\ge16\). At 12 the only possibility is
\[
 H=\pm X^a F(X^d,t^d),\quad a\in\mathbb Z,\quad d\in\mathbb Z_{>0},
\]
where
\[
 F=1+X^3+X^5(t^6+t^{-6})+X^{10}(t^2+t^{-2})
   -X(t^2+t^{-2})-X^6(t^6+t^{-6})-X^8-X^{11}.
\]
In particular, **every potential prime counterexample** satisfies this trichotomy for \(H=P_K-1\). If its Alexander polynomial differs from one it must have \(D\ge16\), since \(F(1,t)=0\). In the case \(D=12\) the difference has \(X\)-span \(11d\), and the knot polynomial itself has \(X\)-span at least \(10d\) because adding one can cancel at most one of the two extreme terms.

### Proof with a finite exact calculation

The [Knot Atlas specializations](https://katlas.org/wiki/The_HOMFLY-PT_Polynomial), using its variable \(a=v^{-1}\), give \(P_K(t^2,t)=V_K(t)\) and \(P_K(1,t)=\Delta_K(t)\). The knot polynomial has integral coefficients, is symmetric under \(t\mapsto t^{-1}\), and satisfies \(P_K(t,t)=1\). For the last assertion, at \(v=t^{1/2}\) the value \((-1)^{r-1}\) on each \(r\)-component link satisfies the normalization and skein relation. See also the parity and specialization argument in the frozen revision, Detection_1/JVP_Whitehead.tex, Section 6. Hence
\[
 H(t^k,t)=0\qquad(k=1,-1,2,-2).
\]
Expand the positive and negative coefficients into separate occurrences of lattice points \((x,y)\), so the positive multiset and negative multiset have disjoint supports. At each listed slope the two multisets have identical projections \(y+kx\). Their sizes coincide, say \(n\) each, so \(D=2n\). If \(n>0\) then \(n\ge4\), since a fixed positive point must be matched to four distinct negative occurrences. A single point matched at two slopes would coincide with it.

Label the positive and negative occurrences so the matching at slope 1 is the identity. Write \(u_i=x_i+y_i\) for this common projection. Reflection of the second coordinate permutes each multiset by an involution, denoted \(P\) and \(Q\) on the respective labels. Such involutions exist also with repeated points. The two points at index \(i\) consequently have coordinates
\[
 (x,y)=\tfrac12(u_i+u_{R(i)},u_i-u_{R(i)})\quad(R=P,Q).
\]
For slope 2 let the matching from positives to negatives be a permutation \(S\). The four matchings for slopes \(1,-1,2,-2\) are \(I,QP,S,QSP\), since reflection negates the corresponding opposite projection. Their values at each \(i\) must be distinct. This amounts to
\[
 P(i)\ne Q(i),\qquad S(i)\notin\{i,QP(i),QSP(i)\},
\]
where the two remaining comparisons follow by replacing \(i\) by \(P(i)\). Matching at slope 2 yields the homogeneous integer system
\[
 3u_i+u_{P(i)}=3u_{S(i)}+u_{Q(S(i))}.
\]
Its kernel contains the constant vector, which alone gives coincident points.

By a common relabeling we may put \(P\) into the form of \(h\) consecutive disjoint adjacent transpositions followed by fixed points. [explore.py](explore.py) tries each \(0\le h\le\lfloor n/2\rfloor\), generates all involutions \(Q\) recursively by choosing the partner of the smallest remaining label, and enumerates all permutations \(S\) subject to the displayed inequalities. Exact integer elimination gives the following counts.

| n | admissible pairs P,Q | triples P,Q,S | nullity 2 | nullity above 2 |
|---:|---:|---:|---:|---:|
|4|13|32|0|0|
|5|18|32|0|0|
|6|108|4880|16|0|
|7|204|33408|0|0|

Each of the sixteen exceptional kernels is spanned by the constant vector and one nonconstant integer solution. The script obtains the latter by rational elimination, clears denominators, verifies all its equations, and reconstructs twice the coordinates. It translates the smallest first coordinate to zero and divides both coordinates by their joint gcd. In every case the resulting two multisets, up to interchange and horizontal reflection, are the positive and negative supports of \(F\) above. Reflection brings no extra case because \(X^{11}F(X^{-1},t)=-F(X,t)\). Adding a constant to the solution simply translates the first coordinate. Scaling the solution scales both coordinates. Lattice points force the translated left endpoint and the scale to be integers since the normalized first coordinates include 0 and 1. Symmetry in the second coordinate allows the scale to be taken positive after reflection. This proves the assertion. The script also checks the five projection identities of \(F\), including slope zero.

Run `python3 -I jones-moment-27/explore.py` from the Detection_10 directory with assertions on. A separate initial calculation quotienting the pair of involutions by their alternating paths and cycles and by interchange left 8, 4, 292, 900 triples in order, with just two nullity-two cases, both at six. The recorded script uses the larger enumeration so no graph classification is needed.

### Sharpness of the formal bounds and remaining gap

The projection conditions admit \(F\) itself. They also admit
\[
 G=(X-t)(X-t^{-1})(X-t^2)(X-t^{-2}),
\]
of norm 16 with \(G(1,t)\ne0\). Thus the bounds 12 and 16 in the respective cases cannot be increased using only integral coefficients, reflection and the four vanishing projections. No knot realization is asserted for either formal example. The method still allows identical HOMFLY polynomials and arbitrarily large differences, so it does not resolve detection.

I compared the frozen revision 86ed386, including the summary in Detection_9, with local jones-moment-01 through 26. Detection_1/JVP_four_braid.tex uses the same four roots, JVP_Whitehead.tex treats at most four columns, and JVP_detection_bounds.tex gives degree constraints with arbitrary support. My initial Alexander substitution gives only \(z^4(z^2+4)\mid\Delta_K-1\), already implied by the vanishing quadratic coefficient and determinant one with normalized sign. The coefficient norm gap and twelve-term classification appear distinct from the results located in the project. I make no priority claim beyond this comparison.
