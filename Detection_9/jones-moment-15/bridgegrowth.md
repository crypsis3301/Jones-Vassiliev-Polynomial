# Exponential Mahler measure on exponentially many distinct traces

This extends [the braid theorem](bridge.md). Under its same unfaithfulness hypothesis, **all** the exponentially many distinct third-color polynomials counted there may be required to satisfy $\log M(J_3)\ge cN$, after reducing $c=c(m,P)>0$. Thus even on hyperbolic knots of a single exact braid index and a single ordinary Jones polynomial, (Q) would fail by an exponential factor. The kernel hypothesis remains open.

The proof uses the following general lemma. It treats a rational linear functional, which allows simultaneous contributions of several representations and both normalizing factors and satellite coefficients. It does not require a positive trace, positivity of any coefficient or simple eigenvalues.

## A lemma for a matrix coefficient

Let $K=\mathbb Q(z)$ and $F=\overline K$. Use a finite nonempty alphabet of matrices $\mathcal D\subset GL_d(K)$, write $R(w)$ for the matrix of a positive word in these letters and include the empty word. Fix a $K$-linear functional $L$ on matrices and put $f(w)=L(R(w))\in K$. Write $m(f)=\int_0^{2\pi}\log|f(e^{i\theta})|\,d\theta/(2\pi)$ for a nonzero rational function. Assume the following.

1. Every word matrix has characteristic polynomial in $\mathbb Z[z^{\pm1}][X]$, specializing at $z=1$ to $(X-1)^d$.
2. The $F$-span $A$ of the word matrices is semisimple, hence a direct product of full matrix algebras over $F$.
3. On some simple factor $D=\operatorname{End}(U)$, the extension of $L$ is nonzero. For the projection $\rho$ to that factor, $\det\rho(R(w))=1$ for all words. For some $\alpha>1$ and all sufficiently large $l$, the number of distinct $\rho(R(w))$ for words of length $l$ is at least $\alpha^l$.

**Lemma.** For some $a>0$ and every sufficiently large integer $n$, there are at least $\exp(an)$ distinct values $f(w)$ with $an\le |w|\le n$ and $m(f(w))\ge an$.

### 1. A word with an expanding eigenvalue

Some word $h$ has an eigenvalue on $D$, possibly after replacing $D$ by a Galois conjugate over $K$, whose absolute value exceeds one on an open nonsingular arc of the unit circle. To prove this, suppose every eigenvalue on every conjugate block has absolute value at most one at all regular points on the circle, for every word. Statements about algebraic functions here and below concern all complex branches. Equivalently take a common splitting field and all its embeddings into local meromorphic germs away from the finite exceptional sets for the given word. The conjugate blocks remain active, because $R(w)$ and $L$ are defined over $K$.

Let $t_w=\operatorname{tr}(\rho(R(w)))$. It is a sum of a subset, with multiplicity, of the $d$ eigenvalues of the original word matrix, since the given representation of $A$ is faithful. Its minimal polynomial over $K$ has bounded degree, at most $2^d$. Its coefficients belong to $\mathbb Z[z^{\pm1}]$ by integrality and integral closedness. Every coefficient has Laurent exponents bounded in absolute value by $C(|w|+1)$. In fact the characteristic coefficients of $R(w)$ have poles of order $O(|w|+1)$ at $0,\infty$, by multiplying a finite alphabet of rational matrices. The monic equation gives the same order bound on each eigenvalue, with valuations normalized on $K$. The bound survives sums and symmetric polynomials of bounded degree.

All conjugates of $t_w$ have absolute value at most $d$ on the circle at regular points. Hence every Laurent coefficient polynomial of its minimal polynomial is uniformly bounded there, with a bound depending only on $d$. By continuity this extends over the exceptional points. Parseval and integrality give bounded support size and bounded integer coefficients. Only polynomially many minimal polynomials, and therefore trace values, can occur on words of length at most $l$.

Choose finitely many test words whose projections span $D$. The traces $t_{wv}$ as $v$ ranges over these tests determine $\rho(R(w))$ by nondegeneracy of the ordinary matrix trace pairing. This contradicts exponential growth. Thus fix an expanding word $h$ and an active conjugate factor as claimed. Conjugating preserves the growth and determinant hypotheses. Continue to write $D,\rho$ for this choice.

### 2. Keeping all needed eigenvalues in the trace

Let $G$ be the Zariski closure of the positive word matrices in $GL_d(F)$. It is an irreducible algebraic group spanning $A$. Here are the details. For any word matrix $T$ its eigenvalues reduce to one at any extension of the valuation at $z=1$ by hypothesis 1. Hence no two distinct Laurent monomials **in their evaluated values** have a root of unity as quotient. Indeed the quotient reduces to one and a nontrivial constant root of unity cannot do so in characteristic zero.

Every regular function on $GL_d$ evaluated at $T^j$ is an exponential polynomial $\sum_i p_i(j)\mu_i^j$ for $j\in\mathbb Z$, by Jordan form, where the $\mu_i$ are distinct nonzero products of eigenvalues with integral powers. Such a function vanishing for $j=0,b,2b,\ldots$ with $b>0$ vanishes at all integers, since the $\mu_i^b$ are still distinct. This uses linear independence of exponential polynomials with distinct bases, obtained by applying powers of the shift minus each unwanted base. The closure is multiplicatively closed by continuity, and the assertion for $b=1$ puts all word inverses in it. Thus it is a group. Its identity component has finite index, hence contains some $T^b$ for each $T$. The same assertion puts $T$ in that component. Therefore $G$ is connected, and is irreducible since a connected algebraic group over an algebraically closed field is irreducible.

Write $T=R(h)$. For each distinct eigenvalue $\lambda$ let $P_\lambda$ be its generalized spectral projector in $A$, a polynomial in $T$. For $s\in F$ put
\[
 C_\lambda(s)=P_\lambda\sum_{j=0}^{d-1}\binom{s}{j}(T/\lambda-I)^j.
\]
Then $T^k=\sum_\lambda\lambda^k C_\lambda(k)$ for positive integers $k$. Call a simple factor active if $L$ is nonzero on it. Use $\Lambda$ for the distinct eigenvalues present in at least one active factor. All other terms vanish after applying $L$ to $X T^k Z Y$ for any $X,Z,Y\in A$.

For each $Z\in G$ and $s\in F$, consider pairs $X,Y\in G$ satisfying
\[
 L(X C_\lambda(s) ZY)\ne0\qquad(\lambda\in\Lambda).                \tag{1}
\]
These pairs form a nonempty open subset of $G^2$. For a given $\lambda$, the matrix $C_\lambda(s)$ is nonzero in an active factor because on its generalized eigenspace it is identity plus a nilpotent operator. Multiplication by the unit $Z$ preserves this. The two-sided multiples in $A$ span an ideal containing that factor. Since $G$ spans $A$, the separate test is nonempty, and irreducibility handles the finite intersection.

One can choose finitely many pairs $(X,Y)$ of positive word matrices satisfying (1) whose tensors $X\otimes Y$ span $A\otimes A$. Indeed positive word pairs in this open subset are dense in $G^2$, so any linear functional annihilating all the indicated tensors vanishes on all $X\otimes Y$ for $X,Y\in G$. Each such finite list still works on an open neighborhood of $(Z,s)$, since only finitely many nonvanishing conditions vary. By quasi-compactness of $G\times\mathbb A^1$ we obtain a **fixed finite collection of lists** covering every $(Z,s)$. Fix representative words $x,y$ for their pairs once and for all.

For any one list and any fixed positive integer $k$, the tuple
\[
 \big(f(xh^k w y)\big)_{(x,y)\ {\rm in\ the\ list}}
                                                               \tag{2}
\]
determines $\rho(R(w))$. If two tuples agree then $L(XT^k(R(w)-R(w'))Y)=0$ for all $X,Y\in A$ by spanning. A nonzero difference on $D$ would contradict activity there since $T$ is invertible. Nonvanishing (1) is needed for the size estimate, independently of this recovery argument.

### 3. Varying coefficients and convergence in the annulus

Fix any sequence $k\to\infty$ and words $w$ with $l=|w|=o(k)$. For each $(R(w),k)$ use any valid list, and choose any pair from it. We have a rational function
\[
 F_k(z)=f(xh^k w y)=\sum_{\lambda\in\Lambda} b_{\lambda,k}(z)\lambda(z)^k,\qquad
 b_{\lambda,k}=L(X C_\lambda(k) R(w)Y)\ne0.                   \tag{3}
\]
All coefficient functions lie in a *fixed* finite extension of $K$, chosen to contain the eigenvalues of $T$. We give details for controlling the logarithm of each coefficient without any uniform separation assumption on its roots.

Take a bounded annulus $\mathcal B$ centered on the unit circle, with closure disjoint from zero. The fixed algebraic functions in this proof have only finitely many branch points, zeros and poles there, ignored in area integrals. Choose a nonzero fixed $H\in\mathbb Z[z^{\pm1}]$ clearing every entry of the finite alphabet into $\mathbb Z[z^{\pm1}]$. The entries of $H^l R(w)$ have degree bounds $O(l+1)$ in either direction and coefficient mass $\exp(O(l+1))$ as an upper bound. By (3), after multiplying $b_{\lambda,k}$ by $H^l$ and one further fixed Laurent polynomial $B\ne0$, the result $b'$ is a sum of boundedly many terms, each a fixed algebraic function integral over $\mathbb Z[z^{\pm1}]$ times an integer Laurent polynomial of degree bounds $O(l+1)$ and coefficient mass at most $\exp(O(l+1+\log(k+1)))$. To see this, expand the binomial polynomials in $k$ and clear their fixed denominators, the entries of $L$ and the fixed algebraic constants in the matrices by a common multiplier. Any element algebraic over $K$ becomes integral after multiplication by a suitable nonzero element of $\mathbb Z[z^{\pm1}]$ by clearing its equation.

All conjugates of the integral fixed functions are bounded on this annulus by their monic equations. Thus every conjugate of $b'$ has $\log^+$ bounded by $O(l+1+\log(k+1))$ there. Its field norm is a nonzero integer Laurent polynomial, with exponents $O(l+1)$ in absolute value by the same pole bounds at zero and infinity. Its negative logarithm has positive part of area $L^1$ norm $O(l+1)$. Indeed discard the monomial and use a leading coefficient of modulus at least one, bounding by a sum of $O(l+1)$ functions $\log^-|z-\xi|$ over the roots, plus the monomial contribution. Each function has uniformly bounded $L^1$ and $L^2$ norm on the annulus, by integration in a unit disk about $\xi$. A single conjugate's $\log^-$ is bounded by the norm's $\log^-$ plus the sum of all other conjugates' $\log^+$. Dividing back by $B H^l$ now proves
\[
 \int_{\mathcal B}\big|\log|b_{\lambda,k}(z)|\big|\,d{\rm area}(z)
       = O(l+1+\log(k+1))=o(k) .                              \tag{4}
\]
This bound holds for any measurable choice of branches, by the uniform estimates or by summing over the finitely many choices.

The ratio of distinct eigenvalues of $T$ cannot be constant, since every eigenvalue specializes to one at $z=1$. On local analytic branches, the equal-modulus loci of distinct eigenvalues therefore have area zero. Define
\[
 g(z)=\log\max_{\lambda\in\Lambda}|\lambda(z)|.
\]
One uses compatible branches from a common splitting field. The union of active spectra is invariant under Galois conjugation, so the maximum is unambiguous. Moreover $g\ge0$ almost everywhere, since the determinant of the selected active factor is one. On a fixed rectangle $z=e^{t+i\theta}$, $|t|<\eta$ and $\theta\in I$ for some $\eta>0$ and interval of positive length, one has $g\ge\delta>0$ by the expanding eigenvalue from Step 1.

We claim that $k^{-1}\log|F_k|\to g$ in area $L^1$ on $\mathcal B$. First, from every subsequence, (4) gives a further subsequence on which all normalized coefficient logarithms converge to zero almost everywhere. At points of unique dominant modulus the largest term in (3) then dominates exponentially, proving the logarithmic limit almost everywhere along that further subsequence. In particular $F_k$ is nonzero for all sufficiently large $k$, since otherwise the argument on a zero subsequence is contradictory. We have proved convergence in measure.

For uniform integrability, the rational function $F_k$ becomes an integer Laurent polynomial after multiplying by a fixed nonzero multiplier for $L$ and the power of $H$ corresponding to the full word length $O(k)$. The numerator has degrees $O(k)$ in either direction and coefficient mass at most $\exp(O(k))$. Its $\log^+$ is $O(k)$ on $\mathcal B$, and its $\log^-$ has $L^2$ norm $O(k)$ by the same root argument. The denominators contribute $O(k)$ in $L^2$ as well. Thus the normalized logarithms are bounded in $L^2$, proving the claimed $L^1$ convergence.

### 4. Returning to the circle and counting

Set
\[
 u_k(t)=\frac1{2\pi k}\int_0^{2\pi}\log|F_k(e^{t+i\theta})|\,d\theta .
\]
These functions have a common Lipschitz bound $C$ near zero. Factor the numerator and denominator above and apply Jensen's identity for each factor $z-\xi$, whose mean is $\max(t,\log|\xi|)$. The total degrees and monomial shifts are $O(k)$, uniformly whenever $l\le k$. For every sufficiently small fixed $\epsilon>0$, the average of $u_k(t)$ over $[-\epsilon,\epsilon]$ has limit at least $b=\delta |I|/(2\pi)>0$ by area $L^1$ convergence, since the area density in these coordinates is bounded above and below. Choosing $C\epsilon<b/4$ shows
\[
 \liminf_{k\to\infty} k^{-1}m(F_k)\ge 3b/4 .
\]
All constants are independent of the sequence $l=o(k)$ and the valid choices of lists and pairs. It follows that there exist $\epsilon_0>0$ and $k_0$ such that for **all** $k\ge k_0$ and $l\le\epsilon_0 k$, every entry of any valid tuple (2) is nonzero and has $m\ge bk/2$. Otherwise, taking $\epsilon_0=1/j$ and $k_0=j$ would give a contradictory sequence with $l=o(k)$.

Take $l=\lfloor\epsilon_0 k\rfloor$. Choose words $w$ of length $l$ realizing the $\alpha^l$ or more distinct projected matrices. Assign each a valid list. One of the finitely many lists handles at least a fixed fraction of them. Its tuples are all different by (2). Their coordinates therefore include exponentially many distinct rational functions, since the list size is fixed. All these words have lengths between $k|h|$ and $k(|h|+\epsilon_0)+O(1)$, with $h$ nonempty. Taking $k$ to be the largest integer with this last upper bound at most $n$ proves the lemma.

## Application to the braid theorem

Use the finite alphabet $D_k=p^k S$ constructed in Sections 3 and 4 of [the braid theorem](bridge.md), fixing its padding exponent once and for all. Represent letters by the direct sum $R$ of the multiplicity representations on $X_2^{\otimes m}$. These have rational models over $K=\mathbb Q(z)$, taking $z$ to be a suitable fractional power of the Jones variable. For example take the kernels of the raising operator on the individual weight spaces in the generic tensor model. The action on the highest-weight vectors in each weight is the corresponding multiplicity representation. The $R$-matrices, the quantum trace weights and the fixed factor converting the trace on the closure of $w\gamma$ to $J_3$ all belong to this field. Choose $L$ including this factor. Substitution of a positive integer power in a Laurent polynomial preserves $m$.

The fundamental braid operator has a Laurent integral model. One can also use the ordinary Temperley–Lieb algebra with its diagram basis, where left multiplication by an elementary crossing or its inverse has Laurent integral entries in the bracket variable. Its characteristic polynomial annihilates the braid element by faithfulness of the regular action, hence annihilates its image on tensor powers. Color three on each strand is a summand of its two-parallel, preserved by the cabled braid. Thus each eigenvalue on the colored multiplicity spaces is integral over $\mathbb Z[z^{\pm1}]$. The characteristic coefficients are rational in $z$ and integral, hence Laurent integral. All alphabet words are pure and specialize to identity at the classical parameter. Equivalently their two-parallel fundamental braid actions specialize to identity, so all eigenvalues reduce to one. This gives hypothesis 1.

The span equals $A$ of Section 2 because $D_k$ already spans it, giving hypothesis 2. The active factor there satisfies the exponential growth assumption by Section 3. Its determinant is one. Indeed it occurs isotypically on some $W_j$ where all exponent-zero braids have determinant one. So the determinant on the simple factor is a root of unity, and every eigenvalue of every letter reduces to one at the classical parameter. This proves hypothesis 3.

The lemma supplies exponentially many different polynomials $J_3$ of logarithmic measure at least $an$, on words with $an\le |w|\le n$. The geometric proof in Section 4 applies to every such positive word. In the crossing budget $N$ take $n=\lfloor(N-C_0)/C_1\rfloor$ in the notation there. All the conclusions of the braid theorem follow with the stated strengthening.

## Scope

The same proof works with any fixed rational linear combination of quantum traces for which a semisimple algebra and an active simple factor with the three indicated properties have been established. The claim for a new linear functional requires checking activity after combining contributions from isomorphic simple types. These can cancel. Exponential growth or activity in another representation alone does not license that step. No representation with a nontrivial generic fundamental kernel is supplied here. The matrix lemma is unconditional.
