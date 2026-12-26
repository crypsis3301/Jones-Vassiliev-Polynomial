# Oriented recovery and the genus product

I reviewed the 25 December 2026 working copy of [companions.tex](companions.tex), from “Recovering the twist” through “Recovering the oriented companion” and the two sections on the Euler product. I used the earlier primeness, multiplier and genus conclusions as inputs. I found no gap in the recovery of actual oriented types or in the product and leading term. The following refinement gives uniform control over the whole genus series.

## Oriented recovery

Use orientation-preserving embeddings matching the directed longitude, a fixed oriented pattern of winding +1, and nontrivial oriented companions. For each twist use a temporary hyperbolic companion. Its torus is incompressible and the pattern side is not a collar since the wrapping is three. Thus the JSJ decomposition of the fixed two-component exterior, followed by this hyperbolic leaf, gives the pieces before replacement. By [Budney, Propositions 4.14, 4.16, 4.17 and Theorem 4.18](https://arxiv.org/pdf/math/0506523#page=19), a hyperbolic vertex retains its child tori under nontrivial substitutions. A key-chain with a composite input is handled by flattening connected sums. No genuine cable occurs on the path since absolute linking weights multiply to one. Indeed, the child meridian maps to the corresponding insertion longitude, homologous to the parent meridian times the linking weight since the insertion components form an unlink. The prime output excludes a key-chain root, so the root is hyperbolic and persists under replacement. Its underlying piece is independent of the axis gluing.

On this piece the pattern cusp homology injects since its composite into the fixed link exterior maps the meridian and longitude to the two meridian generators. Mostow–Prasad rigidity and finiteness of the hyperbolic isometry group give finite order on homology, hence on the preserved cusp. A determinant-one integral action preserving the meridian line has equal diagonal signs and finite order kills any shear. Thus it fixes every slope. The longitude kernel of the exterior linking class has slope $\lambda_P-m\mu_P$ in the fixed convention, distinguishing the twists.

With the twist fixed, the oriented parent determines the multiset of child exteriors with ambient orientation and restricted linking class. At a hyperbolic vertex cancel the identical off-path multiset, including duplicates. The remaining class is the same signed unit times the child's generator in both substitutions. The [Gordon–Luecke surgery theorem](https://doi.org/10.1090/S0894-0347-1989-0965210-7) preserves the meridian slope under exterior equivalence, and the class selects its sign. Orientation preservation then preserves the directed longitude and the filled oriented child. At a key-chain, oriented prime decomposition cancels the common summands even after a merger. Induction recovers the oriented companion without a marked path on the output. This argument would lose the sign if the parent linking class were discarded.

## Exact twist counts for every allowed pattern

Write $f(m)=x_M(u+mv)/2$ for integer $m$. The seminorm gives a convex extension to the real line. By genus additivity across the gluing torus these integer samples are integral. [Baker–Motegi, Lemma 2.2](https://arxiv.org/pdf/2404.05308#page=6) gives $x_M(v)=2$ for winding one and wrapping three. Thus the adjacent differences are nondecreasing and lie in $\{-1,0,1\}$. The bound $f(m)\ge |m|-30$ forces both tails to grow. For the minimum $d\le f(0)\le30$ the integer minimizers form a finite interval $[a,b]\cap\mathbb Z$. Consequently

$$
 f(m)=d+\operatorname{dist}(m,[a,b]),\qquad
 R_Q(z)=z^d\left(L+\frac{2z}{1-z}\right),\qquad L=b-a+1.
$$

The triangle inequality gives $2(b-a)=x_M((b-a)v)\le x_M(u+bv)+x_M(u+av)=4d$. Hence $L\le2d+1\le61$. Each surplus strictly above $d$ occurs exactly twice, in particular every surplus at least 31. The uniform multiplicity bound 122 may be replaced by 61 throughout. The values of $d,L$ for the displayed pattern were not computed in this review.

## Product and leading coefficient

Cancellation of the nonzero multiplier forces $V_C=1$. Primeness and oriented recovery then identify the counted types bijectively with all pairs of a nontrivial unit and a twist at the required genus. Each summand of a unit is a unit by span additivity and the Jones value and derivative at one. Oriented prime decomposition therefore gives precisely the stated Euler product after removal of the empty multiset. Local finiteness in each genus makes every coefficient finite. To invert, divide both series by $z^d$ and then divide by the remaining factor with constant $L$ over $\mathbb Q$. Add one and strip lower-genus factors inductively. Infinitely many prime units at one genus force infinite counts at every sufficiently large output genus.

For $0<q<\infty$ put $d_i=g(p_i)$. The only pole of order $q+1$ is at one, with coefficient $2/\prod d_i$ in powers of $(1-z)^{-1}$. All other poles have order at most $q$ and occur at roots of unity of order dividing $\operatorname{lcm}(d_i)$. This independently gives eventual quasipolynomiality and leading term $2G^q/(q!\prod d_i)$ with error $O(G^{q-1})$, including repeated genera, noncoprime genera and $q=1$. The empty case gives zero and arbitrarily large finite subsets suffice when $q$ is infinite. These counts concern the specified pattern and nontrivial companions, without a crossing cutoff. They leave ordinary Jones detection and prime-unit finiteness open.
