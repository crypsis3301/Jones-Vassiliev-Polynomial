# Blind replay of one transfer from Round 35

## Design and outcome

Two fresh agents received the same mathematical question, with no project files, tools or inherited conversation. Both were asked to use about 1,600 reasoning tokens and at most 430 words for the answer. These were instructions, not measured resource limits. One agent received a direct proof request. The other was asked to alternate consequences and sufficient conditions, identify a missing result from another discipline and check the translation. Neither saw the archive proof. This compares two prompts. It does not test external retrieval, persistent memory or an autonomous system.

The starting point was the small-angle lemma in [Round 35](../jones-moment-35/moving.tex#L113). We withheld the knot terminology and the inference after the lemma.

**Question.** Suppose that for every sufficiently large positive integer $n$, $D_n$ is a nonzero integer Laurent polynomial. For fixed $r,B>0$ and integer $m\ge1$, assume

$$
0<x\le r,\quad D_n(e^{ix/n})=0 \quad\Longrightarrow\quad x^{2m-1}\le B/n .
$$

Find the optimal bound on the order of a root of unity among its zeros. Include composite orders and test arbitrary complex coefficients.

**Result.** Both agents recovered the exact eventual maximum $\lceil 2\pi n/r\rceil-1$ and rejected the complex-coefficient extension. The two proofs below are condensed reconstructions. The arithmetic transfer was already in the archive. This run supplies no evidence that either strategy performs better.

## The two proofs

Suppose a root of order $q$ occurs. By irreducibility of the cyclotomic polynomial over $\mathbb Q$, all primitive roots of order $q$ are then zeros. Multiplication by a power of the variable clears negative exponents. Let $L=rq/(2\pi n)$. If $L\ge1$, exponent one gives $(r/L)^{2m-1}\le B/n$, so $q\le C L^{2m}$ for a fixed $C$, and $L$ tends to infinity along any sequence of violations.

**Direct solver.** By Bertrand's postulate choose a prime in each of $2m+1$ consecutive dyadic intervals ending at $L$. For a real right endpoint use the postulate at its halved integer part. These distinct primes have product at least a fixed positive multiple of $L^{2m+1}$, exceeding $q$. Some chosen prime $p$ does not divide $q$. The zero at exponent $p$ has $x=rp/L$ bounded below by $r/2^{2m+1}$ and at most $r$, a contradiction.

**Theorem search prompt.** By inclusion-exclusion the number of integers coprime to $q$ in $(L/2,L]$ is at least

$$
(L/2)2^{-\omega(q)}-2^{\omega(q)},
$$

where $\omega$ counts distinct prime factors. It is positive for large $q$ because $L\gg q^{1/(2m)}$ and $4^{\omega(q)}=q^{o(1)}$. For the latter estimate use $4\le p^\epsilon$ on all sufficiently large primes and absorb the finitely many small ones into a constant. A coprime exponent gives a zero with $r/2<x\le r$, again impossible.

Thus $q<2\pi n/r$ eventually. The largest admissible integer $q$ works with $D_n(z)=z^q-1$. There are no zeros on the tested arc. With complex coefficients take $D_n(z)=z-e^{-2\pi i/q}$ for arbitrarily large $q\ge2$. The arc again contains no zeros for large $n$, and conjugacy is lost.

## A follow-up test of the imported hypothesis

After the comparison, we asked how little analytic control the prime argument needs. This was a separate calculation, outside the scored test. Replace $x^{2m-1}\le B/n$ by $x\le c/\log n$ at every zero in the same arc. Then the strict order bound survives for $0<c<r$ and can fail at $c=r$.

Indeed a violation forces $L\ge r\log n/c$. Every prime in $(cL/(r\log n),L]$ must divide $q$. Otherwise its exponent gives a forbidden conjugate. Put $\vartheta(y)=\sum_{p\le y}\log p$. By the prime number theorem,

$$
\log q\ge \vartheta(L)-\vartheta(cL/(r\log n))=(1-o(1))L .
$$

Since $\log q=\log n+\log L+O(1)$, this forces $L\le(1+o(1))\log n$, impossible for $c<r$.

For the endpoint choose arbitrarily large real $y$ with $\vartheta(y)\le y$. Both the prime number theorem in this form and the needed negative oscillation are discussed by [Platt and Trudgian, Section 1](https://arxiv.org/pdf/1407.1914#page=1). Take $q=\prod_{p\le y} p$ and $n=\lceil rq/(2\pi y)\rceil$. Then $y-o(1)\le L\le y$, while $\log n=\vartheta(y)-\log y+O(1)<L$. The only positive integer up to $L$ coprime to $q$ is one. On a strictly increasing subsequence of these $n$, use $D_n=\Phi_q$ and take $D_n=1$ elsewhere. The only tested zero on that subsequence occurs at $x=r/L\le r/\log n$, yet $q/n$ is unbounded.

This illustrates a way to use two different proofs to identify the weakest transfer input. The endpoint calculation received a separate model check. It concerns arbitrary integer Laurent polynomials. It gives no new detection result.
