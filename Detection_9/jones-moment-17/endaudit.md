# Independent verification of the end of Note 17

I checked [the draft](curvature17.tex), Sections 11–18, taking the definitions, recursions, inequalities and proofs in Sections 1–10 as inputs. The reviewed working copy includes the saturated tubes and supremum arguments (SHA-256 `5444cd01ac4acbe5bf819393650a265cc5b9d52505ed19ccb6daf508ea6b8b6a`). I read the [target](target.md) and draft before the computations and checked the diagram independently of the supplied checker. The comparison is the specified Jones-Vassiliev-Polynomial revision `9886e08473f894aaa4a4941c458e15037a510631` and Notes 08–16.

**Verdict.** I found no unsupported inference in Lemma 5, Theorems 6 and 7, the large-degree estimate or Proposition 8 with these inputs. The global detection question and whether the number of oriented nontrivial prime Jones units can be finite and positive remain open. The distinction between determinant-one knots and Jones units is essential here.

## From the graph cover to a tree or a graph knot

* By [Lickorish–Millett, pp. 349–350](https://web.math.ucsb.edu/~millett/Papers/1986Millett6LickorishCommMathHelv.pdf#page=1), the Jones determinant gives the order of first homology of the double cover. [Boninger, introduction](https://arxiv.org/pdf/2110.03082#page=2), states the Goeritz presentation. [Hillman, §16.3, pp. 314–315](https://msp.org/gtm/2002/05/gtm-2002-05-003p.pdf#page=46), supplies irreducibility for prime knots and the torus or Montesinos conclusion for Seifert double covers. The latter assertion follows Theorem 16.4 in the text. The numbered theorem itself treats higher degree.
* In the remaining case an incompressible torus makes the closed irreducible cover Haken. Vanishing first homology excludes a torus bundle and forces each torus to separate. This checks the hypotheses in [Ikeda, §2](https://www.kurims.kyoto-u.ac.jp/~tomotada/ttm/ikeda_t.pdf#page=2) for equivariant JSJ. Mayer–Vietoris actually surjects from the boundary homology onto the direct sum of the homologies of both sides of the cut along the whole boundary of a piece. Projecting to the piece suffices. Capping the underlying base surface gives a closed surface of trivial integral first homology, hence a sphere. The order of the diagonal generator in the sum of the cyclic cone groups is the least common multiple of their orders. It generates the sum precisely under pairwise coprimality.
* With boundary, the nonnegative orbifold Euler characteristic cases left for a planar orientable base are a disk with at most one cone, an annulus with none and a disk of type $(2,2)$. Incompressibility, minimality and coprimality exclude them respectively. The orbifold group is a nontrivial free product with trivial center. The regular fiber has infinite order by injection of the boundary group, is central, and is the kernel of projection to that orbifold group. It thus generates the center and is characteristic. A sphere in a piece bounds a ball in the cover. No JSJ torus can be contained in the ball by injectivity, so the ball lies in the piece. This gives all hypotheses of [Boileau–Maillot–Porti, Theorem 3.25](https://mat.uab.cat/~porti/main.pdf#page=66) on each invariant piece.
* An inverted edge forces the whole fixed circle onto its torus. The quotient surface has Euler characteristic zero and one boundary component, hence is a Möbius band. In the quotient collar the fixed circle can be pushed to the torus boundary along the images of the normal segments over that circle. Its winding is two, the boundary degree of the band around its core. The exterior is one side of the cut and a graph manifold. This is the cabling case.
* Without edge inversion, the fixed vertices are connected by uniqueness of paths in a tree. In the side-preserving case a fixed point on a seam has fixed normal line, so the fixed curve crosses the seam transversely. If a fiber's orientation is preserved at an interior fixed point, the whole fiber is fixed and exhausts the fixed circle. Drilling yields the free quotient case. A compressing disk downstairs would lift to one upstairs since its domain is simply connected and the boundary loop remains essential under torus covering. The quotient of the drilled space is therefore a graph exterior.
* In the opposite case the action on the base reverses orientation. A fixed point gives a local mirror, also in a cyclic cone chart. After capping, its fixed component is a circle separating the two disks which the action exchanges. Distinct cone orders force all cones to lie on the mirror. Each invariant boundary has two fixed points, with two points fixed over each. Transversality forces the adjacent action to reverse fiber orientation too. This propagates over the whole fixed subtree.

### Reconstructing the quotient and the gluing slopes

The regular length correction for the unit vertical field gives a period-one flow. Near a fiber of multiplicity $\alpha$, integration around the entire circle in the local covering chart traverses the exceptional orbit $\alpha$ times, giving the asserted smooth extension. The involution conjugates the flow to its inverse. Averaging over this compact group gives invariant saturated metric tubes. In an oriented normal framing along the reversed core the involution has an anti-linear normal factor $h(t)$ with $h(-t)=h(t)$ by squaring. It factors through the interval quotient of the circle and has an even square root. Changing the frame by that square root gives the simultaneous reflection model, whose quotient is a disk times an interval with two straight branch arcs.

Once there is a gap, each mirror component is an interval, so the two fixed points per ordinary fiber give two sections there. One can choose an origin on each and extend the angular correction as a real-valued function over the disk with holes. This avoids any assumption on a section winding around an entire mirror circle. The fully folded rim collar has disk cross section with two marked points. Its meridian runs in the old fiber direction, while the inner product solid torus has meridian running around the base rim. Thus the filled model is a sphere with two untwisted strands running around the rim. Each gap cuts out a transverse trivial ball. With several interior holes, move their centers in the half-base to distinct collars of open mirror subintervals, shrinking the disks as needed. Each filling core now bounds a transverse disk with two branch intersections. The collars, and hence these disks and their ball neighborhoods, can be chosen disjoint from one another and the slots. Gluing the punctured spheres on the fixed tree preserves these disks.

Each exchanged component contributes a single copy $Y$ with one torus boundary, incompressible by injection upstairs. View all such copies in the **actual** sphere after restoring them. [Alexander's theorem, de la Harpe–Weber, Theorem 14](https://cml.centre-mersenne.org/item/10.5802/cml.12.pdf#page=14) implies the complementary side of $Y$ is a solid torus. Its core $H$ has graph exterior $Y$. The trimmed transverse disk survives the other restorations because it misses their holes. Its boundary $\lambda_R$ is primitive and bounds a disk in the complement of $Y$, hence maps to $\pm\mu_H$. The unimodular gluing forces the other basis vector to map to $\pm\lambda_H+n\mu_H$. This leaves precisely a framing change. Cutting the original exterior of the temporary unknot along the disk leaves a ball. In reattaching the short handle, put all core knotting and integer framing twists there, keeping the old complementary ball and its tangle. This realizes the designated torus map on homology, hence up to isotopy. The two transverse strands become the parallel leaf of Section 7. The disjoint disks justify repetition without assuming the other holes are already restored. Only sphere gluings on a tree and marked cyclic stacks remain.

For a decomposing sphere the two branch points have full monodromy in every degree. Its inverse image is one sphere, each side is connected, and caps are balls covering trivial arcs. At degree two every nontrivial prime knot factor gives an irreducible cover by Hillman, with determinant one by multiplication. [Geometrization, Theorem 1.14](https://arxiv.org/pdf/1205.0202#page=13), gives the graph conclusion when no hyperbolic piece occurs. Lemma 5 and the input bounds give $48$ per nontrivial prime with multiplicity, and log-moduli add. The $(2,3,5)$ example below has positive curvature $48$ and Seifert cover, hence must be prime. For $V_K=1$ every prime factor has a Laurent unit as polynomial, so determinant one and zero curvature suffice to force a hyperbolic piece in the double cover of each prime factor.

## Volume in all degrees

[Fauser et al., Theorem 1 and following discussion](https://arxiv.org/pdf/1910.06120#page=2) give the real norm formula, including Soma's extension. [Sakuma, §8.4 and Theorem 8.3](https://arxiv.org/pdf/2002.00564#page=53) covers connected sums of knot exteriors. [Bucher et al., Theorem 3 and Corollaries 4 and 6](https://people.math.ethz.ch/~iozzi/BBFIPP_revised1021.pdf#page=4) justify gluing, filling and the small-boundary norm convention. The torus gluings used for equality have zero kernels on both sides. Subadditivity suffices where only a zero upper bound is needed.

Transfer and push-forward give exact multiplication by degree for finite covers. Filling the connected exterior cover along the lift of $n\mu$ gives the asserted upper bound. Consequently a prime factor of a Jones unit has positive exterior volume by the double-cover result. This eliminates the torus case. For a hyperbolic prime, [Sakuma, Theorem 4.9](https://arxiv.org/pdf/2002.00564#page=30) applies in all degrees at least three except the figure-eight at degree three, already excluded by determinant five. For a satellite, [Boileau–Paoluzzi, §2 before and including Lemma 1](https://arxiv.org/pdf/math/0702783#page=4) allows **every integer** above two for the JSJ lift, irreducibility and fixed-set placement. The geometric action at odd prime degree follows from [their §3](https://arxiv.org/pdf/math/0702783#page=10), [Sakuma, Theorem 4.5](https://arxiv.org/pdf/2002.00564#page=28) and [Boileau et al., Lemma 4](https://arxiv.org/pdf/1506.01895#page=23). The deck rotation has one fixed circle and sphere quotient. If all pieces were Seifert, the fiber through a fixed point would be fixed pointwise by odd order, so drilling the fixed circle would leave zero volume, contradicting the positive volume of the unbranched exterior cover.

[Atkinson–Futer, Theorem 1.3](https://arxiv.org/pdf/1507.07894#page=3) uses $0.9427$ for the trivial group, $0.9372$ for smallest prime five and $0.9427$ for larger primes. For degree three the trivial group gives $0.9427/3$ after division, stronger here than the group-of-order-three constant. At $p\ge5$ a free orbit of pieces contributes at least $0.9427p$, and a fixed piece carries a faithful isometric action because every point off the axis has trivial stabilizer. It contributes at least $0.9372p$. At degree two the unscaled bound is $0.9427$. The quotient to any prime divisor cover has degree $n/p$ regardless of branching and thus gives the required lower bound by pushing forward cycles. Add over the lifted connected sums. In particular the degree-two estimate also implies the normalized lower bound $0.9427\,\Omega(K)/2$ in every even degree.

For $n\ge7$, the non-root pieces of a prime knot exterior have unbranched lifts of total degree $n$ per piece. Their boundary tori stay incompressible. When the root is Seifert they exhaust the upper bound. Otherwise the meridian generates the deck group so the lifted root and lifted meridional cusp are connected. At limiting height one the supremum of the other orbit diameters must be one. A smaller supremum $s$ allows lowering the height to $\sqrt{s}<t<1$, since all new diameters are at most $s/t<t$. Translating each orbit ball gives another with disjoint interior, so every nonzero translation has length at least one. The peripheral kernel has basis $n\mu,\lambda$. The filling slope is primitive upstairs and has limiting length at least $n>2\pi$. [Futer–Kalfagianni–Purcell, Theorem 1.1](https://arxiv.org/pdf/math/0612138#page=2) permits filling a subset of cusps. Taking embedded neighborhoods tending to the limit gives the factor $(1-4\pi^2/n^2)^{3/2}$ on the root. The other pieces have factor one, proving the estimate including connected sums and the zero-volume cases.

## Exact curvature sets

The symmetric integral Laurent polynomial gives $f\in\mathbb Z[y]$ by the two-step recurrence. The [root evaluations on pp. 349–350](https://web.math.ucsb.edu/~millett/Papers/1986Millett6LickorishCommMathHelv.pdf#page=1) have modulus one for the knot at the cube and fourth roots and, using trivial first homology modulo three, at the sixth root. Together with $t=\pm1$ this gives roots $-2,-1,0,1,2$ of $f-1$. The monic product divides integrally and its derivative at $-2$ is $(-1)(-2)(-3)(-4)=24$. Since $-2\cos\theta=-2+\theta^2+O(\theta^4)$, curvature lies in $24\mathbb Z$.

For a sorted reduced triple, if it begins $(2,3)$ the next allowed entry after $5,7$ is $11$. If it begins $2$ with second entry at least $5$, the third is odd and at least $7$. Otherwise the minimum triple is $(3,4,5)$. The monotonicity argument applies to the bound divided by $D^2$, and the values at the minima are positive, so multiplication back by $D^2$ preserves the comparison. My exact evaluations of the unscaled right side are

| Denominators | Strict lower bound |
| --- | ---: |
| $(2,3,5)$ | $67321/3600$ |
| $(2,3,7)$ | $470569/7056$ |
| $(2,3,11)$ | $3852121/17424>221$ |
| $(2,5,7)$ | $23355323/58800>397$ |
| $(3,4,5)$ | $6070561/14400>421$ |

For both small triples the same congruence argument applies. Reducing $DB=\pm1$ modulo $p_i$ determines $r_i$ up to integral slope shifts, whose sum is zero at fixed sign. Mirroring handles the other sign. I independently divided the Laurent polynomials
\[
 \frac{\prod_{j\in\{-2,3,k\}}(x^j-1+s)-(1-s)\prod_{j\in\{-2,3,k\}}(x^j-1)}{s^2},
 \qquad s=2-x-x^{-1}.
\]
For $k=5,7$ respectively I obtain $x^{-2}+1-x^4$ and $x^{-2}+1-x^4-x^5-x^6$. For $P=\sum a_i x^i$, write $m_j=\sum i^j a_i$. The triples $(m_0,m_1,m_2)$ are $(1,-6,-12)$ and $(-1,-17,-73)$, giving $m_1^2-m_0m_2=48,216$. These closures are Montesinos knots. In the product cover of the three-slot stack the rational solid tori have meridian distances $2,3,k$ to the fiber, all nonzero, so the Seifert structure extends. The graph-cover conclusion alone also follows from [Sakuma, Remark 4.10](https://arxiv.org/pdf/2002.00564#page=30).

Larger reduced rational trees give $\ge288$. A single parallel with a rational cap is trivial or gives $\ge264$ and cutting a parallel against another reduced nonrational side gives $\ge576$. All these positive bounds exceed $216$. For graph knots the odd step on the unknot with odd $|r|>1$ has $8$ dividing each square minus one and $3$ dividing at least one by coprimality. Hence $192\mid D$ and $48\mid D/4$. For a nontrivial determinant-one graph knot the stronger $c\ge96$ follows inductively. An even winding can start with a companion of any determinant, but the input bound $c\ge24$ holds for every nontrivial graph companion, so $c'\ge4\cdot24$. An odd winding requires determinant one below it, and creates a first nontrivial step on the unknot only with $D\ge192$. Sums preserve this bound on nontrivial knots. Therefore an odd winding on a nontrivial determinant-one companion gives
\[
 C'\ge48+\tfrac32(3^2-1)(96/6)=240.
\]
Even winding with nontrivial companion gives at least $264$. Trivial outputs cause no difficulty. Thus every reduced case lies in $48\mathbb Z_{\ge0}+216\mathbb Z_{\ge0}$, since multiples of $24$ from $216$ onward are either multiples of $48$ or become so after subtracting $216$. The reductions with leaf denominator one preserve curvature and those with denominator zero add the smaller closures. This proves containment, including all connected sums. The two triples realize the generators.

### Negative example and cancellation

I checked the fourteen printed tuples against record 43010 of the [KnotInfo PD archive](https://raw.githubusercontent.com/knotinfo-org/assets/main/PD_3-16.txt.zip), using the Note 15 cached copy with SHA-256 `984fea5f1276b4c51e39bc4e70e7d1638a8666503b0e57b5afc26e6f9840e8fb`. They agree. For an independent calculation I used permutations of the 56 individual crossing incidences. With $\alpha$ the involution pairing equal labels and $\rho$ the product of the fourteen cyclic shifts, $\rho\alpha$ has face lengths $2^2,3^5,4^8,5^1$ in multiplicity notation and $\rho^2\alpha$ has two directed cycles of length 28. This is one knot in genus zero. For a smoothing, the two local pairings are the exclusive-or by $1$ and $3$ on the index within a crossing. Composing with $\alpha$ gives two directed cycles per smoothed circle. The following reproduces the state sum from this directory.

```python
from collections import Counter
from math import comb
from pathlib import Path
import re

src = Path("curvature17.tex").read_text().split("KnotInfo data")[-1]
xs = re.findall(r"\((\d+,\d+,\d+,\d+)\)", src)
labels = [int(h) for x in xs for h in x.split(",")]
assert len(xs) == 14 and Counter(labels) == {i: 2 for i in range(28)}
alpha = [labels.index(h) if labels.index(h) != i else labels.index(h, i+1)
         for i, h in enumerate(labels)]

def cycles(p):
    left, out = set(range(len(p))), []
    while left:
        i = next(iter(left))
        length = 0
        while i in left:
            left.remove(i)
            i = p[i]
            length += 1
        out.append(length)
    return sorted(out)

for step in (1, 2):
    print(cycles([4*(i//4) + (i+step)%4 for i in alpha]))
coeff = Counter()
for mask in range(1 << 14):
    p = [i ^ (3 if mask >> (i//4) & 1 else 1) for i in alpha]
    d = len(cycles(p))//2 - 1
    for h in range(d+1):
        coeff[mask.bit_count()-d+2*h] += (-1)**d * comb(d, h)
print(sorted((i, a) for i, a in coeff.items() if a))
```

The resulting $z$-coefficients at exponents $-5,-3,3,5,7,9,13,15,17$ are $-1,1,1,-1,1,-1,1,-1,1$ respectively. Removing $z^{-5}$ and using $t=z^2$ gives exactly the printed polynomial. Substituting $t=-x$ gives moments $(-1,-9,-177)$, hence determinant one and curvature $81-177=-96$. The sums $216+2(-96)=24$ and $-96+3(24)=-24$ realize both signs. For the zero-curvature sum with two $(2,3,5)$ knots the span is $11+2\cdot6=23$, so its ordinary Jones polynomial is nonconstant.

## Scope relative to the target

The classification of curvature values allows the unknot and arbitrary connected sums. It gives no classification of prime realizations. A unit would have to pass the double-cover test on every nontrivial prime factor, and a repeated sum of one hypothetical prime unit satisfies the same linear volume estimates at every degree. This does not distinguish one such prime from an infinite family. The examples do not supply a verified object removed from the [full comparison](../jones-moment-16/target.md), including the mixed-disk condition on each summand. These sections prove no new crossing threshold, reduced mod-two Khovanov rank threshold, or bound on the number of oriented prime units with at most $N$ crossings. My assignment ends with verification of these implications.
