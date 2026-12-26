# Verification of the determinant-preserving insertion

I checked [zero.md](zero.md) against [the target](target.md), using the definitions of [mark.md](mark.md) and comparing with [Note 08](../jones-moment-08/count.md) after reading the candidate. The baseline is Jones-Vassiliev-Polynomial at 9886e08473f894aaa4a4941c458e15037a510631 and Notes 08–18. I independently reconstructed the signed boundary map and the minimality argument. This review concerns the insertion and recovery theorem. It does not use the lower bound on the number of sites in [genus.md](genus.md).

**Verdict.** The assertion holds in oriented $S^3$. In the recognition test use charts preserving the orientation of the ambient ball. A change of seam convention must preserve the orientation of the copy being inserted. A mirror can destroy the fresh zero, as the example below shows.

More explicitly, fix any finite list $S$ of Jones evaluations at complex roots of unity or at units of finite commutative rings. There exist an odd prime $m$ and a fixed two-string ball with two choices of attaching map, all depending only on $S$. For any oriented nontrivial prime $K$ of determinant one with $V_K(-2)\ne0$ in $\mathbb F_m$ and any unordered finite system of $k\ge1$ disjoint nonperipheral tethers with separate endpoints, there are choices at all sites giving a prime oriented knot $J$ with
$$
 \det J=1,\qquad V_J|_S=V_K|_S,\qquad V_J(-2)=0\quad\text{in }\mathbb F_m.
$$
Here the middle equality denotes equality of the individual test values. The oriented output determines the input pair with its entire system of tethers up to orientation-preserving pair homeomorphism. Fixing one construction per input class therefore defines an injection. This includes every input passing $S$ with the stated nonvanishing condition. For the short sites and parallel copies the added crossing cost is at most $C(S)k$. No claim of a crossing bound for an arbitrary embedded system is needed.

## 1. Parameters

Let $I$ be the horizontal matching and $e$ the vertical one, with $[1]=AI+A^{-1}e$, $e^2=de$, $d=-A^2-A^{-2}$, $t=A^{-4}$. At an old complex test other than $-1$, the two eigenvalues $A,-A^{-3}$ are distinct roots of unity, so the braid generator has finite order. At a finite test in $B$ work in the free finite algebra $B[A]/(A^4-t^{-1})$, which contains $B$ injectively. The braid is invertible there with inverse $A^{-1}I+Ae$, so again its order is finite. Include $-A^3$ among the units whose orders divide the common even period $D$. One can include $\ell-1$ for each odd prime divisor $\ell$ of the characteristics of all the finite test rings. Use $D=2$ for an empty list.

Take a prime $q\equiv1\bmod D$. For an elementary choice, any prime divisor of $\Phi_D(D)>1$ is coprime to $D$ and the order of $D$ modulo that prime is $D$, by separability of $X^D-1$ there. The positive odd number $3\cdot 2^{q-1}-1$ is $2\bmod q$, so it has a prime divisor $m\not\equiv1\bmod q$ with $m\notin\{2,3,q\}$. The optional factors $\ell-1$ in $D$ ensure $m\ne\ell$ by reduction of the same number modulo $\ell$. Since $q\nmid m-1$,
$$
 \gcd(q,\operatorname{lcm}(D,\operatorname{ord}_m(2)))=1.
$$
Choose $L\ge2$ satisfying $q^2L+q+1\equiv0$ modulo this least common multiple. Set
$$
 s=qL+1,\qquad p=qs+1,\qquad P=pqs.
$$
Then $L\equiv-2\bmod D$, only $p$ is even among $p,q,s$, these three integers are pairwise coprime, and $\gcd(L,s)=1$.

## 2. Signed slope and integral homology

Use the torus covering the four marked points of a tangle boundary. Write $x$ for the lift of a horizontal cap arc and $f$ for the lift of a vertical one. They form an integral basis. A slope $a/b$ denotes the unoriented primitive class $b x+a f$. Fix the relative sign so that appending $[1]$ sends $x$ to $x+f$ and fixes $f$ up to simultaneous sign. Indeed the adjacent endpoint half twist lifts to one Dehn twist about the lifted arc. This can also be read from the pillow model by lifting its square, a full twist around the pair that lifts to twists on two parallel circles. A quarter turn interchanges the two axes and has positive determinant, so it acts projectively by $(b,a)\mapsto(-a,b)$. These moves give the rational tangle fractions used below. The trivial horizontal filling has meridian $x$. For the rational slope convention and its classification see [Sakuma, §4.1, Fig. 7](https://arxiv.org/pdf/2002.00564#page=23).

The three terms in the row $T$ are
$$
 \operatorname{rot}([p]),\qquad \operatorname{rot}([-q]),\qquad
 \operatorname{rot}([q]+\operatorname{rot}([-L])).
$$
Their fractions are $-1/p,1/q,-L/s$. To fix the relative signs of the inner and outer coordinates, start with a disk with three disjoint disks removed along its real diameter. Cross this surface with $S^1$ and quotient by conjugation on both factors. Before removing the holes this gives the two horizontal arcs in a ball. In fact take a rectangle for the disk, keep the real coordinate and divide the transverse annulus by simultaneous reflection of the interval and the circle. Its quotient is a disk with two branch points. Removing smaller symmetric rectangles centered along the diameter removes three smaller such balls in a horizontal row. Thus filling the holes by rational tangles is precisely the indicated horizontal sum. Orient **all** base circles as boundaries of their own disks, so $x_0=x_1+x_2+x_3$ on the product, with $0$ the outer circle. The same fiber $f$ is used on all four. These product markings give the same horizontal and vertical conventions in every ball.

A rational filling of fraction $a_i/b_i$ kills $b_i x_i+a_i f$. It extends the circle fibration with multiplicity $b_i$ for $b_i>0$. In meridian-longitude coordinates of the filling torus, the preimage of $f$ is a primitive slope with longitude coefficient of absolute value $b_i$. The corresponding circle action by rotations of the disk and circle factors extends the slope to a model Seifert solid torus. A linear change of boundary coordinates, with a half-period translation if needed, commutes with simultaneous conjugation. Conjugation reverses the circle action parameter and preserves its orbits as a family. This also proves that the quotient is a Seifert **orbifold**, including after a boundary re-marking. Upstairs the base is a disk with cone orders $p,q,s$. The manifold $H$ is irreducible by [Hatcher, Proposition 1.12](https://pi.math.cornell.edu/~hatcher/3M/3M.pdf#page=19). Its fundamental group surjects onto $C_p*C_q*C_s$ by killing the fiber. It cannot be a solid torus. The torus boundary is therefore incompressible, since compression in an irreducible manifold would make it a solid torus.

The integral homology presentation has generators $x_1,x_2,x_3,f$ and relations
$$
 p x_1-f=0,\qquad q x_2+f=0,\qquad s x_3-Lf=0.
$$
The signed minors include $P,qs,ps,Lpq$ up to sign. The identity $-qs+ps-Lpq=p(s-Lq)-qs=1$ proves that the relation matrix has rank three and primitive image. An explicit isomorphism to $\mathbb Z$ sends
$$
 (x_1,x_2,x_3,f)\longmapsto(qs,-ps,Lpq,P),\qquad x_0\longmapsto -1.
$$
Thus the vertical closure kills $f$ and has homology of order $P$, and the horizontal closure kills $x_0$ and has trivial homology. The kernel slope is precisely $1/P$, since $P x_0+f$ dies. The fiber slope is $\infty$. Absolute closure orders alone would leave the sign ambiguous.

Now rotate $T$ and append $[P]$. On the pair (kernel slope, fiber slope) the two operations act by
$$
 (1/P,\infty)\ \longmapsto\ (-P,0)\ \longmapsto\ (0,P).
$$
The corrected piece has peripheral image all of $\mathbb Z$ with kernel $\mathbb Z x$. Closing it vertically gives trivial first homology and closing it horizontally gives $\mathbb Z$. By [Lickorish–Millett, pp. 349–350](https://web.math.ucsb.edu/~millett/Papers/1986Millett6LickorishCommMathHelv.pdf#page=2), the respective links have one and two components. The former excludes internal circles, and the latter forces exactly the horizontal pairing. One may also see the pairing directly. The first term in $T$ has vertical pairing, the second is diagonal, and the third is horizontal because $L$ is even and $s$ odd. Concatenation gives the vertical pairing without a circle, and rotation and the even correction give the claimed horizontal pair.

The two seam choices use $0$ or $D$ half twists on the endpoints of one horizontal cap. The latter acts by $x\mapsto x$, $f\mapsto f\pm D x$. Both choices preserve the kernel and pairing. Their fiber classes $x+P f$ and $(1\pm DP)x+P f$ have distance $DP^2>0$. These choices will prevent a match to a prescribed slope.

## 3. Old values, fresh zero and orientation

At every old test used to choose $D$, the integer boxes in the three displayed terms reduce respectively to $[0]$, $[-1]$, and $[1], [2]$. The correction and optional cap twist reduce to zero crossings. Each difference is a multiple of $D$, so the bracket in any exterior agrees with that of the reduced picture. Also every box keeps its endpoint permutation. Whichever orientations the two local strands have, the writhe of an integer twist is its signed exponent times a fixed sign determined by those orientations. Consequently the change in total writhe is a multiple of $D$ and the normalization is unchanged. The reduced row is isotopic relative to its ends, as an unframed tangle, to
$$
 e+[1]+[-2].
$$
In particular the last term has fraction $-1/(1-1/2)=-2$. The remaining crossing next to the cap is a curl. Rotation leaves the horizontal identity after its removal. This argument applies in any exterior and works over rings with zero divisors without dividing by $d$. The complex test at $-1$ follows from the determinant calculation below. Indeed $V_K(1)=1$ and $V'_K(1)=0$ for knots, the latter by differentiating the skein relation at a crossing and using the two-component value $-2$ at $1$. Thus $V_K(-1)\equiv1\bmod4$ by Laurent expansion modulo $(t-1)^2$, fixing the sign from the absolute determinant.

At the fresh specialization work over a finite extension of $\mathbb F_m$ containing $A$ with $A^{-4}=-2$. Put $y=-A^{-4}=2$. Since $d^2=2-y-y^{-1}=-1/2$ we can split using the idempotent $e/d$ to obtain
$$
 A^{-n}[n]=I+(y^n-1)e/d,\qquad n\in\mathbb Z.
$$
The first rotated box is $e$ up to a unit because $y^p=1$. Its product with the second rotated box, up to a unit, is
$$
 e\big((y^{-q}-1)I/d+e\big)
   = \frac{y^{-q}-1+d^2}{d}\, e=0,
 \qquad y^{-q}=3/2.
$$
All remaining operations preserve zero. In particular the normalized Jones value of every knot containing the oriented copy vanishes there.

For recognition, the bracket pair is zero exactly when the two closures by $I,e$ both vanish. The pairing matrix on matchings with a single circle assigned value one is
$$
 \begin{pmatrix}d&1\\1&d\end{pmatrix},\qquad
 d^2-1=-3/2\ne0.
$$
Equivalently every exterior closure vanishes, by linearity. This property is intrinsic under orientation-preserving re-marking since one can transfer the exterior by the boundary map, extending it over the complementary ball. Framing and writhe factors are units. This also avoids choosing a preferred ordering of the four points when comparing different outputs.

There is a concrete limit on the phrase “any further seam change” in [zero.md](zero.md). For no old tests take $D=2$, $q=3$, $m=11$, $L=4$, $s=13$, $p=40$ and $P=1560$. Use $d=4\bmod11$. Mirroring interchanges $y=2$ and $y=6$. For the latter, ignoring invertible scalar factors, the first two rotated terms multiply to $3e$, the third is $3I+e$, and the row is $10e$. Since $6^{1560}=1\bmod11$, rotation and correction give $10I$, which is nonzero. This check uses $(aI+be)(cI+he)=acI+(ah+bc+dbh)e$. A positive chart on the inserted ball suffices for every use in the proof. The gluing of the two **induced boundary orientations** reverses orientation as usual.

## 4. Drilling and prime output

Here are the dependencies on [mark.md](mark.md), independently checked in the present case. Write $M=\Sigma_2(K)$, an integral homology sphere. Each old tether neighborhood is a ball with two caps and a standard connecting interval, obtained from small endpoint balls and a tube along the arc. Upstairs it is a solid torus $V_i$ with meridian $x_i^{\rm old}$ from the cap and core the lifted interval. Remove their interiors to get the connected $Y$. Write $\mathcal Y$ for its quotient orbifold.

Use the orientable suborbifold conventions of [Boileau–Maillot–Porti, Chapter 3](https://mat.uab.cat/~porti/main.pdf#page=49), abbreviated BMP. An embedded sphere intersects the original knot evenly. Since all cone orders are two, the spherical suborbifolds have zero or two cone points and there are no bad ones. A disjoint sphere bounds a ball missing $K$, hence missing the removed balls since each meets $K$. In the twice-punctured case primeness provides a ball containing a single trivial arc. If a drilled ball were inside, its tether would be peripheral. The truncated exterior of the trivial arc retracts onto its meridional annulus on the peripheral torus. So this discal orbifold also remains in $\mathcal Y$. This proves irreducibility of $\mathcal Y$, whence of $Y$ by [BMP, Theorem 3.23 and remark](https://mat.uab.cat/~porti/main.pdf#page=63) applied through the common universal cover.

A compressible torus boundary would force $Y$ to be a solid torus. In that case or if $Y=T^2\times I$, gluing back the $V_i$ expresses $M$ as a union of two solid tori. Their meridians would have distance one by integral homology, giving $M=S^3$, impossible by [Sakuma, Theorem 4.8](https://arxiv.org/pdf/2002.00564#page=29). All boundaries are incompressible and the product is excluded.

Use either corrected marker at each site, matching $x$ with $x_i^{\rm old}$. The pairing gives a knot with the original orientation outside the balls. The double covers glue along connected torus covers of the pillows to give $N=\Sigma_2(J)$. For each peripheral group the meridian relation kills the same class in $H_1(Y)$ as before and a complementary generator eliminates the free generator of that copy of $H_1(H)$. The gluing graph is a tree, so Mayer–Vietoris yields
$$
 H_1(N)=H_1(Y)/\langle x_i^{\rm old}\rangle_{i=1}^k
       \cong H_1(M)=0.
$$
The slope symbols in the quotient denote their images in $H_1(Y)$. This proves the determinant and the remaining test. Gluing irreducible manifolds along incompressible boundary tori gives an irreducible $N$ with injective seam groups and injective $\pi_1Y$. The torus subgroup rules out the unknot. A nontrivial connected sum would lift to a connected sum of two covers different from $S^3$ by the branched covering theorem, contradicting irreducibility.

## 5. Why a minimal toric system contains every seam

Fix a minimal toric splitting system $\mathcal C$ of $\mathcal Y$ by [BMP, Theorem 3.3](https://mat.uab.cat/~porti/main.pdf#page=51). Consider the piece $Q$ adjacent to an old boundary torus of $Y$ after cutting along all lifts of $\mathcal C$. Those lifts are incompressible by [BMP, Corollary 3.20](https://mat.uab.cat/~porti/main.pdf#page=62), since incompressibility gives orbifold fundamental group injection. In particular $Q$ has incompressible torus boundary.

If $Q=T^2\times I$, the involution preserves $Q$ and its two ends individually, because the old boundary is the connected cover of a pillow. By [Meeks–Scott, Theorem 8.1, as stated by Dinkelbach–Leeb, p. 1170](https://msp.org/gt/2009/13-2/gt-v13-n2-p15-s.pdf#page=42) this is a product action. The finite action on the interval fixing its ends is trivial. Downstairs the quotient is a pillow collar either making an old cut boundary-parallel or using all of the connected old region, the latter contradicting $Y\ne T^2\times I$. Also $Q$ cannot be the orientable twisted interval bundle over the Klein bottle. Its zero section would be a closed one-sided surface in $M$, impossible since such a surface admits a loop meeting it once modulo two. Realize the cut pieces by removing open collars to view them as embedded submanifolds.

Consequently, if $Q$ is Seifert, its boundary fiber slope is unique by [Hatcher, Lemmas 1.14–1.15](https://pi.math.cornell.edu/~hatcher/3M/3M.pdf#page=21). The solid torus is excluded by incompressibility, and the other two exceptional cases there are nonorientable. The same uniqueness holds on the marker side, which has one incompressible boundary, and whose group surjects onto the non-virtually-abelian free product above. Choose the seam option whose fiber differs from that of $Q$ if $Q$ is Seifert. This is possible independently at every seam by the distance computation in §2, even for several seams on the same $Q$. If $Q$ is not Seifert either option suffices.

In $\mathcal O=(S^3,J,2)$ take $\mathcal F$ to be $\mathcal C$ together with all the seams. The orbifold is irreducible by primeness or BMP Theorem 3.23. All these cuts are incompressible. Indeed their lifts inject into $N$ by the preceding arguments. A kernel element downstairs must have trivial double-cover monodromy, so it lifts and is trivial. A compression would kill a power of the infinite-order boundary of a compressing disk, since a discal orbifold has finite fundamental group. There are no parallel members by [BMP, Corollary 3.13](https://mat.uab.cat/~porti/main.pdf#page=58). A product component between two old cuts or an old cut and a seam would contradict essentiality in $\mathcal Y$. A product component between seams would exhaust $\mathcal Y$ and give $Y=T^2\times I$. The inserted pieces have only one boundary each. The pieces after cutting are Seifert or atoroidal by construction.

Suppose **any** subsystem giving such a splitting omits a seam $S$. In the piece $W$ containing $S$, it is still incompressible and cannot be boundary-parallel, since a parallelism would exhibit a parallel pair in $\mathcal F$. Thus $W$ is not atoroidal. If $W$ is Seifert, pull back its fibration to the component $U$ of the manifold cover over $W$ containing the lift of $S$. This is a Seifert manifold since the orbifold fiber charts lift to ordinary Seifert charts. The manifold $U$ is irreducible as a piece cut from $N$ on incompressible tori. Its base is orientable, for a simple orientation-reversing base loop away from the cone points would lift to a Klein bottle in $N$.

Every torus over an omitted cut inside $U$ is incompressible. Apply [Hatcher, Proposition 1.11](https://pi.math.cornell.edu/~hatcher/3M/3M.pdf#page=17) to them, or successively to each after the previous cuts. An incompressible closed torus qualifies as essential in the surface terminology of that proposition. A horizontal torus is impossible. The orientable base gives coherent orientations to the regular fibers. On a connected oriented transverse torus the intersection sign is constant, so a regular fiber meeting it has nonzero algebraic intersection. This contradicts $H_2(N;\mathbb Z)=0$. The same argument works in each cut component. Thus one can make the tori vertical, cutting one at a time and pulling back the fibration by the isotopies supported off the already cut boundary. This does not require equivariant isotopies upstairs.

The resulting Seifert structures on the full cut pieces induce matching slopes at the lifted seam. In particular $Q$ would be Seifert. Uniqueness on both sides contradicts the choice of the seam. Hence every sufficient subsystem retains all seams. The remaining minimality is that of $\mathcal C$ in $\mathcal Y$. BMP Theorem 3.3 now gives uniqueness up to orbifold isotopy **downstairs**, which is the assertion required for recovering the branch pair.

## 6. Recognition, restoration and cost

Select terminal pieces of this canonical system with underlying ball, one pillow boundary, two strings and zero bracket pair at the fresh specialization in an oriented chart. Every inserted piece qualifies by §3. Every other candidate is entirely on the old side and survives as a tangle ball in $K$ when the inserts are removed and the original caps restored. This includes the possibility that the old side itself is a terminal ball. Its vanishing would imply $V_K(-2)=0\bmod m$, a contradiction. Thus the selection recovers exactly the inserted pieces and their total number. A homeomorphism between oriented output types can be taken to respect the orbifold structures, using standard tubular charts at the knots, then adjusted by the splitting isotopy to respect this selection.

For each selected piece, the kernel of the peripheral map on integral homology of its connected double cover recovers the old meridian slope. To see why this also gives a well-defined embedded arc after restoration, model the old solid torus by $S^1\times D^2$ with conjugation in both factors. The quotient has the two caps and the image of $S^1\times\{0\}$ joins them, exactly the regular neighborhood of the old tether. A boundary map preserving the meridian is isotopic as a four-pointed sphere map to the quotient of an affine torus map by the [pillowcase mapping class description in Floyd et al., §4](https://amj.math.stonybrook.edu/html-articles/Files-2015-2024/17-71/index.html). Its translation has order dividing two. In longitude-meridian coordinates its linear part has columns $(\epsilon,a),(0,\epsilon')$, for $\epsilon,\epsilon'=\pm1$. It therefore extends by
$$
 (z,w)\longmapsto
  (\delta z^\epsilon,\ \delta' z^a w_*),
 \qquad \delta,\delta'=\pm1,\quad
 w_*=\begin{cases} w&\epsilon'=1,\\ \bar w&\epsilon'=-1.\end{cases}
$$
This extension commutes with conjugation and takes core to core. Implement the remaining boundary isotopy on a collar with four product strands away from the core. Extending simultaneously in all the old balls carries the entire tether system. The surviving oriented pieces of the knot fix the orientation after restoration.

For a face diagonal, a thin disk about its projection and short terminal strands has the standard two-cap marking. At a crossing, slide the endpoints of the vertical interval slightly out on two adjacent rays while keeping its interior strictly between the two strand heights. This gives a projected arc in the sector cutting off a corner and leaves the old crossing in place. Small disjoint neighborhoods suffice for finitely many sites with distinct endpoints. An arbitrary finite number of close parallel copies can use disjoint narrow strips with separate endpoint segments. The two choices have drawings using at most
$$
 C(S)=p+2q+L+P+D
$$
new crossings in these standard disks, by counting the displayed integer boxes, the correction and the cap twist. Positive planar rotation of the disk costs no crossing. If $s(K)$ such sites lie in distinct individual orbits of oriented pair homeomorphisms, all $\binom{s(K)+k-1}{k}$ multisets give distinct output types by recovery of those orbits with their multiplicities.

**Extension and scope.** With $k\ge3$ the construction works for any oriented prime input with the fresh nonvanishing condition, keeping its entire double-cover first homology and its test values. The number of boundary components already excludes a solid torus and a torus product for $Y$. Every knot double cover is a mod-two homology sphere by the component formula, so $M,N$ still exclude one-sided surfaces and have zero integral $H_2$. Absolute determinant and the congruence in §3 still fix the value at $-1$. The proof provides a comparison with actual prime knot types. It gives no lower bound on $s(K)$ on its own, no general bound on reduced mod-two Khovanov rank, and no decision on detection or a positive finite prime exception count. The new outputs all fail the fresh test.
