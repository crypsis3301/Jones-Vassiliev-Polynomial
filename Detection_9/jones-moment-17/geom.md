# When can a prime recur after three-strand twisting?

This is a bounded check of the descent idea at the [Note 17 snapshot](target.md). The original questions concern all oriented classical knots in the three-sphere. Does the normalized Jones polynomial detect the unknot, and can the number $q$ of nontrivial oriented prime units be finite and positive? Neither question is settled here.

Let $K=K_0$ and let $K_n$ be its twists on one fixed three-point disk. Identify a prime with its reversal for the sharing test, keeping mirror images separate. Allow the prime to be the entire output. Write $P_n=V_{K_n}$.

## The descent implication is already available

Even for arbitrary $K$, the ideals $(P_n,P_{n+1})$ are independent of $n$ in $\mathbb Z[t^{\pm1}]$. Indeed, putting $x=t^3$, the normalized full twist has eigenvalues $(u,v)=(1,x^{-1})$ on a mixed disk and $(x^2,x)$ on a coherent disk. The computation in [Note 16](../jones-moment-16/three-strands.md) precedes any use of $P_0=1$. Thus
$$
P_{n+2}=(u+v)P_{n+1}-uvP_n
$$
and $uv$ is invertible. The same argument works with any fixed nonzero step along one arithmetic progression. In particular, if $A$ occurs as a summand at two successive indices, $V_A$ divides $P_0$. For a unit input this gives $V_A=1$ by the value and derivative at one. Primality of $A$ is unnecessary. This is the order-two instance of the recurrence behind [Note 13, Corollary 10](../jones-moment-13/levels.tex#L858).

Consequently the existence, for every least-crossing nontrivial unit, of a disk and consecutive outputs sharing a nontrivial prime $A$ with $c(A)<c(K)$ would imply detection. A pair containing zero would already give descent by ordinary multiplicativity. One cannot assume that minimal crossing makes $K$ prime. No monotonicity of crossing number under taking summands is used here.

## At most two adjacent composite outputs after removing local knots

**Claim.** Suppose $V_K=1$. Regard $K$ as a pattern in the solid torus complementary to the disk boundary. If the wrapping number is one, all outputs are isotopic. Otherwise the wrapping number is three. There is a decomposition
$$
                       K_n=L\# J_n\qquad(n\in\mathbb Z)
$$
where $L$ is fixed, $V_L=V_{J_0}=1$, and the set $\{n:J_n\text{ composite}\}$ has diameter at most one when nonempty.

**Proof.** The wrapping alternatives follow from parity. A twist at a one-point meridian disk changes only framing. For wrapping three, remove local knots in the solid torus until no ball in its interior meets the remaining pattern in a single knotted arc. Each removal lowers the genus at index zero and splits the same summand at every filling. Wrapping stays three by the disk argument in [Trial 16, §1](../../Detection_6/jones-trial-16/satellite.md). Indeed, intersection circles of a meridian disk with the ball boundary can be removed by replacing subdisks with innermost caps on that sphere containing at most one strand endpoint. Parity prevents increasing the puncture count. A minimizing meridian disk for either arc choice can thus avoid the ball. This gives $L$ and the residual twist family $J_n$, with $V_{J_n}=P_n$. The absence of local knots and the wrapping number persist under the solid torus homeomorphisms implementing the twists.

Use the composite twisting theorem of [Goodman-Strauss, Theorem 2 in the author's summary](https://strauss.hosted.uark.edu/papers/ctu.html), [published paper](https://doi.org/10.1090/S0002-9947-97-01627-9). For such a nontrivial twisting with no local knots, two composite outputs differ by at most two turns, and at distance two they are opposite-handed granny knots. The bound of two is also in [Hayashi–Motegi](https://doi.org/10.1090/S0002-9947-97-01628-0). The distance is $|i-j|$ since the disk-framed slopes are $\mu\pm i\lambda$ and $\mu\pm j\lambda$ with a common sign convention. These results may be applied after moving the origin to either output. I used the author's theorem statement for the granny classification. I could not check the full published proof directly.

Each granny has polynomial $G=(t+t^3-t^4)^2$ or $G^*(t)=G(t^{-1})$. Neither equals one. Its six-crossing diagram and the crossing estimate of [Note 16](../jones-moment-16/three-strands.md) restrict its index to $\pm1$. In fact at $|n|=2$ the congruence $P_n\equiv1\bmod(t^6-1)$ already fails on evaluating at $-1$, and at $|n|>2$ the span six is too short. A coherent disk gives $P_{\pm1}(i)=-1$, while $G(i)=G^*(i)=1$. On a mixed disk,
$$
                     P_1+t^{-3}P_{-1}=1+t^{-3}.
$$
If $P_1=G$, degree eight cannot cancel. If $P_1=G^*$ and $P_{-1}=G$, degree five cannot cancel. Thus neither ordering of the two grannies occurs. This proves the claim.

## Consequences for possible repetitions

On the nonconstant branch of Note 16, all nonzero residual outputs are nonunits with pairwise distinct polynomials, and at most one has reciprocal polynomial. Hence the following hold.

* Apart from at most two consecutive indices, every nonzero $J_n$ is prime. If $J_0$ is composite, any other composite lies at $1$ or $-1$, and there is at most one. If $J_0$ is the unknot, the same conclusion follows from the [single-twist theorem](https://people.math.wisc.edu/~aekent2/onetwist.pdf) and the diameter bound.
* If two distinct nonzero $J_n$ share a **unit** prime, they must both be composite. They therefore form the only possible adjacent composite pair. Conversely, any shared prime at consecutive indices is a unit. In this situation $J_0$ must itself be a nontrivial prime unit. This does not imply $c(J_0)<c(K)$.
* Among nonzero indices there are at most two unordered pairs sharing **any** prime in the residual family. There is at most one composite-composite pair. For any other pair, one whole output is prime and occurs in a composite output. Its polynomial is reciprocal by the common-factor calculation of Note 16. There is at most one such prime index. It cannot occur in both composites, since they are adjacent and that would make its polynomial one. This case allows a nonunit prime only at nonconsecutive indices.

If all $P_n=1$ and the wrapping is three, this is the mixed branch already covered by [Trial 16, §§2–3](../../Detection_6/jones-trial-16/satellite.md), with infinitely many prime units. The diameter bound still applies, while the distinct-polynomial argument does not. None of these results forces that branch to exist.

## An independent obstruction for actual braid axes

For a disk which is a page of a closed three-braid, **no two distinct indices share a nontrivial prime**, for arbitrary input polynomial. Here the whole knot must be braided about this axis. Coherent intersection on a single page does not imply that hypothesis.

Write $D=(\sigma_1\sigma_2)^3$, so representatives at two indices differ by $D^d$ with $d\ne0$. Their exponent sums differ by $6d$. If both outputs are the same prime up to reversal this is impossible by the [Birman–Menasco classification, pp. 76–77 and Corollary 7.3](https://msp.org/pjm/1993/161-1/pjm-v161-n1-p02-s.pdf#page=54). The exponent sums agree at braid index three and differ by at most two at index two. Reversing orientation can be realized by reversing the word, which preserves exponent sum.

If at least one output is composite, [Birman–Menasco, proof of Corollary 7.2 and §8](https://msp.org/pjm/1993/161-1/pjm-v161-n1-p02-s.pdf#page=85) give a representative conjugate to $\sigma_1^a\sigma_2^b$ with prime factors $T(2,a),T(2,b)$, where $a,b$ are odd and $|a|,|b|\ge3$. Put the shared factor first, interchanging exponents by conjugation and cyclic permutation if needed. Both representatives thus have forms $\sigma_1^a\sigma_2^b$ and $\sigma_1^a\sigma_2^{b'}$ up to conjugacy, allowing $b'=\pm1$ if the other output is $T(2,a)$ itself by the index-two classification. The signed $a$ is fixed since the two-strand torus knot determines $|a|$ by its determinant and its handedness by its signature.

Map $\sigma_1,\sigma_2$ respectively to
$$
\begin{pmatrix}1&1\\0&1\end{pmatrix},\qquad
\begin{pmatrix}1&0\\-1&1\end{pmatrix}.
$$
These matrices satisfy the braid relation, and $D$ maps to $-I$. Exponent sum and trace give
$$
             b'-b=6d,\qquad 2-ab'=(-1)^d(2-ab).
$$
Even $d$ forces $b'=b$, and odd $d$ forces $a\mid4$. Both are impossible.

## Where the proposed forcing stops

There is no absolute prohibition without removing local summands. For example, tie a local right trefoil into the family $T(3,2+3n)$ away from its twisting disk. At zero the result is a granny, of crossing number six by Jones span and its diagram. At $1,2$ both outputs retain the trefoil of crossing number three. This example is a nonunit and only illustrates the local case.

For a least-crossing nontrivial unit, every nontrivial prime in $L$ already has crossing number at least $c(K)$. A smaller shared prime would have to occur in the residual family. On the nonconstant branch this requires a nonbraided pattern with **two adjacent composite fillings**, sharing a factor not supplied by a local ball. Their decomposing annuli have meridional boundary on the knot cusp. The filling distance on the twisting cusp is one, which the cited distance bounds permit. [Goodman-Strauss's fourth construction](https://strauss.hosted.uark.edu/papers/ctu.html) for general twisting tori does not by itself guarantee a three-point disk. I found neither a prohibition nor a verified example for this more restrictive nonlocal configuration. In particular there is no proof that nontriviality supplies such a disk, two decompositions, or the strict crossing inequality.

Relative to Notes 13 and 16 this narrows the geometry of possible repetitions. No actual knot passing the full frozen comparison has been excluded. There is no unconditional change to the attainable minimum crossing numbers, reduced mod-two Khovanov ranks, or prime-unit counts through $N$ crossings.
