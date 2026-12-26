# Any E-closure. Two free integer parameters

Notation and normalization from Sections 1 to 3, 19 of [Note 17](../jones-moment-17/curvature17.tex). The [target](target.md) remains open. This is a candidate theorem for review. The idea of the small twist tangle came independently from the cuts and explorer assignments.

Let $T$ be any two-string tangle whose $E$-closure is a knot $K$. Use the through and cup-cap basis $(I,E)$ and write $T=aI+bE$, $F=a+db$, $x=-t$, $Y=x+x^{-1}$, $s=d^2=2-Y$, $v=1-s$. A bar inverts the Laurent variable. Write $R=a\bar a$ and $N=F\bar F$. These are integral Laurent polynomials in $x$ by the common phase argument of Note 17. Here $R$ is nonzero since $R(1)=N(1)=\det(K)^2$ in the variable $x$. Also $N=1$ is equivalent to $V_K=1$ by additivity of span and the knot evaluations $V_K(1)=1,V'_K(1)=0$ in variable $t$. We have
$$
 Q_{T,E}=(1-dH(T))/v=(1-N)/v+R.
$$
This follows either by expansion or the Gram identity. Thus $B=(1-N)/v$ is integral Laurent. For a unit filling to exist on the unmarked $T$, $Q_{T,E}$ must be $P\bar P$ for an integral Laurent polynomial $P$, by Note 17. We will allow every change of marking in this conclusion.

Let $S$ be a quarter turn, $U^j$ a vertical two-braid, and set
$$
 D_j=S\big((SU^j)(SU^{1-j})\big).
$$
Juxtaposition denotes vertical stack. The $E$-closure of $D_j$ is the unknot. Turning back gives the trace of the stack, an ordinary two-braid closure of exponent $j+(1-j)=1$ after moving the outside arcs around the two rotated boxes. Equivalently the trace pairs the two boxes across the sphere by identical matchings, which is unchanged by exchanging both markings. The $E$-closure of a stack is the sum of the closures when each is a knot. The two connecting arcs supply the sum sphere, with no extra circles. Thus for every integer pair $(m,n)$ the stack $T D_m D_n$ still closes to $K$.

Up to phase, $U^j=(1,(x^j-1)/d)$. By the stack rule, the through entry of $D_j$ is $(x^j+x^{1-j}-Y)/d$. Put
$$
 G(z)=(z+x/z-Y)(1/z+z/x-Y).
$$
Since through entries multiply, the necessary norm test on the new tangle is
$$
 Q_{m,n}=B+R G(x^m)G(x^n)/s^2.
$$

**Claim.** If $K$ is a unit, all pairs pass the test and all stacks have an actual unit filling. Otherwise the pairs passing the norm test are contained in a finite union of proper rational affine lines. In particular within $[-M,M]^2$ at most $O_T(M+1)$ pass and along $(m,n)=(m,m^2)$ only finitely many pass. This forbids every rational unit filling, with arbitrary markings, on all other pairs. In fact the set of passing pairs is a finite union of translates of subgroups of $\mathbb Z^2$ of rank at most one.

### Lifting norms

Put $L=B s^2+R G(z)G(w)$ over $\mathbb Z[x^{\pm1},z^{\pm1},w^{\pm1}]$. At a passing pair this specializes to the norm of $sP$. The squared coefficient norm of $sP$ equals the constant coefficient of this specialization, at most the sum $C$ of absolute coefficients of $L$. Therefore $sP$ is a sum of at most $C$ signed monomials, repetitions allowed. Conversely every norm of $L(x,x^m,x^n)$ is divisible as a factorization by the norm of $s$ in the following sense. The only irreducible factor of $s$ up to units is $x-1$, with multiplicity two, invariant under inversion up to a unit. Any norm factor for $s^2Q$ contains $(x-1)^2$, so division by $s$ gives a norm factor for $Q$.

Fix the number of monomials and their signs. Matching exponents in
$$
 \sum_{i,j}\epsilon_i\epsilon_j x^{u_i-u_j}=L(x,x^m,x^n)
$$
amounts to partitioning all terms moved to one side into blocks of coefficient sum zero and setting the exponents equal within each block. Additional collisions are harmless. The number of patterns is finite. For a fixed pattern, whenever two difference terms are equated or one is equated to a fixed exponent, the resulting system in $(u_i,m,n)$ has integral coefficients. Its rational projection onto $(m,n)$ is empty, a point, a line or the plane.

If the plane occurs, choose a rational affine section for the $u_i$. Clearing denominators in all three coefficients of each expression by $h\ge1$, one obtains a formal identity
$$
 L(X^h,Z^h,W^h)=A(X,Z,W)A(X^{-1},Z^{-1},W^{-1})
$$
over the integral Laurent ring. Indeed an exponent $\alpha+\beta m+\gamma n$ becomes the monomial $X^{h\alpha}Z^{h\beta}W^{h\gamma}$, and every matched equality holds formally.

**Projection.** A lower dimensional rational projection can give a coset of a proper sublattice of its integer points, because there may be divisibility conditions on exponents. The coset description in the claim follows by projecting the integer solution group and any one integer solution.

### Irreducibility after every power substitution

Work over an algebraic closure $k$ of $\mathbb Q(X)$ with $x=X^h$. Since $B$ and $R$ are nonzero we must show that
$$
 G(Z^h)G(W^h)=c,\qquad c=-Bs^2/R\in k^\times
$$
has irreducible Laurent equation. In fact this holds for every nonzero $c$. Write $S=z+x/z$ and $g(S)=(S-Y)(S-xY)/x$. Then $G(z)=g(S)$. The two roots of $g$ are distinct, neither equals $\pm2\sqrt{x}$, and $g(2\sqrt{x}),g(-2\sqrt{x})$ are different and nonzero, since $x$ is transcendental. Also $g'(\pm2\sqrt x)\ne0$. All of these checks can be made at $x=4$. Thus $G$ has four simple nonzero finite zeros and the only finite value with no simple preimage in $k^\times$ is the critical value of the quadratic $g$. Indeed for any other value its two preimages under $g$ cannot both be branch values of the inner map $z+x/z$.

Over $k(W)$ first solve $g(S)=c/G(W^h)$. At any zero $W_0$ of $G(W^h)$ the right side has a simple pole, so the quadratic discriminant has a simple pole and the extension has degree two. At its place over $W_0$ the ramification index is two and $S$ has pole order one.

Next solve $z^2-Sz+x=0$. Choose $\sigma=2\sqrt{x}$ or $-2\sqrt{x}$ for which $c/g(\sigma)$ is not the critical value of $g$. Such a choice exists since the two values are different. Pick a simple preimage $W_1$ of $c/g(\sigma)$ under $G(W^h)$. At $S=\sigma,W=W_1$ the first quadratic is unramified and $S-\sigma$ vanishes to order one, by differentiation. Thus $S^2-4x$ has a simple zero, giving a second quadratic extension. At the pole of $S$ the two roots have orders $1,-1$ with no further ramification, by expanding the square root of $1-4x/S^2$ as a power series. Hence $z$ has a simple zero somewhere on this second field. Adjoining $Z$ with $Z^h=z$ gives degree $h$ by Eisenstein at that place.

All intermediate generators belong to $k(W,Z)$. The extension has degree $4h$, precisely the degree in $Z$ after clearing its negative powers. Primitivity over $k[W^{\pm1}]$ follows because the leading coefficient is proportional to $G(W^h)$ and the middle coefficient is a multiple of it minus $c$. This proves irreducibility. In a norm identity neither factor could be a unit in this Laurent ring, since support size in $(Z,W)$ is preserved by simultaneous inversion including $X\mapsto1/X$. This rules out a plane projection and proves the claim including its coset formulation.

The implication does not amount to a comparison of prime-unit counts. The number of parameter choices counted keeps a single closure fixed, and we permit the two smaller boxes to depend on the parameters. For a nontrivial unit all these cuts have the actual unit closure, so the geometric problem of excluding that possibility persists.
