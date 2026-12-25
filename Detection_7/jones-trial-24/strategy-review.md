# Independent check of the two-band construction

The baseline is Jones–Vassiliev revision `1cef0bf` and [Trial 23](../jones-trial-23/RESULTS.md) (manifest prefix `bad36e8d`). I received the proposed construction and the extension to arbitrary finite root orders. I reconstructed the argument below from [direct, §4](direct.md), [growth](growth.md) and [its review](growth-review.md) before seeing the author's text.

**Verdict.** For each finite-type order $n$, finite list of root orders and integer $b\ge1$, one fixed finite group gives multiplicative rank $\gg X^b$ on actual genus-one prime knots of crossing number at most $X$ with Alexander polynomial one, all the prescribed finite-type and ordinary Jones root values of the unknot, and **nonconstant** ordinary Jones polynomial. The implicit constant and group can depend on all three choices. The two-stage refinement below gives **all reduced colors** at the specified roots and $b_{p,d}=1$ at any prescribed finite list of prime levels $p\ge5$ for **every** $d\ge1$. Include those levels among the root orders. This gives no example in the exact fiber in [either question](CONJECTURE.md).

## Cable and roots

Raise $n$ to at least two. Use the pure braid insertion of [direct, §4](direct.md) to get $J$. The squares of the two generator shears generate $\mathrm{SL}_2(\mathbb F_5)$, a perfect group by conjugation by $\mathrm{diag}(2,3)$. Thus the insertion from $\gamma_{n+1}P_3$ can cancel the closing braid on color differences. Invariance of the alternating sum fixes the remaining translation, yielding nonconstant Fox 5-colorings. Hence $5\mid\det J$, so $V_J-1\ne0$. Let $M$ be a common multiple of the prescribed orders. Choose a prime $r>3$ prime to $M$ and a primitive $r$-th root $z$ with $V_J(z)\ne1$, possible since a nonzero Laurent polynomial has finitely many nonzero roots. Choose $w\ge2$ divisible by $M$ with $2w\equiv1\bmod r$.

Write $K=C_w(J)$, with one meridional turn. Put $U_j=[j]J_j$ for the unreduced color and $U_{-j}=-U_j$. For odd $a>0$ the [Kalfagianni–Tran formula (3)](https://arxiv.org/pdf/1501.01574#page=19) gives
$$
 U_a(K)=t^{w(a^2-1)/4}
 \sum_{k=-(a-1)/2}^{(a-1)/2}t^{-k(wk+1)}U_{2wk+1}(J).
$$
At $t^M=1$ the absolute input indices are $\pm1$ modulo the order, so the first factor of the [cyclotomic expansion](../jones-trial-23/spectrum.md#2-two-consequences-of-boundedness) gives reduced value one. Substituting $U$ for $J$ yields $U_a(K)=[a]$ there, even at $[a]=0$.

At $z$ the color $a=3$ has a surviving middle term $z^{2w}$. Subtract the formula for the unknot. The index $2w-1$ has dimension zero and $2w+1$ has the same reduced evaluation as $2$ by the same cyclotomic factors. Thus
$$
 [3](J_3(K;z)-1)=z^{w-1}[2w+1](V_J(z)-1)\ne0 .
$$
In particular $K$ is nontrivial. This computation only identifies the **difference** up to a nonzero factor.

Let $P(H;K)$ be the boundary of the plumbing with first band $(K,0)$ and second $(H,1)$. In the solid torus about $K$ it has winding zero. Threading its zero framing with $e_{s-1}$ computes the unreduced color up to the fixed sign $(-1)^{s-1}$. Each parallel link occurring in this Chebyshev polynomial has zero mod-two homology there. Smoothing preserves that class, so only even powers of the core, hence only even $e_{2j}$, occur. The recursion $e_{i+1}=xe_i-e_{i-1}$ uses integral Laurent coefficients, with no root-dependent denominators. The zero-framed embedding preserves the pattern framing. Each $e_{2j}$ evaluates on $K$ as on $U$ at the specified roots by the odd-color calculation. Replacing $K$ by $U$ compresses the surface to a disk. This proves the stated colored specializations. For the ordinary reduced value the sole extra case is $t=-1$. Here $\Delta=1$ by the Seifert matrix in [growth](growth.md), so $|V(-1)|=1$ and $V(-1)\equiv V(1)-2V'(1)=1\bmod4$.

## Singular colors and all cyclic degrees

The author subsequently proposed an extra stage to handle even the reduced colors at vanishing dimensions. Here is my check. Choose $z$ as before with $V_J(z)^2\ne1$ using the determinant, and take $v\ge2$ with $M\mid v$ and $v\equiv1\bmod r$. Form
$$
 D=C_{v,+}(J)\# C_{v,-}(J),\qquad K=C_{w,+}(D),
$$
where the sign is the meridional turn. In the cable sum for a negative turn all monomial exponents change sign. At $z$ both inner ordinary values equal $V_J(z)$ since the lower dimension vanishes, the upper color reduces to color two and its coefficient is fixed by evaluating on $U$. Hence $V_D(z)=V_J(z)^2$, so the preceding color-three difference still proves $J_3(K)\ne1$.

Fix $\xi^M=1$ and an odd output $a$. For $N_k=2kv+1$, consider
$$
 F_k(t)=U_{N_k}(J;t)-[N_k]=[N_k](J_{|N_k|}(J;t)-1).
$$
Every $F_k(\xi)=0$. For $\xi\ne1$, $[N_k](\xi)=1$, including negative indices. Extract the first factor $t^{N_k}+t^{-N_k}-t-t^{-1}$ from every nonconstant cyclotomic term. Its derivative at $\xi$ is $2kv(1-\xi^{-2})$. The remaining sum at $\xi$ is independent of $k$, since $t^{N_k}=\xi$ there and a common finite truncation above all $|N_k|$ is valid. Indeed every term of index at least $|N_k|$ vanishes identically before differentiation. Consequently $F'_k(\xi)=kC$ with $C$ independent of $k$. At $\xi=1$ every first factor has zero derivative, so this holds with $C=0$.

After subtracting the unknot, the derivative of the inner unreduced color with turn $\epsilon=\pm1$ is therefore
$$
 C\sum_{k=-(a-1)/2}^{(a-1)/2} k\,\xi^{-\epsilon k}.
$$
The global exponent vanishes modulo the order because $a$ is odd. The two sums cancel by $k\mapsto-k$. If $[a](\xi)\ne0$, dividing both differences by $[a]$ and multiplying the reduced colors under connected sum gives $J_a(D)-1=O((t-\xi)^2)$. Every input $a=|2kw+1|$ of the outer odd-color sum has nonzero dimension there. Hence $U_j(K)-[j]$ vanishes to order at least two for every odd $j$. The integral even-index skein expansion above transfers this order to $U_s(P(H;K))-[s]$ for **every** $s$. Locally choose $A$ with $A^{-4}=t$ and $t^{1/2}=A^{-2}$, so all coefficients are regular. Each zero of $[s]$ is simple since $[s]=t^{-(s-1)/2}(t^s-1)/(t-1)$. This proves the reduced statement with no exception.

For a specified prime level $p\ge5$ use the [torus basis of Trial 22](../jones-trial-22/surgery.md#all-odd-moduli) and [Gilmer, §5.2](https://arxiv.org/pdf/math/0612282#page=21). Mark both exteriors by the preferred longitude and meridian. Pairing $E(K)$ with a solid torus having zero-framed core labeled $j-1$ for $j=1,3,\ldots,p-2$ gives a common sphere factor times $[j]J_j(K)$ at $t=A^{-4}$, up to a structure phase. The phase is common across labels because the weights, marked gluing and Lagrangian data are independent of the coloring. Thus these pairings agree with those for $E(U)$ up to one root of unity. Nondegeneracy and the solid-torus basis give the same statement for the two exterior states.

In the cyclic branched cover of $P(H;K)$ the branch character sends the companion meridian to the winding number zero, hence vanishes on the entire companion exterior. The common pattern piece has the same covering character as for $P(H;U)$, since the branch meridian still goes to one and the axis meridian to zero. There are $d$ ordinary copies of the exterior, with matching peripheral gluings. Replacing all by $E(U)$ changes the invariant by a root of unity and gives the cyclic branched cover of the unknot, namely $S^3$. All embeddings preserve the absolute value of that phase. This proves the assertion for the sphere-normalized $b_{p,d}$ of [Trial 23](../jones-trial-23/spectrum.md). This part already works for the one-stage cable.

## Nonunity for every second companion

Let $D_{a,c}(K,H)$ denote the ordinary reduced polynomial with band framings $a,c$. Work over $\mathbb Q(A)$ with $t=A^{-4}$. For either band with the other fixed, the [annular expansion and twist rule](../../Detection_6/jones-trial-16/satellite.md#3-a-test-at-every-unknotted-axis-of-wrap-at-least-two) make the answer affine in $T^a J_3(K)$ or $S^c J_3(H)$ respectively, where $T,S$ are each $A^{8}$ or $A^{-8}$ according to conventions. Indeed a transverse disk sees two opposite strands, so the basis indices are $0,2$ and the framing change of the boundary under disk twisting is the square of winding zero. Equivalently the two raw full-twist eigenvalues $A^{-6},A^2$ acquire a common writhe correction $A^6$ for opposite orientations, or all powers invert.

For fixed $K,a$, the second variable equal to one via $(U,0)$ gives a disk. Interpolate at $(U,1)$ to obtain
$$
 D_{a,c}(K,H)-1
 =\frac{S^c J_3(H)-1}{S-1}\bigl(D_{a,1}(K,U)-1\bigr).
$$
Interpolate the remaining factor in the first band in exactly the same way. This proves
$$
 V_{P(H;K)}-1=
 \frac{D_{1,1}(U,U)-1}{(T-1)(S-1)}
 (J_3(K)-1)(S J_3(H)-1).
$$
The two successive interpolations avoid any assumption about simultaneous diagonalization. The linking matrix $S_0=\left(\begin{smallmatrix}1&1\\0&1\end{smallmatrix}\right)$ gives $|\det(S_0+S_0^t)|=3$, so the numerator of the prefactor is nonzero. The last factor cannot vanish identically since $J_3(H;1)=1$ and $J_3'(H;1)=0$ by the cyclotomic expansion, whereas $S=t^{\pm2}$ has nonzero derivative there. Combined with the cable test this proves nonunity, including $H=U$. The interpolation is a rational-function identity. The root argument above never divides by its denominators.

## Finite-type precision and rank

Inside the final knot the insertion is parallelized on $2w$ strands per original strand in the one-stage version, or $2wv$ for each insertion in the two-stage version, with some strands traversed backwards. Geometrically the braid still stacks in one direction, and the parallelization homomorphism preserves the lower central series. The inserted commutator word has writhe zero and its parallels change neither the cable writhe nor the framing correction. The augmentation-ideal proof in [direct, §4](direct.md) applies since each ordinary crossing difference is valid for either orientation. Deleting the insertions gives $P(H;U)=U$ for every $H$.

The counting proof in [growth](growth.md) needs nontriviality of $W(K)=P(U;K)$ to choose a finite quotient of its double cover, now supplied by the product formula. No further count uses a Jones hypothesis. With the $b$ independent characteristics of [growth-review](growth-review.md), the two lifted exteriors contribute the same powers for each map of maximal projected axis order, and contribute one otherwise. Thus the counts are $A+B\prod_{\ell=1}^b Q_\ell^{i_\ell}$ with positive $A,B$, distinct prime-power bases on different primes and crossing cost $O(1+\sum i_\ell)$. The aggregate divisibility estimate there counts at each prime-power level all differences from one row divisible at that level. These differences are distinct, giving the claimed product-over-lcm bound and hence $\gg X^b$ independent valuation vectors. The boundary has genus at most one and is nontrivial, hence prime by genus additivity.

For the interval version with composites the same subset and padding argument works. One can remove all pure insertions separately after connected sum, all root tests above persist by multiplicativity, and a nonempty sum has positive Jones span since spans add and a monomial knot polynomial equals one. This includes padding by $W(K)$ and gives $\exp(\Omega(X^{b/(b+1)}))$ different counts in $(X,2X]$. The construction chooses $K$ after fixing the tests. No limit gives a knot passing all tests.

## Comparison with the completed draft

I compared the argument with [strategy.md](strategy.md) (digest prefix `5631a483`). The draft takes $w$ even, which also covers the half-integer summation indices for every even outer color. Indeed $2wk+1$ is then odd and congruent to one modulo each order, so its absolute index is odd with nonzero dimension and admits the inner derivative estimate. This gives second-order agreement for every unreduced color of $K$ and hence for any fixed satellite relative to its value on $U$. The stronger statement is valid. The independent band interpolation above gives the draft's product formula. I found no gap in the stated claim.

For the separate [scalar model](stress.md), the quadratic term of $\log((5+4\cos t)/9)$ is $-2t^2/9$, giving the stated $3/(4\sqrt\pi)$ after rescaling and the harmonic sum constant $9\log(2)/(16\pi)$. I multiplied integer coefficient arrays in ascending degree. With $A=t^6(f-1)$ the five arrays encode
$$
 (t^6-1)(t^5-1)(t-1)^2(1-t^2-t^4+t^6)(1-t-t^5+t^6).
$$
Their product is reciprocal of degree 25. The sum of squares of coefficients of $(A+t^6)(A+t^{19})$ is $254859$, agreeing with the draft. The scalar and geometric examples both leave the exact-unit questions open.
