# Explorer C. Amplification from one ordinary Jones unit

> Preliminary working note. Use transfer.tex for the final statements and proofs.

## Independent route before reading the earlier local papers

I read the target and checked external leads on wrapping and satellites. The following approach was derived before comparing with the project archive.

Write \(P\) for one nontrivial oriented prime factor of a hypothetical knot with \(V=1\). Its Jones polynomial is a Laurent unit by multiplicativity and hence equals 1 by \(V(1)=1,\ V'(1)=0\). Let \(\bar P\) denote its mirror. For \(n\ge1\), set
\[
b_n=\min_{0\le j\le n} c(P^{\#j}\#\bar P^{\#(n-j)}),\qquad
\lambda=\inf_n b_n/n .
\]
These budgets are subadditive and \(b_n/n\to\lambda\), with \(\lambda>0\) by genus additivity and \(c\ge2g\). A minimum diagram on a block of length \(n\) and its total reflection give two different bit strings on one shadow. Put \(r\) copies of the shadow in connected sum. Every one of the \(2^r\) independent block reflections is still a unit with crossing number at least \(rn\lambda\) on a shadow of size \(rb_n\). This works even for amphicheiral \(P\), and has no padding by nugatory crossings. At each fixed positive relative slack the number of successful assignments is exponential in the size, at a possibly slack-dependent rate. The rate stays positive as the slack goes to zero if the infimum is attained. Otherwise there are infinitely many strict record lengths, and every minimizing diagram for each strict record is a prime shadow. Indeed a visible cut would partition the factors with positive block sizes and force a cost exceeding the record. This latter case forces infinitely many *composite* Jones units with strictly subadditive crossing costs and prime minimum shadows. Neither alternative implies infinitely many prime units.

The satellite route is different. Ordinary \(V_P=1\) determines the evaluation of a core and of the empty annulus in the solid torus skein. For winding greater than one one needs further coefficients or a special pattern whose skein class has annular degree at most one but whose wrapping is larger, with trivial image on the unknot. The recent [Ren preprint](https://arxiv.org/abs/2609.11084) concerns wrapping four and degree at most two. That threshold does not supply the required pattern. No conclusion about impossibility follows.


## A sharp count in short intervals of actual crossing numbers

The following argument incorporates the prior work. It measures distinct **oriented types** globally. Put \(q=|\mathcal P|\in\{0,1,\ldots,\infty\}\) for the number of oriented prime units, \(A(s)=\#\{P\in\mathcal P:c(P)\le s\}\), and \(B_n=\#\{K:V_K=1,\ c(K)\le n\}\), including the unknot. Write \(\Delta_{n,s}=B_n-B_{n-s}\). The following statements use no crossing additivity.

**Theorem 1.** For every integer sequence \(s=s(n)\to\infty\) with \(s=o(n)\),
\[
 R_{n,s}=\frac n s\frac{\Delta_{n,s}}{B_n},
 \qquad \liminf_{n\to\infty}R_{n,s}=q.
\]
If \(q<\infty\), the ratios also converge to \(q\) in natural density. Thus for \(0<q<\infty\) some \(v>0\) satisfies \(B_n\sim v n^q\), and
\[
 \Delta_{n,s}\ \ge\ (qv-o(1))\,s n^{q-1}
\]
at every large budget with equality up to \(o(s n^{q-1})\) outside a set of natural density zero. In particular this holds for \(s=\lfloor n^{1/3}\rfloor\). If \(q=\infty\) there is divergence along the full sequence.

**Effective inequality.** For every \(1\le s\le n\), define \(L(s)=\sum_{P\in\mathcal P} c(P)\lfloor s/c(P)\rfloor\), a finite sum of nonzero contributions. Then
\[
 152 n\Delta_{n,s}\ \ge\ L(s)B_{n-s}
                  \ \ge\ \tfrac12 s A(s) B_{n-s}.                       \tag{1}
\]
One may replace \(\Delta_{n,s}\) by the number of **composite** units in that interval if \(B_{n-s}\) is replaced throughout by \(B_{n-s}-1\).

**Proof of (1).** By oriented prime decomposition, the multiplicity vectors \(x\) of units of cost at most \(m\) form a finite set \(F_m\) of size \(B_m\). For each \(P\) of cost \(p\le s\), put \(k=\lfloor s/p\rfloor\). The translate of \(F_{n-s}\) by \(k e_P\) belongs to \(F_n\) since drawings can be joined. The change in the sum of the nonnegative weight \(p x_P\) under translation is \(pkB_{n-s}\). The part entering \(F_n\setminus F_{n-s}\) has at least this weight, since any part leaving the original set only decreases the difference. Summing over \(P\), the weight attributed to each type \(K\) in the interval is at most \(\sum_P c(P)x_P(K)\le152c(K)\) by [Lackenby's Theorem 1.1](https://arxiv.org/pdf/0805.4706#page=1). Also \(pk\ge s/2\). Omitting the zero vector in the starting set forces every image composite and gives the stated refinement.

Consequently \(R_{n,s}\ge 1/(304/A(s)+s/n)\) whenever \(A(s)>0\), settling the infinite case. The case \(q=0\) is immediate.

**Proof for \(0<q<\infty\).** Fix the \(q\) coordinates, put \(C=\sum_P c(P)\), \(D=[0,1)^q\) and \(f(m)=B_m^{1/q}\). The coordinate carries of two points of \(D\) lie in \(\{0,1\}^q\) and cost at most \(C\). Thus
\[
 (F_i+D)+(F_j+D)\ \subseteq\ F_{i+j+C}+D,
 \qquad f(i+j+C)\ge f(i)+f(j).                                       \tag{2}
\]
Here the inequality follows from [Brunn–Minkowski, Gardner Theorem 4.1](https://sites.stat.washington.edu/jaw/COURSES/520s/523/HO.523.20/Gardner.BullAMS.02.pdf#page=8) applied to finite unions of half-open cubes. The linear bound \(f(m)=O(m+1)\) follows from ordinary genus additivity and \(2g\le c\), or from Lackenby's inequality. For any \(j\), iteration gives \(f(n)\ge\lfloor n/(j+C)\rfloor f(j)\) for \(n\ge j+C\). Hence \(f(n)/n\to a=\sup_{j\ge0} f(j)/(j+C)>0\). Take \(v=a^q\).

Crucially, for all \(n\ge h\ge C\),
\[
 f(n)-f(n-h)\ge f(h-C)=(a-o_{h\to\infty}(1))h.                       \tag{3}
\]
The error here is uniform in the upper budget. Mere asymptotic equivalence \(B_n\sim v n^q\) does not give (3).

To check the upper estimate in density, fix \(\eta>0\). For \(\delta\in(0,a)\), choose \(H\) so that (3) gives slope at least \(a-\delta\) on every interval of length at least \(H\). By monotonicity every interval of length \(h\) has increment at least \((a-\delta)h-aH\). Take a large fixed \(M\ge H\). Among \(n\le N\) for which some \(M\le h\le n\) gives slope \(>a+\eta\), choose the largest such \(n\), keep an associated interval \((n-h,n]\) and discard all candidate endpoints it covers. Repeat from the right. The intervals are disjoint, cover all candidate endpoints and have total length \(T\) at least their number of covered integer endpoints. There are at most \(N/M+1\) complementary intervals. Therefore
\[
 f(N)-f(0)\ \ge\ (a+\eta)T+(a-\delta)(N-T)-aH(N/M+1).
\]
The upper density of the bad endpoints is at most \((\delta+aH/M)/(\eta+\delta)\). For the requested sequence \(s(n)\to\infty\) only finitely many \(s(n)<M\) occur. First let \(M\to\infty\), then \(\delta\downarrow0\). This proves density convergence of \((f(n)-f(n-s))/s\) to \(a\). Its liminf is \(a\) by (3). Finally
\[
 R_{n,s}=\frac{n}{f(n)}\,\frac{f(n)-f(n-s)}s
          \sum_{j=0}^{q-1}\left(\frac{f(n-s)}{f(n)}\right)^j .
\]
The last factor tends to \(q\) and the first to \(1/a\) since \(s=o(n)\). This proves the theorem.

**Why the qualification in density matters.** The full-sequence upper bound can fail for a subadditive crossing cost in the formal one-generator monoid, even with the linear lower bound above. Fix an integer \(b\ge 3\). Choose sufficiently large perfect squares \(t_j\) with \(t_{j+1}\ge 16t_j\). Set \(g(k)=\lceil\sqrt{k}\rceil\) for \(k\ge1\), except that on
\[
 I_j=[t_j,t_j+\lfloor\sqrt{t_j}/(2b)\rfloor]\cap\mathbb Z
 \quad\text{set}\quad g(k)=\sqrt{t_j}-b(k-t_j).
\]
Use cost \(c(0)=0\), \(c(k)=bk+\min_{k=\sum u_i}\sum_i g(u_i)\) for positive parts \(u_i\). Concatenation gives subadditivity, and \(bk\le c(k)\le bk+\lceil\sqrt{k}\rceil\), in particular \(k c(1)\le152 c(k)\). For \(k\in I_j\) the singleton part minimizes. Any partition having a part in \(I_j\) already pays at least \(g(k)\) because \(g\) decreases there. All parts \(u<t_j\) satisfy \(g(u)\ge u/\sqrt{t_j}\), directly for ordinary parts and by \(\sqrt{t_i}/2\ge 2 t_i/\sqrt{t_j}\) for \(u\in I_i,\ i<j\). Thus a partition without a part in \(I_j\) pays at least \(\sqrt{t_j}\). The whole interval consequently has identical cost \(n_j=bt_j+\sqrt{t_j}\). For \(s=\lfloor n^{1/3}\rfloor\) the normalized ratio at \(n_j\) is \(\gg n_j^{1/6}\). This is an obstruction to strengthening the argument using these cost axioms alone. No realized knot is asserted.


## Forcing many resolutions on a single prime shadow

A prime shadow here admits no decomposition by a circle in the projection sphere meeting two regular points and separating nonempty sets of crossings. This is a property of the projection. The knots used below are typically composite.

**Two-crossing construction.** For any finite collection of oriented shadows with \(b>0\) crossings in all, there is a reduced prime shadow of \(b+2\) crossings and a fixed choice of signs at the two new crossings, such that every simultaneous assignment of the old signs resolves to the connected sum of the old resolutions.

To check this, join chords of the traversal word by an edge when their endpoints alternate. First split into summands with connected interlacement graphs. Indeed if the graph is disconnected, select one component. An outside chord has both ends in the same cyclic gap between visits of the component. Otherwise it would split that component into two nonempty subfamilies with no interlacement between them. A nonempty gap gives an internally paired interval of visits. Its arc and the complementary arc are disjoint except at the cut points. A small regular neighborhood of the former, filling complementary regions away from the latter, exhibits a diagrammatic connected sum. Recurse. This step is independent of the signs. The argument is also in [the archived count](https://github.com/crypsis3301/Jones-Vassiliev-Polynomial/blob/1cef0bf04425265b9c0c4023190469d831350e9f/Detection_4/jones-unit-counts.tex#L1043).

In each component choose distinct edges incident to one common face, for example on either side of a corner with distinct edges. Such a corner exists also in a one-crossing shadow. Mark a point on each edge, called the entry and exit. The two portions of the traversal between the marks each contain a visit, and some chord has one end in each portion. Otherwise the connected interlacement graph would split. Form an oriented connected sum from the exit of one component to the entry of the next, matching the chosen faces on the same side of the oriented edges. This is possible by turning the incoming diagram over in three-space when necessary, which reflects the projection and interchanges over and under, preserving writhe signs and oriented types. In a sphere description remove small disks about the two points and glue boundary circles reversing their orientations, matching incoming to outgoing ends. The selected faces merge, so the first entry and last exit still share a face. In traversal order the segment between these remaining marks contains one of the two portions of each component. Draw a Reidemeister II pair along an embedded arc of that common face between the two marks. Each new chord interlaces at least one chord of each component, hence the whole graph is connected. A visible connected sum would disconnect it and a nugatory crossing would be isolated. The prescribed pair of signs cancels by Reidemeister II irrespective of every old sign, proving the construction.

**Theorem 2.** Suppose \(P_1,\ldots,P_d\) are any \(d\ge1\) distinct oriented prime units, \(p_i=c(P_i)\), \(C_d=\sum_i p_i\). For \(n\ge s\ge C_d+2\), set \(r=\lfloor(s-2)/C_d\rfloor\). On a single reduced prime shadow with exactly \(n\) crossings, keep all but at most \(r C_d\le s-2\) signs fixed. There is a unit \(H\) for which, simultaneously for all \(k\in\{0,\ldots,r\}^d\setminus\{0\}\), the types
\[
 K_k=H\# P_1^{\#k_1}\#\cdots\#P_d^{\#k_d}
\]
are distinct, satisfy \(n-s<c(K_k)\le n\), and each occur on at least \(\prod_i\binom r{k_i}\) assignments of the remaining signs. Thus there are at least \((r+1)^d-1\) distinct types and \(2^{rd}-1\) successful assignments. For fixed \(d,P_i\) and growing \(s\), at least \(\gg_{P_1,\ldots,P_d}s^d\) distinct types have individually \(2^{\Omega_{P_1,\ldots,P_d}(s)}\) assignments each.

**Proof.** Among the finitely many units through crossing budget \(n-s\), choose \(H\) with the greatest number of nontrivial prime factors with multiplicity. For every nonempty unit product \(J\), \(c(H\# J)>n-s\) by maximality. This avoids any monotonicity assumption on crossing number. In particular \(b=c(H)>n-s-p_1\). Use a minimum diagram of \(H\) and \(r\) minimum copies of each \(P_i\). Add \(n-b-r C_d-2\) individual one-crossing unknot shadows, a nonnegative number less than \(C_d+p_1\), to achieve the exact budget after the two-crossing construction. Fix the core, extra crossings and the new cancelling pair. On each copy independently choose its given unit resolution or a descending unknot resolution. The two differ because \(P_i\ne U\). Choosing exactly \(k_i\) of the former among the copies of \(P_i\) gives the binomial count. Prime decomposition separates the multiplicities even if \(H\) contains these same primes. Taking \(r/3\le k_i\le2r/3\) gives the final assertion by \(\binom rj\ge(r/j)^j\) for \(1\le j\le r/2\) and symmetry.

**A face of the sign cube.** With any one prime unit \(P\) of cost \(p\), the same argument yields a second variant. Take \(H\) as above, attach a single minimum \(P\) and \(n-c(H)-p-2\) one-crossing unknot shadows, and apply the two-crossing construction. For \(s\ge p+2\) this gives an entire face of dimension at least \(s-p-2\) all representing the same unit of cost \(>n-s\), on a reduced prime shadow. Here individual bits really are arbitrary. They encode curls exposed by the fixed Reidemeister II cancellation. In contrast, the binomial multiplicity in Theorem 2 arises from changing the number and placement of nontrivial factors. Both constructions lie strictly outside exact minimality.


**How many types have the simultaneous amplification?** Assume $n\ge s\ge p+2$ with $p$ defined below. Fix \(P\) and put \(p=c(P)\), \(r=\lfloor(s-2)/p\rfloor\). Partition the unit types through \(n-s\) according to the entire multiplicity vector off \(P\). In each nonempty class use as \(H\) the member with greatest \(P\)-multiplicity. Then \(c(H\#P^{\#j})>n-s\) for every \(j\ge1\). Thus Theorem 2 with \(d=1\) works separately for each class, with disjoint output sets of types. Each initial class has size at most \(1+152(n-s)/p\) by Lackenby's bound. Hence the number of distinct types obtained with \(r/3\le j\le2r/3\) is at least
\[
 \frac{B_{n-s}}{1+152(n-s)/p}\,
 \#\{j\in\mathbb Z: r/3\le j\le2r/3\}.
\]
For finite positive \(q\), \(s\to\infty\), \(s=o(n)\), this has order \(s n^{q-1}\). By Theorem 1 a positive fraction of all interval types therefore admit the simultaneous amplification at a set of budgets of density one. The shadow is shared within each class and may vary between classes.

## Comparison and stopping point

* At baseline 1cef0bf, [Trial 11](https://github.com/crypsis3301/Jones-Vassiliev-Polynomial/blob/1cef0bf04425265b9c0c4023190469d831350e9f/Detection_5/jones-trial-11/doubling-review.md) already uses Brunn–Minkowski for fixed dilations. [The interval paper](https://github.com/crypsis3301/Jones-Vassiliev-Polynomial/blob/1cef0bf04425265b9c0c4023190469d831350e9f/Detection_6/jones-intervals.tex#L236) already uses last feasible powers in separate classes. The subsequent contributions here are the sharp short-interval lower and density law, the direct weighted translation inequality, and simultaneous realization on prime shadows.
* The [moment bound](../jones-moment-01/moment.tex) at 9.456 is an upper count. Nothing here improves that base. At \(s=\lfloor n^{1/3}\rfloor\), [the shadow estimate](../jones-moment-02/shadows.tex) allows far more than \(2^{\Omega(s)}\) assignments. Theorem 2 may fix almost all signs, far outside the frozen-sign hypothesis there. A cancelling pair also precludes exact minimum diagrams among our chosen assignments. No estimate for the ratio among minimum resolutions follows.
* [Trial 16](https://github.com/crypsis3301/Jones-Vassiliev-Polynomial/blob/1cef0bf04425265b9c0c4023190469d831350e9f/Detection_6/jones-trial-16/satellite.md) already explains the satellite obstruction. A lone ordinary Jones unit does not in these arguments supply a second twist value or eliminate the unknown higher colors. All unconditional amplifications above use the free monoid and can coexist with a single hypothetical prime. The results exclude no individual knots beyond previously known tests and settle neither detection nor finiteness.
