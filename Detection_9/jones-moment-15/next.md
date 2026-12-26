# Ordinary Taylor data cannot force even the fourth coefficient

I tested a local version of the step left open in [Note 15B](satellite15.tex). Set \(q=e^h\). For every \(D\ge4\) and integer \(s\), actual classical knots realize
\[
 V=1+O(h^{D+1}),\qquad J_3=1+160s h^4+O(h^5).
\]
Moreover, for each fixed \(D,s\), [Note 15A](matrices15.tex) gives a fixed braid index \(m\) and \(c>0\) such that for every sufficiently large \(N\) these conditions hold on hyperbolic knots through \(N\) crossings with at least \(e^{cN}\) distinct third colors, each with \(\log M(J_3)\ge cN\). Both constants may depend on \(D,s\).

**Explicit pair.** Take \(A=\mathrm{K4a1}\), \(B=\mathrm{K11n19}\). Both give \(V=q^{-2}(1-q+q^2-q^3+q^4)\). The derivatives of \(J_3(e^h)\) of orders zero through four are respectively
\[
 (1,0,16,0,1120),\qquad(1,0,16,0,4960).
\]
I reran [table.py](table.py) on these two diagrams. Pipe the following lines to python3 -I table.py 1 in this directory to reproduce the [stored rows](extended.jsonl).

~~~
5 [1,'K4a1',[[4,2,5,1],[8,6,1,5],[6,3,7,4],[2,7,3,8]]]
5 [634,'K11n19',[[4,2,5,1],[10,6,11,5],[8,3,9,4],[2,9,3,10],[11,18,12,19],[7,17,8,16],[17,7,18,6],[13,20,14,21],[15,22,16,1],[19,12,20,13],[21,14,22,15]]]
~~~

For an output coefficient list \(a_i\) with sum one, restore its shift \(b=-\sum i a_i\) by the zero first derivative. The order \(r\) derivative is \(\sum a_i(i+b)^r\). The shifts in color three are \(-6,-16\). Reversing the variable leaves the reported derivatives unchanged.

**Inverse at each order.** By [Habiro, Theorem 5.4, Section 6.4 and Theorem 6.18](https://arxiv.org/pdf/math/0001185#page=40), knots modulo \(C_{D+1}\) form a group under connected sum and agree within each class on finite type invariants through degree \(D\). Choose a knot \(A_D'\) representing the inverse of \(A\) there. In either color the degree \(r\) Taylor coefficient has type at most \(r\). Indeed each switch difference of the normalized crossing operators is divisible by \(h\), since both crossings specialize to the flip and the framing corrections specialize to one. Alternating on \(r+1\) sites gives the required vanishing.

Then \(B\# A_D'\) has the unknot's ordinary jet and third jet \(J_3(B)/J_3(A)\) through degree \(D\). The coefficient difference is \((4960-1120)/24=160\). Take powers and interchange \(A,B\) for negative \(s\). These classes are compatible as \(D\) increases, so the inverse limit of the finite type quotients contains an element with ordinary series exactly one and nontrivial third series. The ordinary polynomial of \(B\# A_D'\) itself has span at least four by multiplicativity.

**Hyperbolic representatives.** Stabilize a representative to an \(m\)-braid \(\gamma\), \(m\ge4\). Insert \(H=\Gamma_{D+1}(P_m)\), the lower central term of the pure braid group. It is normal in \(B_m\) and has zero writhe. Pure matrices specialize to identity, and commutators add orders of agreement with identity. Thus every closure in \(H\gamma\) preserves both jets.

In the notation of Note 15A, \(H\) acts nontrivially on the color-three vacuum multiplicity space \(W_0\). Otherwise the pure image on \(W_0\) would be nilpotent, contradicting irreducibility on every finite-index subgroup proved there and \(\dim W_0>1\) by fusion. Indeed if its nilpotence class is \(r\ge2\), the last lower central term is central, hence scalar by irreducibility, and finite by determinant one. Hence for each element of the penultimate term, commutation with it defines a homomorphism from the pure group to those finite scalars. Its centralizer therefore has finite index and acts irreducibly, so the element itself is scalar. Iterating gives an abelian image, impossible by irreducibility.

Now the central idempotent calculation in Note 15A, “Variation in every ordinary Jones fiber”, applies verbatim. The top sector is trivial on \(H\), the vacuum sector is nontrivial, and the closing permutation is a cycle. The retained trace at \(v=1\) is \(1\) or \(1-(2m-1)\), giving nonconstancy. Apply its growth proposition to \(J_3\).

**Decision.** A proof in the finite type completion alone cannot establish the desired implication. The connected-power equivalences in Note 15B and the common-measure test in [mixed.md](mixed.md) use global information and survive this test. No bound on \(m\) or \(c\) uniform in \(D\) follows. Neither the actual polynomial implication nor (Q) is decided.
