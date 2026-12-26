# Counting audit of fixed-fields.tex

I checked §§1 and 6 of the draft with SHA-256 prefix `8a772f7ea49e` against target.md, I and the specified revision of II. The implications check out given the pair theorem and the marker construction. The proofs of the pair classification and the word lemma are outside this audit.

## From systems to counts

* The displaced admissible systems in II §2 are exactly the systems counted by \(d_k\). One can choose one minimum diagram per oriented type. I §6.1 needs the trivial side of each twice-punctured sphere to contain no site, which follows from admissibility. The new covers satisfy the assumptions for I §§6.2–6.3, including a negative Euler characteristic base, distinct available fiber slopes and the old meridian kernel. In I §6.4 nonvanishing is needed only to locate the inserted pieces. Once the subset is supplied, the simultaneous affine extensions recover the entire system, as in II §6.1.
* The two closure pairings give a matrix with unit determinant in \(E\) because \(d^2-1\in k^\times\). Thus changing the marking preserves zero in the entire algebra. The ordinary coefficients in each qualifying ball belong to \(\mathfrak m\mathcal R\), and products from \(l\) disjoint balls belong to \(\mathfrak m^l\mathcal R\). Taking the coefficient of \(1\) in the free basis contracts this to \(\mathfrak m^l\). In particular no separability or Hensel lifting is required.
* For a failing input, at most \(h-1\) other qualifying terminal pieces survive restoration, even when a pillow is shared, by shrinking in collars. Hence at most \(\binom{k+h-1}{k}\) possible subsets account for each oriented output at fixed \(k\). Outputs for different sizes may overlap.
* As a direct arithmetic check for the 14-crossing example, in \(\mathbb F_2[A]/(A^{12}+A^4+1)\) the two raw box vectors in the ordinary basis are \((A^5+A,A^3)\) and \((0,A^6+A^2)\). Their product vanishes using \(e^2=(A^2+A^{-2})e\). Applying \((a,b)\mapsto(ja-b,a)\) to the kernels and fibers recovers all four listed final slopes and costs \(14,14,17,17\).

## Rates and scope

Summing only \(k=1,2\) costs \(h+\binom{h+1}{2}\le 2h^2\). For \(M=\lfloor c\sqrt{\log_2 N}\rfloor\), \(bc^2<1\), the logarithm of the exceptional count is at most \(\exp((\log N)^{bc^2})=o(N)\). II Lemma 12 applies to the fixed list \(S\) alone. Consequently the implied constant and threshold are independent of the additional field and \(h\), with the field cost confined to the denominator shift. In particular \(h=1\) gives the target fixed shift, including \(28\) when \(S\) is empty.

For the moving collection, at most \(O(Y_X^2)=(\log_2 X)^{o(1)}\) evaluations suffice. The shared exceptional budgets cost \(O(C_X/\log_3 X)\) by telescoping, with no factor for the number of ideals. Elsewhere the union costs \((\log_2 X)^{2\delta+\eta-1/2+o(1)}\). Both rates follow. Rational specialization gives the stated one-way implication by evaluation into \(\mathbb Z_{(p)}\). To avoid ambiguity in the abstract, specify each fixed finite product of eligible prime powers.

Both numerical sequences establish the stated logical distinctions. The strip identity leaves the last \(s\) crossing levels uncontrolled. No pointwise equal-budget conclusion, absolute finiteness, unknot detection or Khovanov rank estimate follows.
