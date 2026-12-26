# Review of the shorter insertion tangles

**Verdict.** Both bounds in [cost.md](cost.md) check out, including the last two sections of [markers19.tex](markers19.tex) at SHA-256 prefix `e5e74981637d`. For every fixed finite list of the stated tests, the cost per insertion can be taken to be \(p+2q+\ell+q^2+D\) with the prime \(m\) of the construction. For the empty list with determinant one required, \(m=11\) and \(C=18\) work. These are upper bounds on extra diagram crossings. I did not establish optimality. I read [target.md](target.md), the candidate and the manuscript and reconstructed the calculations independently. This review checks substitution into the existing packing argument, taking the supply of sites as given.

At SHA-256 prefix `ca8ca90a109c` I rechecked both final sections and the citation for uniqueness. The revised boundary wording and the direct reference to Theorem 3.3 address both suggestions below.

## Integral boundary map

I use \((a,b)\) for the primitive class \(b x_0+a h\), up to simultaneous sign. The main slope table uses the reverse order. The sign convention is fixed by the crossing in the note. See [Sikora, §§2.1 and 10](https://arxiv.org/pdf/2005.08162#page=19) for the rational slope convention. A turn and then \(j\) horizontal half twists give the determinant-one matrix
\[
 U_j=\begin{pmatrix}j&-1\\1&0\end{pmatrix}.
\]
This applies to the images of the kernel and fiber of any row since the operations change the boundary marking. No assumption that the whole row is rational is needed.

For reduced slots \(a_i/b_i\) with pairwise coprime \(b_i>1\), put \(B=\prod b_i\) and \(A_*=\sum_i a_i B/b_i\). The presentation has \(b_i x_i+a_i h=0\), \(x_0=\sum_i x_i\). The relation matrix has full row rank and maximal minors \(B\) and \(\pm a_i B/b_i\). For any prime dividing \(B\), exactly one slot denominator contains that prime and its corresponding minor is a unit modulo the prime. Thus \(H_1\cong\mathbb Z\) by Smith normal form. In a generator \(z\),
\[
 h=Bz,\quad x_i=-a_i(B/b_i)z,\quad x_0=-A_*z.
\]
These images satisfy the relations and generate by the same divisibility argument. Also \(\gcd(A_*,B)=1\), by reducing the sum modulo every prime dividing \(B\). Hence the boundary surjects and its kernel is \((A_*,B)\). This proves the integral assertion needed for Mayer–Vietoris. The original three-slot argument uses \(A_*=1\). For two slots neither \(x_0\) nor \(h\) need generate individually. In the general two-slot paragraph a precise phrasing is “In a generator \(z\), the boundary classes have images …”.

## General list

The first two slots have \(B=pq\), \(A_*=p-q=\ell q^2+1\). The entire correction matrix is
\[
 U_{q^2}U_{-\ell}U_q=
 \begin{pmatrix}-pq&p-q\\-s&\ell\end{pmatrix}.
\]
It sends the kernel to \((0,-1)\) and the fiber \((1,0)\) to \((-pq,-s)\). The intermediate kernel columns are \((-q^2,p-q)\), \((-1,-q^2)\). Thus the final boundary map sends a transverse generator to a generator of \(H_1\).

At the new test the rescaled bracket of an integer box \([a]\) is \(I+(2^a-1)e/d\). Turning the first box gives a nonzero multiple of \(e\), and its product with the second rotated box vanishes since \(d^2+2^{-q}-1=-1/2+3/2-1=0\). This uses \(2^p=1\) and \(3\cdot 2^{q-1}=1\) in the field. Every further operation preserves the zero vector.

At tests having the chosen period, \(p,q,-\ell,q^2\) can be replaced by \(0,1,2,1\) in the appropriate boxes. The crossing powers and normalization factors agree, including for antiparallel oriented strands, since the changes are multiples of the common even period. The reduced initial tangle \(e+[1]\) is \(e\) up to a curl. The subsequent rational operations send \(\infty\) to \(1,1,0\), so the final normalized evaluations agree with those of \(I\). The optional \(D\) twists disappear by the same argument. Determinant one handles the complex test at \(-1\) as in the note. There are \(p+q\) original crossings, \(q+\ell+q^2\) correcting crossings, and at most \(D\) more.

## Empty list

The fraction path from \(3\) is \(-7/3,10/7,-7/10\). Turning \(-3\) gives \(1/3\). The images of \(x_1,x_2,h\) are \(21z,-10z,30z\), yielding the starting kernel \((-11,30)\). The correction matrix is
\[
 U_{-2} U_1 U_{-2} U_1 U_{-2}=
 \begin{pmatrix}-30&-11\\11&4\end{pmatrix}.
\]
It has determinant one, sends the kernel to \((0,-1)\), and sends the fiber to \((-30,11)\). The intervening kernels are \((-8,-11),(3,-8),(2,3),(-1,2)\).

In the manuscript's rescaled coordinates \((u,v)\) at \(d^2=5\bmod 11\), the first slot after each integer block and then the last turn gives
\[
 (1,7)\longrightarrow(7,7)\longrightarrow(7,0)
 \longrightarrow(0,2).
\]
The second slot gives \((1,6)\longrightarrow(6,5)\). Thus \((u,u+v)\) gives the claimed \((0,2)\) and \((6,0)\). Both coordinates multiply because \(e/d\) is idempotent.

I also checked the raw bracket using \(A=2\) in \(\mathbb F_{11}\), hence \(A^{-4}=9=-2\), \(d=4\). In the basis \(I,e\), a turn swaps entries and multiplication is
\[
 (a,b)(c,f)=(ac,af+bc+4bf).
\]
Using \([1]=(2,6)\) and \([-1]=(6,2)\) gives the two raw vectors \((0,10)\), \((5,7)\). Their product is \((0,50+280)=(0,0)\) modulo 11. The cost is \(3+2+1+3+2+1+2+1+2+1=18\), including the optional last crossing.

## Why the downstream arguments still apply

* Each disk base with two cone orders \(b_1,b_2\) has characteristic \(1/b_1+1/b_2-1<0\). The cover of the base from the kernel of \(C_{b_1}*C_{b_2}\to C_{b_1}\times C_{b_2}\) gives a surface times a circle upstairs. This supplies irreducibility and boundary incompressibility as for three slots. The conjugation model of the row still preserves the fibration, and the center of the group upstairs is the fiber subgroup since the base group is centerless. The new piece has a unique regular fiber slope.
* A twist of \(k\) half turns exchanging the two endpoints of the old horizontal cap when \(k\) is odd acts by \((a,b)\mapsto(a,b\pm ka)\). This is the conjugate of an integer twist by a quarter turn. It fixes the corrected kernel and changes the fiber slope for each \(k\ne0\) here. The two choices therefore always allow a mismatch with a specified adjacent fiber slope. The optional single twist is used only with the empty list.
* For either twist choice, filling by \(e\) gives \(H_1=0\) and filling by \(I\) gives \(\mathbb Z\). By [Lickorish and Millett, p. 350](https://web.math.ucsb.edu/~millett/Papers/1986Millett6LickorishCommMathHelv.pdf#page=2), the respective closures have one and two components. The first excludes an internal closed component, and the second forces the horizontal pairing. Reattaching all the new pieces imposes exactly the original meridian relations. The quotient of the homology of each new piece by the image of the boundary is zero, so no additional homology survives. There is no change to the primeness or recovery arguments.
* The bracket test is unmarked for an **oriented ambient ball**. The two elementary closures have nonsingular pairing since \(d^2-1=-3/2\ne0\). Vanishing is therefore equivalent to vanishing against every exterior. Reparametrizing the boundary permutes those exteriors and any framing factors are units. An actual mirror may fail. Repeating the raw example at \(A=6=2^{-1}\) gives \((7,10)\) for the row and \((6,6)\) after correction before an optional twist. Neither elementary closure then vanishes. The orientation convention in the note matters.
* For the uniqueness sentence following minimality, [Boileau, Maillot and Porti, Theorem 3.3, p. 52](https://mat.uab.cat/~porti/main.pdf#page=52) states precisely the needed uniqueness of a minimal system. Theorem 3.15 is phrased for maximal systems of canonical toric suborbifolds. Citing Theorem 3.3 directly avoids an extra identification.
* The original three-slot proof of eventual nonemptiness remains available. Alternatively, close either **untwisted** corrected two-slot marker by \(e=(1,0)\). Its distance from the regular fiber is \(s\) in the general family and \(11\) in the example. Filling therefore gives Seifert base \(S^2(p,q,s)\) or \(S^2(10,3,11)\), respectively, with negative orbifold Euler characteristic for the chosen parameters. The universal cover is \(\mathbb R^3\) by pulling the fibration back to the hyperbolic plane and unwrapping the circle. Thus the closed cover is irreducible and different from \(S^3\), giving primeness as in the paper. The horizontal evaluation and zero test apply to this closure as well.

The packing, generating function and density deductions use only a uniform upper bound per insertion, so either checked cost can replace the earlier bound for the corresponding test list. This change has no implication by itself for reduced Khovanov rank, global unknot detection, or the possibility of a positive finite number of prime exceptions.
