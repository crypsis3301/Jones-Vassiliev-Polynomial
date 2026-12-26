# Independent review of Note 12

I checked the supplied `descent.tex` against `target.md`, taking the simultaneous determinant growth and §§18–24 as given. The terminal criterion and the two-crossing extension hold. I verified the correction to the §16 display in the revised draft.

## §§16–17

Write \(T,O\) for the \(I,E\) closures. Subtract \(\alpha\) times the old bracket equation from \(A^\epsilon\) times the new one. This gives
\[
 h-\alpha F=(-A^3)^{-w}\gamma O,\qquad
 \gamma=A^\epsilon\beta-A^{-\epsilon}\alpha .
\]
The reviewed display had an extra \(A^\epsilon\) on the right. Its removal preserves the estimates.

At \(a=e^{\pi i/4}\), surviving state exponents agree modulo two, so each coefficient and \(\gamma\) is a phase times a Gaussian integer. The bound \(1+2^m|F(a)|\) forces \(\gamma(a)=0\) for large \(n\). Since \(F(a)\) is a nonzero integer and \(\alpha(a)F(a)=h(a)\), both have modulus one. Reducing \(a\) to one modulo two gives coefficients \((1,1)\), identifying the crossing pairing and permitting \(|w'-w|\le m+1\).

The planar caps verify the mod-four assertion. On changing the matching, the cap circle counts change by opposite units, so the internal circle count stays fixed. With unchanged matching it changes by one. Equality of the nonzero evaluations of \(h,\alpha F\) aligns their exponent classes. In \(X=A^4\) the leading Taylor coefficient of the shifted right side at \(-1\) has modulus at least \(|O(a)|\) if \(\gamma\ne0\), since all removed powers of \(A\) have modulus one there. With \(p\) as defined, a state of weight \(A^{m-2b}\) and \(j\) circles times \(A^f\) contributes up to sign \(X^r(X+1)^j\) after shifting, where
\[
 0\le r=(m-2b-2j+f-p)/4\le m+1+B_0/2 .
\]
Hence the total coefficient bound is \(O_K(2^{2m})=o(\Lambda^{n/20})\) uniformly for \(m\le n/30\), since \(\Lambda^3>16\). Thus \(\gamma=0\), \(\alpha F=h\) and \(F=1\). Both planar cap closures are knots with monomial Jones polynomials, hence units. They give the same writhe correction for both relative orientations, which exhausts compatible closures.

## §25 and the converse

Let \(U,L\) be the one- and two-component smoothings, \(W=(-A^3)^w\) for exterior writhe \(w\). At a negative crossing of a unit, \(U\) unknotted and \(\operatorname{lk}(L)=0\) give \(\langle U\rangle=W\), then \(\langle L\rangle=\delta W\), then the switched bracket \(-A^3W\). Conversely if both signs give units, the two equations in \(\langle L\rangle,\langle U\rangle\) have determinant \(A^{-2}-A^2\ne0\), so the same values follow. Hence
\[
 V_U(A^{-4})=(-A^3)^{w-w_U}.
\]
The knot derivative at one forces \(w=w_U\), so \(4\operatorname{lk}(L)=0\) and \(V_U=1\). At a minimum drawing of a least nontrivial unit, \(c(U)<c_*\) makes \(U\) unknotted. That last inference needs the size restriction. Mirror duality and §23 ensure a nonempty maximum \(z_+\) among least units. Persistence increases it on an outgoing edge, proving the criterion simultaneously in every minimum diagram.

## Allowing two extra crossings

Over units with a positive homological degree, \(h=c-3z_+\) is a nonnegative integer by §22. Under the geometric smoothing hypotheses, §23 alone ensures that the switched unit still has positive degree, so it is nontrivial and \(z_+'\ge z_++1\). At a global minimizer of \(h\) this implies \(c'\ge c+3\). Any such switch drawn with at most \(c+2\) crossings instead drops \(h\) by at least one.

The revised §26 can restrict to prime units. Multiplicativity gives a prime unit factor and a mirror if needed supplies positive degree. An eligible crossing places the branched cover of each endpoint among homology-sphere fillings of a knot exterior in \(S^3\) via the unknot smoothing. Thus §20 gives primeness at both nontrivial endpoints, independently of diagram size.

Start at any nontrivial unit of cost \(C\) with positive degree. Iterating these affordable switches terminates. For \(d\) steps, \(c_d\le C+2d\) and §21 gives
\[
 d\le\lfloor C/3\rfloor+\lfloor(C+2d)/3\rfloor-1,
 \qquad d\le C+3\lfloor C/3\rfloor-3\le2C-3 .
\]
Thus a reachable terminal unit has \(c_d\le5C-6\). It need not minimize \(h\) globally. A prime start ensures a prime terminal. Taking \(C=c_*\) without a primality hypothesis also works if no primality is claimed when \(d=0\). The argument excludes the specified geometric switches within budget. It leaves open how to force such a switch and gives no strict descent in crossing number or finiteness of prime units.
