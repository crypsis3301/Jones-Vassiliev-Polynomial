# Verification of the surgery bounds

**Verdict.** I checked [surgery.md](surgery.md) through “A bound for every degree” against the [round 22 baseline](STATE.json) (commit 1cef0bf) and the transfer in [a.md](a.md). The proposed implications hold. The torus calculation at composite levels needs one standard input made explicit below. The last section of this review gives an additional improvement for odd prime powers.

Assume $V_K=1$, $d=p^a$ with $a\ge1$ and $p$ prime, $r\ge5$ dividing $2d\pm1$, and $Y_d(K)$ $r$-congruent up to orientation to surgery on $C$ of reduced slope $n/(sr)$ with $s\ne0$ and $n\equiv\pm d\bmod r$. Write $\ell=\operatorname{span}V_C$. The checked bounds are $\ell\ge(r-3)/2$, $\ell\ge r-3$ for prime $r$, and $\ell\ge d$ if $r=2d+1$, improving to $2d-1$ for prime $2d+1$. All apply to the crossing number by the connected state-surface argument in [a.md](a.md). Mirroring the surgery changes the sign of its slope and inverts the Jones variable, preserving all the conclusions including the equality form up to a shift.

## Transfer and prime phases

For the transfer input, [Gilmer, Proposition 8.1 and Theorem 8.2](https://arxiv.org/pdf/q-alg/9501004#page=27) apply to every odd level $m\ge5$. In the degree-one surgery, the core of the restoring filling is the original knot with preferred framing. Representing that core by an ordinary meridian of the surgery curve in the Hopf calculation multiplies the coefficient $[j]$ by $-(w^j+w^{-j})$. After division by $-[2]$ this gives $[2j]/[2]$. The surgery axiom allows extra disjoint banded links ([BHMV, §1.7](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/bhmv.pdf#page=8)). Taking $d$th powers modulo $p$ sends this ratio to $[j]$ when $2d\equiv\pm1\bmod m$. Trace commutes with this Frobenius operation on the full cut matrices. Hence the normalized invariant is $1\bmod p$ for the indicated structure. The localization at $m$ is harmless since $p\nmid m$.

At a prime $r$, [Gilmer, Theorem 3.8 and Corollary 3.9](https://arxiv.org/pdf/math/0612282#page=15) give color one and phases, since $2n\equiv\pm1$. His anomaly is the cube of the earlier one, whose sixth power is a $2r$th root ([Gilmer, §2](https://arxiv.org/pdf/q-alg/9501004#page=6)). Signs, framing and the factor $w$ in $[2]=w(1+t)$ keep the order dividing $12r$. In a cyclotomic overring localized at $r$, split the resulting root as $t^b\beta$ with $\beta^{12}=1$ before reduction. Reduction injects the smaller ring $R=\mathbb F_p[t]/(\Phi_r)$ into this overring modulo $p$, since any smaller-ring element divisible by $p$ upstairs has quotient in $\mathbb Q(t)$ integral away from $r$. The image of $\beta=t^{-b}(1+t)V_C$ lies in $R$. The automorphisms fixing $\mu_{12}$ realize all substitutions by units modulo $r$. After base change $R$ is a product over primitive roots, permuted transitively, so $\beta$ reduces to a scalar. Conjugation now gives $\beta^2=1$. This works at $p=2,3$ even if the larger quotient has nilpotents.

When $\ell\le r-3$, the exponents of $(1+t)V_C$ occupy an interval of length at most $r-1$ with no collisions modulo $r$. Its coefficient vector differs from a signed coordinate vector by a constant vector. Zero constant would give a monomial modulo $p$, contradicting evaluation at $-1$. Therefore the sole missing position is the exceptional coordinate and the remaining $r-1$ coefficients all equal one sign. This forces $\ell=r-3$ and division by $1+t$ gives exactly the proposed alternating-exponent sum. At $1$ this requires $1=\pm(r-1)/2$ in $\mathbb F_p$, impossible if $r=2d+1$.

## Torus and all divisors

[Gilmer, §5.2](https://arxiv.org/pdf/math/0612282#page=21) uses prime levels. For the composite case the useful direct citations are [BHMV, Corollary 4.10](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/bhmv.pdf#page=27) for orthonormality of the even-color solid-torus basis and [§§5.8–5.9](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/bhmv.pdf#page=31) for the twist, encircling and complementary-color identities. Orthonormality identifies the gluing pairings with matrix entries. The unsigned equality $e_{m-i-1}=e_{i-1}$ gives $b_{m-i}=-b_i$ since $m$ is odd. This also identifies the needed $b_2=-e_1$ with a signed even-color vector.

With $A^2=q^{-1}$, the signed Hopf bracket is $[ij]$ by the Chebyshev recursion. Its matrix is multiplied by $\eta$ up to phase. Indeed $\eta^{-2}=\sum_i[i]^2=-m/(q-q^{-1})^2$ by zero surgery and geometric summation over representatives modulo sign. The resulting matrix is the odd restriction of the normalized Fourier matrix up to a unit-modulus scalar. The positive twist has eigenvalue $(-A)^{i^2-1}=q^{-(i^2-1)/2}$, also as claimed. This uses only the torus inner product.

Writing $F$ for the full Fourier matrix and $L$ for the quadratic multiplier gives
$$
 FW(a,b)=W(-b,a)F,\qquad LW(a,b)=W(a,b-a)L.
$$
In the first identity shift the summation variable by $a$, giving the prefactor $q^{a(x+b/2)}$. In the second the additional exponent is $-a(x-a/2)$. Thus the index action is $DgD$. The calculation must precede restriction because $W(0,1)$ need not preserve odd functions. For the indicated second column, the eigenvalue $q^i$ of $W(0,1)$ becomes the same eigenvalue of $W(0,n)$, whose eigenspace is precisely the line of $\delta_{n^{-1}i}$. The implementing word is unitary and commutes with reflection. Its two coefficients on opposite labels agree and have modulus one. Gluing therefore preserves the squared modulus for each congruence move and sends the surgery vacuum to $b_2$ up to phase for the given surgery. No finite-field factorization theorem is needed.

For each $m>1$ dividing $r$, the same moves and slope work modulo $m$. The norm equality holds in characteristic zero, so reduction gives the claimed vanishing of $Q$ modulo $(p,\Phi_m)$ for $m\ge5$. At $m=3$ the bracket proof works because writhe and crossing count have the same parity. Since $p\nmid r$, $t^r-1$ is squarefree and $Q$ is divisible modulo $p$ by $(t^r-1)/(t-1)$. Its value $-1$ at $-1$ prevents total vanishing. The span comparison gives $2\ell+2\ge r-1$.

For $r=2d+1$, put $S=\sum_{i=-d}^d t^i$. At $\ell=d-1$ one must have $Q=\gamma S$. The evaluations give $\gamma=-(-1)^d$ and $3=\gamma$ in $\mathbb F_p$, impossible for odd $p$. For $4\mid d$ in characteristic two, the coefficient of $x^2$ at $t=1+x$ on the left is one. On the right it is $\sum_{i=1}^d i^2=0\bmod2$ by pairing $i,-i$ and counting the odd terms. The prime bound handles $d=2$.

## Additional consequence for odd prime powers

Under the same hypotheses with $r=2d+1$ and $p$ odd, in fact **$\ell\ge d+1$**. If $\ell\le d$, symmetry and the support of $Q$ force
$$
 Q=S(a+b(t+t^{-1})),\qquad a,b\in\mathbb F_p.
$$
Since $S(1)=1$ modulo $p$ and $S(-1)=-1$, one has $a+2b=3$, $a-2b=1$, hence $a=2$ and $b=1/2$. By [Jones, Theorems 14–16, Definition 17 and Theorem 19](https://metaphor.ethz.ch/x/2019/fs/401-3574-61L/files/Jones_original_1985.pdf#page=5), $V_C(i)=\pm1$ and $(t-1)^2\Phi_3(t)$ divides $V_C(t)-1$ integrally. Evaluate at a square root of $-1$ in $\overline{\mathbb F}_p$. The left side is $1$, while $S(i)=\pm1$ gives $\pm2$ on the right. This forces $p=3$. Then $V_C(1+x)=1+O(x^4)$ since $\Phi_3(t)=(t-1)^2$ modulo three. The quadratic coefficient of $Q(1+x)$ is one. On the right the constant $a+2b$ vanishes, and the quadratic coefficient is $b=1/2\ne1$. This contradiction proves the improvement.

The extra consequence is my own deduction for further checking. The bounds concern possible surgery descriptions. No argument here supplies such a description for every nontrivial candidate, so both [original questions](CONJECTURE.md) remain open.
