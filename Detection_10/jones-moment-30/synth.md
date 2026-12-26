# Prime counterexamples to both third-color inequalities

I used [the round target](target.md), [Paper X](../jones-moment-29/modular-growth.tex), its discussion of the fixed-knot gap, [Note 08](../../Detection_9/jones-moment-08/companions.tex), [Note 15B](../../Detection_9/jones-moment-15/satellite15.tex) and [Note 15C](../../Detection_9/jones-moment-15/products15.tex), at the stated sibling snapshot 86ed3865ded031693776f7a9decb3c9e98f73b95 and prototype through 29. The original question asks if every oriented classical knot with $V=1$ is unknotted.

**Theorem.** For some $\delta>0$ and all large $N$ there are at least $\exp(\delta N)$ prime knots $K$ of minimum crossing number at most $N$, with pairwise distinct ordinary Jones polynomials, each satisfying
$$
 M(J_3(K))>e^{\delta N}\max_{|t|=1}|V_K(t)|^2
 \ \ge\ e^{\delta N}\sum_i \big([t^i]V_K\big)^2 .
$$
Here $M$ is the usual Mahler measure and $J_j$ is the reduced zero-framed Jones polynomial in dimension $j$. Thus question (Q) of Note 15 is false, as is the weaker proposed universal maximum inequality. By Note 15C Theorem 7 there is no universal probability measure of the proposed kind. These are actual prime violations. All the constructed examples have $V\ne1$.

**Construction.** Let $P$ be the 60-crossing solid torus pattern of Note 08, Sections 3–4 (specified by the word $B$ in [fresh.py](../../Detection_9/jones-moment-08/fresh.py)), with zero-framed embeddings. Let multiplicities denote connected sums and put
$$
 H=4T(2,3)\#5T(3,5)\#3T(3,8)\#3T(3,14)\#T(3,13)\#T(3,11),\qquad
 K_k=P(P(H^{\# k})).
$$
Use positive torus knots. Note 08 proves the prime property on every nontrivial companion, the crossing bound $c(P(C))\le 60+15c(C)$, and $V_{P(C)}=W V_C$ with fixed nonconstant $W$. Therefore $K_k$ is prime, $c(K_k)=O(k)$ and $V_{K_k}=W^2 V_H^k$. In particular no crossing additivity is being used. Also $\operatorname{span} V_{K_k}\gg k$ by the torus formula below, giving distinct knots.

The proof will show
$$
 \lim_{k\to\infty} k^{-1}\log_2 M(J_3(K_k))
 \ \ge\ \log_2 M(J_{19}(H))
 \ \ge\ 77740280/2097152\ >\ 37\ >\
 \log_2\max_{|t|=1}|V_H(t)|^2 .
$$
We then strengthen this conclusion to allow arbitrary auxiliary summands of sufficiently small linear crossing cost, and apply Paper X.

## Why color 19 survives

In the annular skein with core $z$ put $e_0=1$, $e_1=z$, $e_{r+1}=ze_r-e_{r-1}$. These monic integer polynomials represent the colors. Closing $e_r$ about a zero-framed companion $C$ gives $(-1)^r[r+1]J_{r+1}(C)$, where $[n]$ is the quantum integer. See [Note 25](../../Detection_9/jones-moment-25/structure.md). The operation of replacing the core by the framed pattern $P$ is linear. The framing can be chosen once by requiring zero linking on the unknotted torus. Zero-framed embedding preserves the linking of any two disjoint curves in the solid torus, since its change factors through the product of the homology classes and vanishes on parallel longitudes. This choice thus composes correctly.

The image of $z^r$ has degree at most $3r$, since the $r$-parallel crosses a disk $3r$ times. The coefficient at $3r$ is precisely the coefficient on the all-through quotient after this cut. Resolving any turnback leaves fewer than $3r$ essential circles. The coefficient is nonzero for $r=2,6$, as checked below. A framing change in the parallel adds twists to parallel wires. It multiplies the top coefficient by a monomial since every crossing acts by its identity term in that quotient. Such a framing correction may be placed on the through segment. Hence the image of $e_2=z^2-1$ has top degree six, and its second image has degree eighteen. Only even powers occur by parity. No lower term of the first image can contribute to degree eighteen.

Expand the second image as $\sum_{r=0,2,\ldots,18}b_r e_r$, where $b_{18}\ne0$ and $b_r\in\mathbb Z[A^{\pm1}]$, $t=A^{-4}$. Consequently
$$
 [3]J_3(K_k)=\sum_{r=0,2,\ldots,18} b_r [r+1] J_{r+1}(H)^k .
$$
This identity uses multiplicativity on connected sums. The factor $[3]$ has measure one and circle measure is unchanged by $A\mapsto A^{-4}$.

### Exact check for six parallel strands

[synth-cable.py](synth-cable.py) works at $A=2$ in $\mathbb F_{1000003}$, with $x=A^{-2}$. It strips the identity coefficient of crossings. The top coefficients for $r=1,2,6$ respectively are **0, 861674, 751226**. The second agrees with the direct planar matching computation in Note 08 and the script rechecks that agreement. The reason this calculation is small is as follows.

Use Paper X's tensor model with cup $01-x10$, cap $\langle10|-x^{-1}\langle01|$ and stripped crossing $I+x^{\pm1}\,\mathrm{cup}\,\mathrm{cap}$. On all-zero through inputs, any turnback gives zero. For a bundle of $r$ wires take the intersection of the kernels of all adjacent caps. In weight $a$ it is spanned by
$$
 v_a=\sum_{|u|=a} x^{-\operatorname{inv}(u)}u,\qquad
 N_a=v_a^t v_a ,
$$
where $|u|$ counts ones and inversions are pairs $10$. This follows by imposing the adjacent cap relation, beginning with the sorted string of coefficient one. The $N_a$ are invertible for the tested values, checked by the modular inversions. Projection onto this subspace along the span of adjacent cups is $Q=\sum_a v_av_a^t/N_a$, since cup and transposed cap are proportional.

The projector slides along the bundle through each cabled crossing. Indeed an internal adjacent crossing slides to its counterpart on the outgoing bundle by the braid relations, so the kernels and images of crossing minus identity are carried along. Thus both the cap kernels and cup images, and hence their complementary projection, are preserved. Along the five-strand braid the labels at the input cup are 4 and 5 and emerge among the three through outputs since $B$ is pure. The all-zero output covectors are fixed by $Q$. We may therefore project both ends of the input cup, while the three through inputs are already in the projected spaces.

The nested cup has terms $u\otimes\overline{u^{\rm rev}}$ of coefficient $(-x)^a$, where the bar complements bits. The two strings have the same inversion count. Thus its projected coordinate on $v_a\otimes v_{r-a}$ is $(-x)^a/N_a$. The nested cap contracts this pair to $(-x)^{a-r}N_a$. The script computes each crossing between bundles directly by $r^2$ binary crossings, checking every output string against the projected basis. Weight conservation leaves only five-tuples of nonnegative weights summing to $r$. It follows the exact word $B$, caps bundles 1 and 2, and reads zeros on bundles 3 through 5. The nonzero residue proves generic nonvanishing.

## A limit for fixed exponential sums

Let $F_k=\sum_{j\in I}c_j f_j^k$ be a finite sum of nonzero integer Laurent polynomials $c_j,f_j$ in a circle variable. Suppose the functions $|f_j|^2$ on the circle are pairwise distinct. Then for all sufficiently large $k$ the sum is nonzero, and with normalized angular measure $\mu$,
$$
 \lim_k k^{-1}\log M(F_k)=\int\log\max_{j\in I}|f_j|\,d\mu.
$$
Indeed outside a finite set there is a unique largest modulus and its coefficient is nonzero. Thus $k^{-1}\log|F_k|$ converges pointwise there to the stated integrand. Its mean is bounded below by zero by integrality and above by the coefficient mass estimate $k^{-1}\log(\sum_j \|c_j\|_1\|f_j\|_1^k)$. Subtracting its mean leaves $k^{-1}$ times a sum of $O(k)$ centered root contributions. Each $\log|e^{i\theta}-\alpha|-\log^+|\alpha|$ has $L^2$ norm at most $\pi/\sqrt{12}$ by the Fourier series for $\log|1-\rho e^{i\theta}|$, $0\le\rho\le1$, after reflection and rotation. At $\rho=1$ take the $L^2$ limit of the series and identify it pointwise away from the zero. The triangle inequality gives a uniform $L^2$ bound and thus uniform integrability, proving the assertion.

For $f_j=J_j(H)$ the Habiro formula in Note 15B gives
$$
 J_j(H;e^h)=1+(j^2-1)C_1(H;1)h^2+O(h^3).
$$
Here $C_1(H;1)\ne0$. For example the second derivative of $\log V(e^h)$ at zero is additive, and for $1+t^2-t^d$ up to monomial it equals $4-d^2-(2-d)^2=2d(2-d)<0$ at every $d$ used below. Thus the squared moduli differ already at second order on the circle. Applying the limit to the displayed expansion of $[3]J_3$ after dropping the zero coefficients proves the bound by $M(J_{19}(H))$.

## The companion inequality by integer arithmetic

Use the torus formula of [Note 15C, Section 3](../../Detection_9/jones-moment-15/products15.tex) and the general cabling formula it cites (Kalfagianni–Tran, equation (3), with companion $U$). For winding $p$ and meridional parameter $q$, up to monomials and inversion,
$$
 V_{T(p,q)}=\frac{1-t^{p+1}-t^{q+1}+t^{p+q}}{1-t^2},
\qquad
 J_{19}(T(p,q))=\frac{F_{p,q}(t)}{1-t^{-19}},
$$
$$
 F_{p,q}(t)=\sum_{k=-9}^9 t^{-qk(pk+1)}(t^{pk}-t^{-pk-1}).
$$
Indeed use quantum dimension $[2pk+1]$ with the signed index, divide by $[19]$ and clear half-powers. The denominator has measure one. For each ordinary polynomial use $1+t^2-t^d$, with $d=3$ for the trefoil and $d=q+1$ for $p=3$. Reflections would preserve the pointwise absolute values as well. Cubing this product and summing absolute coefficients yields $41631577728687091$, whose square is less than $2^{111}$. This proves the strict upper bound $37$ for the logarithm to base two of the squared maximum.

The lower bound in [synth-bound.py](synth-bound.py) uses $L=65536$, $\zeta=e^{\pi i/L}$. If $F$ has span $d$, factoring it into roots gives
$$
 L\log_2 M(F)\ \ge\ \sum_{i=1,3,\ldots,2L-1}\log_2|F(\zeta^i)|-d .
$$
In fact $\prod_{i\ {\rm odd}}|\zeta^i-\alpha|=|1+\alpha^L|\le 2\max(1,|\alpha|)^L$. For real coefficients sum the first half of the odd indices twice.

Here are error details for the integer computations. Put $B=2^{144}$. Starting at cosine zero, halve the angle fifteen times by $\sqrt{(1+c)/2}$, rounding down to a multiple of $B^{-1}$. The map is Lipschitz with constant less than one on $[0,1]$, giving cosine error at most $15/B$. Taking the nonnegative sine by square root adds at most $1/B$ rounding error and error at most $30/(B\sin(\pi/L))\le15L/B$ before rounding by subtraction of squares. Thus the complex generator error is below $2^{21}/B$. Each complex multiplication is rounded down in each coordinate with total error below $2/B$. For $j\le 2L$ the error satisfies $e_{j+1}\le(1+2^{21}/B)e_j+(2^{21}+2)/B$ with zero initial error, hence $e_j<2^{-80}$. The error in $F_{p,q}$ is below $38\cdot 2^{-80}$. The script floors the modulus at scale $B$ by integer square root and subtracts $2^{71}$ scaled units, more than this error. All resulting integers $b$ are positive. Taking the bit length of $b^{32}$ minus one and subtracting $144\cdot32$ gives a rigorous lower bound for $32\log_2|F_{p,q}(\zeta^i)|$.

The following sums $S$ of those lower bounds over $0<i<L$ odd appear in [synth-bound.txt](synth-bound.txt).

|$(p,q)$|Multiplicity|$d$|$S$|
|---|---:|---:|---:|
|(2,3)|4|532|2467092|
|(3,5)|5|1288|2318433|
|(3,8)|3|2044|2239002|
|(3,14)|3|3556|2229055|
|(3,13)|1|3304|2252679|
|(3,11)|1|2800|2256309|

Summing $2S-32d$ with multiplicity gives $77740280$. Dividing by $32L$ proves the companion inequality.

## Stability under auxiliary summands and the exponential count

Set $K_{k,L}=P(P(H^{\# k}\#L))$. There are $\epsilon,\gamma>0$ such that for all sufficiently large $k$ and **every** oriented knot $L$ of $c(L)\le\epsilon k$,
$$
 \log_2 M(J_3(K_{k,L}))-2\log_2\|V_{K_{k,L}}\|_\infty\ge\gamma k.
$$
Take $\gamma$ smaller than $77740280/2097152-37$. To prove the claim it suffices to verify it eventually along every sequence $k\to\infty$ with $c(L)=o(k)$. Failure of uniformity would supply counterexamples at arbitrarily large $k$ with $c(L)/k\le1/j$ for every $j$.

For each fixed $r$, the span and log coefficient mass of $[r]J_r(L)$ are $O_r(c(L)+1)$. Expand $e_{r-1}$ into the finitely many parallel links, correct the writhe, and use the ordinary state sum on $O_r(c(L)+1)$ crossings and boundedly many link components. Equivalently for each parallel the number of loops is bounded by crossings plus components and the number of states is at most two to the crossing number. Thus the centered $L^2$ argument above and the bound on the mean give $\|\log|J_r(L)|\|_{L^2}=O_r(c(L)+1)$ by subtracting the fixed dimension term.

In the expansion of $[3]J_3(K_{k,L})$ each term now gains a factor $J_{r+1}(L)$. The normalized logs of these extra factors converge to zero in $L^2$. The normalized log of the sum still converges in measure to the same pointwise maximum of logs as before. Indeed every subsequence has a further subsequence along which all these perturbations converge almost everywhere, so the exponentially dominant term remains unique off a null set. The entire sum has uniformly bounded normalized log in $L^2$ by the same fixed-color estimate applied to $K_{k,L}$, since $c(K_{k,L})=O(k)$ by Note 08. This proves convergence in $L^1$. Meanwhile $\log_2\|V_L\|_\infty=O(c(L)+1)=o(k)$, so the claimed lower bound follows.

Choose $0<\epsilon\le 1$ as above. Then all these knots cost at most $960+225(c(H)+1)k$ crossings. Take $k=\lfloor(N-960)/(225(c(H)+1))\rfloor$. Use Paper X Theorem 3 on target $U$ and budget $R=\lfloor\epsilon k\rfloor$ to choose the auxiliary $L$ in exponentially many ways with distinct $V_L$. Each output is prime, and $V_{K_{k,L}}=W^2 V_H^k V_L$ preserves the distinctions. Taking $\delta>0$ small enough proves the theorem.

For any allowed Paper X choice of $m=2^a3^b5^c$ and $D$ at this budget, the same argument gives all output differences pairwise of content exactly $m$ and order of disagreement $D$ at one. Indeed $W^2 V_H^k$ is primitive and has value one there. The Taylor agreement at minus one also persists. All common preferred satellite tests of that theorem persist relative to $K_k$, since $L\mapsto P(P(H^{\# k}\#L))$ is itself a fixed preferred satellite operation for each $k$, including tying a local knot in the core. This agreement concerns the nonunit target $K_k$.

## The same theorem at determinant one and curvature zero

Here is a stronger variant with both extra constraints and the same agreement conclusions. It uses four changes.

**1. The companion.** Replace $H$ by $H_0=\#_j n_jT(3,j)$ given by

|$j$|5|11|19|29|41|17|23|37|31|13|35|25|
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|$n_j$|13|1|2|1|3|3|4|1|3|3|1|1|

All $d=j+1$ are even so $|\!V_{H_0}(-1)|=1$. The same nonzero derivative check at plus one works. [synth-odd.py](synth-odd.py) and [synth-odd.txt](synth-odd.txt) repeat the exact certificate with $L=131072$, sixteen halvings, and the same scale $B=2^{144}$. The complex generator error is now below $2^{22}/B$, and the same recurrence to $2L$ still gives error below $2^{-80}$. The outcome is
$$
 \log_2 M(J_{19}(H_0))\ \ge\ 321541688/4194304\ >\ 76,\qquad
 \log_2\|V_{H_0}\|_\infty^2<75 .
$$
For the last bound the absolute coefficient sum at the second power is $36182824214223579512875$ and its square is below $2^{150}$.

**2. The pattern.** Replace $P$ by $P_0$, adding the three-braid gap $S=U^3 L^{98}$ in [Note 09](../../Detection_9/jones-moment-09/closures.tex), Sections 12–15. In the notation there use one block $M_1$, with gap matrix acting first on columns. This just interchanges the first two positions in the return path. The matching through the block joins inputs 1 and 2, outputs 2 and 3, and input 3 to output 1. Either choice of whether to interchange 1 and 2 in the return path gives one knot of absolute winding one. The two passages into the joined inputs have opposite signs and the other passage contributes one. The zero three-through coefficient remains zero, and every cabled top coefficient used here changes only by a monomial. At the determinant, the stripped core coefficient is
$$
 \operatorname{tr}(M_1(1)S(1))=(98,-293)U(1)^3L(1)^{98}(0,1)^t=1 .
$$
It follows exactly as in Note 08 that $V_{P_0(C)}=W_0 V_C$, with $W_0=V_{P_0(U)}$ of determinant one. The signed monomial ambiguity disappears on imposing value one and derivative zero at one. The same proof of prime output applies. The doubled top coefficient is nonzero, so wrapping is three. Cutting on this minimal disk leaves just three individually unknotted arcs since the braid gap adds no extrema. The local-knot sphere surgery and essential satellite argument in Note 08, Section 7, thus apply without change. The extra crossings are fixed, so $c(P_0(C))\le 161+15c(C)$.

**3. A low-cost curvature correction.** Write $C$ for the second angular derivative of $\log|V(-e^{i\theta})|$ at $\theta=0$. For determinant-one knots this additive integer is divisible by 24 and all such multiples occur, by [Note 17](../../Detection_9/jones-moment-17/curvature17.tex). In fact each $s\in24\mathbb Z$ costs $O(1+\sqrt{|s|})$ crossings at determinant one.

To see the bound, use the two sides $A,D$ normalized to slope $(1,0)$ from [curvcheck.md](../../Detection_9/jones-moment-17/curvcheck.md), both with transverse curvature zero and $X(A)=12$, $X(D)=-12$. The explicit [curvcheck.py](../../Detection_9/jones-moment-17/curvcheck.py) calculates $A$ as normalized stack of the rational pairs $(2,1),(3,1)$ in check_trees, and $D$ as crossing_complement(POS,3) in check_external. I reran the checks. Under stacking such sides the slope stays $(1,0)$, the transverse brackets multiply, and $X$ adds. Indeed $b/(da)$ tends to $-X$ and the new second coordinate is $ae+bc+dbe$ for $(a,b),(c,e)$. The leading slope and transverse brackets are units at zero, precluding extra closed components. Glue the $n$-fold stack of $A$ to a turned $n$-fold stack of $A$ or $D$. The determinant is one and the closure is a knot by the determinant parity test. Note 17's splitting formula gives $2(12n)(\pm12n)=\pm288n^2$ at cost $O(n)$. Taking $n=\lfloor\sqrt{|s|/288}\rfloor$, use $O(1+\sqrt{|s|})$ copies of fixed curvature $24$ or $-24$ knots in a connected sum for the remainder.

**4. Applying stability.** Use an auxiliary correction $B_k$ with determinant one and curvature $-2C(P_0(U))-kC(H_0)$ by step 3. It costs $O(\sqrt k+1)$ crossings. Apply the stability assertion with the new companion and pattern and any fixed $0<\gamma<1$. In $P_0(P_0(H_0^{\# k}\#B_k\#L))$ choose the auxiliary $L$ from Paper X at target $U$ and budget $\lfloor\epsilon k/2\rfloor$, so that $B_k\# L$ fits the stability allowance. Each $L$ has determinant one and curvature zero by its agreement at minus one. Thus the outputs have determinant one and curvature zero, and meet the asserted violation, count and agreement conclusions with new constants. The common comparison target is now $P_0(P_0(H_0^{\# k}\#B_k))$. All outputs have positive span since $V_{H_0}$ does. As before, choose $k$ proportional to the crossing budget using the new fixed pattern cost.

## Relation to detection

The route in Note 15 sought a control of $J_3$ by ordinary Jones data, so that $V=1$ would force $M(J_3)=1$. This computation refutes the particular global inequalities and even versions with a factor $e^{o(N)}$ through crossing number $N$. The restriction to $V=1$ in Note 15B Theorem 5 survives. The construction here depends on the fixed nonunit $W$ and leaves every unit untouched. It supplies no new strict object exclusion under the [Note 14 comparison](../../Detection_9/jones-moment-14/target.md), no new restriction on attainable crossing number or reduced Khovanov rank of a hypothetical unit, and no change to the absolute upper bounds or to prime finiteness. The modular approach in Paper X has a separate missing input for new primes beyond $2,3,5$ when they are imposed as old coefficient congruences. This work supplies no such block. The proof above is self-reviewed.
