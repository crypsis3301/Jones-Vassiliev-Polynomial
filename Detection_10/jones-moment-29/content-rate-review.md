# Review of the exact-content strengthening

**Verdict.** The proposed argument gives the same rate for \(\operatorname{cont}(V_K-1)=m\) as for divisibility, for every sequence \(m=o(X)\) of fixed radical \(r\mid30\) in each of the four populations. It uses the already checked approximation, collar and row constructions in *modular-growth.tex*. Count only \(V_K\ne1\) when prescribing content. The sieve works with one outer \(F_0\) and does not require that the valid end marking stay fixed.

## Forcing the valuations on the support

Fix the alphabet before sending \(X\) to infinity. If every complete letter, including its residual factors, occurs a multiple of \(m\) times, the product is \(1\bmod mr\). Indeed \(V\equiv1\bmod p\) implies \(V^{p^e}\equiv1\bmod p^{e+1}\) for \(e=v_p(m)\). Keep the final marker and its intact extra copy at modulus \(mr\). If \(3\nmid r\) choose characteristic three for them, so their nonconstant factor excludes \(V\equiv1\bmod3\). Otherwise choose any auxiliary prime outside the support.

Insert a prime \(J_0\) from Theorem 3 with target \(U\), determinant one, content \(m\), and cost \(O(1+\log m)\). Insert the variable annulus letter with child \(X(a)\) at modulus \(mr\). Every permitted slot has through matching and unknot cap, so the child still has unlink filling, nontrivial cap and the identity homology kernel. The figure-eight companion argument in the manuscript gives a prime letter. Keep the connector on the companion side at fixed adjacent ends. This leaves the child intact and makes all exterior joins independent of the slot. The entire result is congruent to \(V_{J_0}\bmod mr\), fixing the content valuation at each prime of \(r\).

## The two possible markings

Fix a balanced word and either marked version of the end ball, even if its seam may fail to be canonical. Include the residual summands in the exterior functional \(L\), normalized using the writhe of the identity filling. Let \(B\) be the cycle factor of the variable child with two ordinary even labels, and put \(D=\operatorname{ord}_1 B=O(1+\log m)\). Write \(h=d^2-1\). The whole polynomial is
\[
 P(a)=L(I)+a Q,\qquad Q=(B/h)(-L(I)+dL(E)).
\]
The identity filling and the child with \(S=I\) both give knots. Thus \(Q=P(1)-L(I)\) belongs to \(\mathbb Z[t^{\pm1}]\). At \(A=1\) the bracket of the \(E\) closure with this normalization is \(1\) or \(-2\). The replacement changes no crossing, so any reorientation leaves writhe parity unchanged. Since \(L(I)(1)=1\), the parenthesis is \(\pm3\). Consequently \(Q\) has order \(D\) at one and leading term \(\pm[z^D]B(1+z)\) in \(z=t-1\). Also \(Q\) is nonzero modulo every prime outside \(3m\), since \(B/h\) has content \(mr\) by Gauss's lemma and the parenthesis is nonzero at \(A=1\) there.

For equal-length binary words \(w\), use the through coefficients
\[
 a_{w,j}=t^{-2j}(1-M+M a_w),\qquad M=(1-t^{-1})(1+t^{-2}).
\]
This is one \(F_0\) followed by a stacked even twist. Since \(a_w(1)=1\), the first two Taylor coefficients are \(1,-2j\). Hence \([z^{D+1}](P(a_{w,j})(1+z)-1)\) is independent of \(w\) and affine in \(j\) with nonzero slope. Each marking forbids at most one \(j\). Choose a common \(j\in\{0,1,2\}\) avoiding both zeros. If a construction uses \(s\) possible markings instead, take \(0\le j\le s\).

## Excluding every other prime

Each of these two nonzero integer coefficients has \(O(X)\) bits. The Jones coefficient mass is at most \(4^X\), every exponent has absolute value at most \(3X/2\), and \(\left|\binom{e}{D+1}\right|\le2^{|e|+D+1}\) also for negative \(e\). Thus only \(O(X)\) primes can divide either coefficient. For a fixed marking and any such prime outside \(3m\), at most one word can give \(P(a_{w,j})\equiv1\). Indeed the difference is \(Q t^{-2j} M(a_w-a_{w'})\), nonzero after reduction by pairwise primitivity. With length \(\lceil2\log_2(X+2)\rceil\), one can avoid all forbidden words for both markings. Now choose the valid marking for that row. The common nonzero coefficient also excludes \(V_K=1\) when \(m=1\).

Reserve \(O(1+\log X)\) crossings for all additional letters and the end marker before rounding the row length to a multiple of the alphabet size times \(m\). The loss is \(o(X)\) for the fixed alphabet. Delete the known extra positions on recovery, irrespective of the chosen slot. The intact marker still bounds readings by \(O(1+X)\), and the original limiting argument applies. The matching upper bound follows from the divisibility count.
