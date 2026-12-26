# Simultaneous version of the matrix lemma

The [single-functional proof](bridgegrowth.md) extends to a finite list of rational linear functionals. This allows joint lower bounds without an independence assumption on the different representations.

Keep its notation, characteristic-polynomial hypothesis and semisimplicity hypothesis. Let $L_1,\ldots,L_s$ be linear functionals over $K=\mathbb Q(z)$, $s\ge1$, with $f_i=L_i\circ R$. For each $i$ choose a simple factor $D_i$ on which $L_i$ is nonzero and the determinant of every word matrix is one. Choices may repeat. Suppose that for some $\alpha>1$ and every sufficiently large $l$ there are at least $\alpha^l$ words of length $l$ with **each** projection to $D_i$ separately injective on this set.

**Claim.** For some $a>0$ and every sufficiently large $n$ there is a set of at least $\exp(an)$ words of lengths between $an$ and $n$ on which **each** $f_i$ is separately injective, nonzero and satisfies $m(f_i)\ge an$.

## Finding a common expanding word

Step 1 of the single-functional proof supplies a nonempty word $h_i$ with an expanding eigenvalue on $D_i$, after conjugating the chosen factor over $K$ if needed. The joint injectivity hypothesis is preserved. Put $T_i=R(h_i)$. Use the same group $G$ and generalized spectral functions $C_{i,\lambda}(v)$ as in Step 2, now for $T_i$. For fixed $j$ let $\lambda_i$ range over the eigenvalues of $T_i$ in $D_j$.

Choose positive integers $e_i$ such that for each $j$ the products
\[
 \mu_{\boldsymbol\lambda}=\prod_{i=1}^s\lambda_i^{e_i}
\]
are distinct for distinct tuples. For a given pair of tuples the bad exponent vectors form a subgroup of $\mathbb Z^s$ of rank strictly less than $s$. Some coordinate quotient is nontrivial and cannot be a root of unity, by specialization at one. A finite union of such proper rational subspaces cannot cover the positive lattice. Distinct products cannot have a constant quotient by the same specialization.

One can choose positive word matrices $X_0,\ldots,X_s$ such that for every $j$ and every tuple in $D_j$,
\[
 \operatorname{tr}_{D_j}
  (X_0 P_{1,\lambda_1}X_1\cdots P_{s,\lambda_s}X_s)\ne0 ,
\]
where the $P$ are the spectral projectors and the trace means the ordinary trace in the selected factor. Indeed the intervening matrices could be chosen in $A$ to connect nonzero eigenvectors cyclically by rank-one maps. Multilinearity and spanning give a nonempty open subset of $G^{s+1}$ for that condition. Use irreducibility of $G$, finitely many conditions and density of positive words.

Consider
\[
 W_k=X_0 T_1^{e_1k}X_1\cdots T_s^{e_sk}X_s .
\]
On $D_j$ its trace is an exponential polynomial with bases $\mu_{\boldsymbol\lambda}$ and polynomial coefficients in $k$ nonzero at $k=0$ by construction. In a complex neighborhood of a point of the expanding arc for $h_j$ one branch of the maximum modulus of the products is at least $\exp(\delta_j)$ for some $\delta_j>0$. Indeed on that branch $T_j$ contributes an expanding eigenvalue and every other factor has an eigenvalue of modulus at least one by the determinant condition. At almost every point of this neighborhood the largest modulus is unique and the nonzero coefficients remain nonzero polynomials in $k$. Thus at such a fixed point the absolute trace in that branch is at least $\exp(\delta_j k/2)$ for every large $k$.

For all large $k$ some eigenvalue of $W_k$ on some conjugate of $D_j$ must expand on a unit arc. Otherwise, along an infinite sequence of $k$, all conjugate traces are uniformly bounded on the circle. The minimal polynomial of the trace then has Laurent coefficients of degrees between $-Ck$ and $Ck$ which are uniformly bounded on the circle, as in Step 1 of the single-functional proof. Every individual integer coefficient is thus bounded. At $z=e^{t+i\theta}$ each such Laurent polynomial has modulus at most $C'(k+1)e^{Ck|t|}$. The root bound for the monic equation gives the same upper estimate up to a fixed factor for every branch of the trace. Choose the previous fixed point so close to the unit circle that $C|t|<\delta_j/4$. This is contradictory. Taking one sufficiently large $k$ works simultaneously for all $j$, with conjugates allowed separately. Fix the resulting word $h$.

## Simultaneous size and separation

Repeat Step 2 of the single-functional proof with $T=R(h)$, imposing (1) for each $L_i$ and its own union of active spectra. This only adds finitely many nonempty open conditions. Put $r=(\dim_F A)^2$. Require lists of $s r$ test pairs such that **any $r$** of their tensors form a basis of $A\otimes A$. For each subset of $r$ positions this is a nonempty open condition by the original spanning argument. The intersection is nonempty by irreducibility of the product of copies of $G^2$. Positive word pairs are dense. The same quasi-compactness argument gives finitely many such lists covering all parameters $(Z,v)\in G\times\mathbb A^1$.

Steps 3 and 4 of the single-functional proof give a common positive lower bound $c k$ on the logarithmic measures for all functionals at every coordinate of a valid list, for every word $w$ of length $l\le\epsilon_0 k$ and $k$ sufficiently large. Take $l=\lfloor\epsilon_0 k\rfloor$ and use the hypothesis to select at least $\alpha^l$ words, with injectivity in each projected block. Retain a fixed fraction on which the list is the same. Call the resulting set $\mathcal W$, of size $M$.

At each test position $p$ take a maximal subset of words $w\in\mathcal W$ on which the $s$ values
\[
 f_i(x_p h^k w y_p),\qquad i=1,\ldots,s,
\]
are each separately injective. Let $B$ be the largest size among these subsets. By maximality every word at every position shares some coordinate $i$ with a selected word there, so that coordinate belongs to a prescribed set of at most $B$ possible values. For each word at least $r$ of the $sr$ positions have the same such index $i$. There are at most $s\binom{sr}{r}$ choices of the index and these positions. For each choice the values at those $r$ positions determine the projection of $R(w)$ on $D_i$, by the tuple recovery argument. That projection is injective on $\mathcal W$. Hence
\[
 M\le s\binom{sr}{r}B^r .
\]
One position gives exponentially many words distinguished separately by every functional. Word lengths are controlled exactly as in Step 4, proving the claim.

## Joint injectivity for the padded braid alphabet

In the [braid argument](bridge.md) use finitely many nontrivial simple factors of the action of the normal subgroup. Include lifts of two free generators and their inverses for each factor in $S$, as well as the identity and spanning letters for the entire algebra. Such factors each admit the proof using Tits in Section 3 of that note. For any fixed common left padding $p^k$, use independent uniformly chosen letters from $p^k S$.

In each projected matrix group a single step has $\ell^2$ operator norm at most
\[
 \rho_0=\frac{|S|-4+2\sqrt3}{|S|}<1 .
\]
The common left factor acts unitarily. The sum of right translations by the four free letters is the adjacency operator of a disjoint union of four-regular trees. On each tree orient toward one end so each vertex has three children and one parent. Summation over the children has norm at most $\sqrt3$ by Cauchy–Schwarz, and adjacency is its sum with its adjoint. Each remaining translation has norm one. Consequently every individual endpoint probability in each projection is at most $\rho_0^l$, by applying the walk operator to a point mass. Greedily select words and discard those colliding with an already selected word in any projection. Each selection discards probability at most $s\rho_0^l$. This gives at least $(s\rho_0^l)^{-1}$ choices, as required.

This extension assumes genuine activity for every functional separately. It alone does not produce a generic Jones braid kernel.
