# A finite test for the symmetry in proposal B

Take $H=(12)(34)(56)$ on a ball with six points in cyclic order. Apply any word of at most eight adjacent signed half twists on the sphere using generators $1,\ldots,5$, so the last and first points are not consecutive in this generating list. Include both orientations of every generator. We compare **every pair** of the resulting rational three-string tangles up to unframed isotopy fixing the boundary. The depth is word length in this generating list, with no claim about minimum knot crossing number.

If two such tangles have proportional bracket vectors, their caps agree geometrically. This includes the proposed comparison with the spatial flip $i\mapsto 7-i$, which conjugates generator $j$ to $6-j$ and preserves $H$. A negative search for a counterexample in this orbit has no implication for unrestricted Jones detection.

## Why this test can find a genuine counterexample

The [probe in Note 09, §§1–7](../../Detection_9/jones-moment-09/closures.tex) supplies an exterior $Z_H$ such that $W\cup Z_H$ is the unknot exactly for $W$ isotopic to $H$ relative to the boundary. This is an earlier project input for the proposed positive branch only.

Suppose two rational tangles had proportional vectors over the rational function field and were geometrically different. Applying the inverse of the first boundary braid reduces them to $H$ and $W$ with the same properties. Each vector is primitive over the Laurent ring because braid matrices are invertible there and $H$ is a basis vector. Thus the scalar is a Laurent unit. Glue to $Z_H$. The resulting bracket agrees with the unknot bracket up to a signed monomial. Its absolute value at $A=1$, with the first circle normalized to one, forces a single component since a link with $s$ components has absolute value $2^{s-1}$ there. The normalized Jones monomial equals one by value and derivative at one. The probe would certify nontriviality. A finite-field coincidence alone could never certify this positive branch.

## How the finite exclusion is certified

The five basis vectors are the noncrossing matchings of the six points. Set $x=A^{-2}$, $d=-x-x^{-1}$. With the scalar crossing monomial removed, a positive or negative move has matrix $I+x^{\pm1}e_i$. The turnback $e_i$ joins adjacent endpoints and pairs their former partners, or multiplies by $d$ if the endpoints are already paired. Opposite moves are inverses. Global reversal of the sign convention amounts to mirroring all words and leaves the exhaustive result unchanged.

The [program](caps.py) computes the projective vector over a prime field, dividing by the first nonzero entry. Different vectors separate tangles because the bracket is invariant up to a framing monomial. Equal vectors are **never** assumed to imply isotopy. The following independent check is made on every merge.

Write the braid for the new word as $\beta$ and for the earlier representative as $\gamma$, acting on the left, newest move first in the product. The six boundary meridians have product one. Their inclusion into the exterior of $H$ is the map
\[
 q=(a,a^{-1},b,b^{-1},c,c^{-1})\ \text{into the free group on }a,b,c.
\]
Use the Artin action $\sigma_i\colon(u,v)\mapsto(uvu^{-1},u)$ on adjacent generators. The new inclusion has coordinates $q\beta_*^{-1}$. Appending the move $g$ precomposes it with $g_*^{-1}$. Applying the letters of the earlier word in reverse chronological order gives $q\beta_*^{-1}\gamma_*$. Check that its entries multiply to the identity in adjacent pairs, by free reduction.

This tests the images of three simple disjoint curves enclosing the old caps. If they vanish they bound embedded disks in the new exterior by Dehn's lemma. Make these disks disjoint by innermost-circle surgery. The disks separate the old two-point patches and isolate one new strand per patch. Each strand is unknotted in its ball. Indeed every strand of a rational tangle is individually boundary parallel if the others are ignored. Close it by the designated boundary arc of its patch. This gives an unknot, since any two boundary arcs between those ends are isotopic when the other marks are ignored. The disk spanning that closure can be confined to the corresponding ball by removing intersections with its boundary. Thus all three strands can be put on the old cap arcs simultaneously. This proves the required isotopy. If a word check fails, the program stops with an unresolved collision.

All ten moves are taken from each new representative. The isotopy just proved is preserved by any subsequent boundary braid. Thus induction on word length justifies using each representative only once. The count also checks projective flip symmetry, which for the involution on matching coordinates means eigenvalue $1$ or $-1$ in the two odd fields.

## Results

| Depth | New representatives | Cumulative | Merges checked at this depth | New flip-fixed classes |
|---:|---:|---:|---:|---:|
| 0 | 1 | 1 | 0 | 1 |
| 1 | 4 | 5 | 6 | 0 |
| 2 | 14 | 19 | 26 | 2 |
| 3 | 44 | 63 | 96 | 4 |
| 4 | 145 | 208 | 295 | 9 |
| 5 | 476 | 684 | 974 | 28 |
| 6 | 1,615 | 2,299 | 3,145 | 79 |
| 7 | 5,646 | 7,945 | 10,504 | 206 |
| 8 | 20,384 | 28,329 | 36,076 | 516 |

All 51,122 merges passed in each of two runs. The 845 fixed classes have genuine geometric symmetry. A separate model verifier repeated the first field with an independently implemented action, normalization and reverse-direction comparison and obtained the same counts. The second field is a replication. The correctness of the negative result uses the disk checks, not any probability assumption.

~~~sh
python3 -IB caps.py 8 1000000007 37 | cmp - caps-37.txt
python3 -IB caps.py 8 998244353 179 | cmp - caps-179.txt
~~~

The computation distinguishes this finite set only. [Kwon's bracket classification](https://arxiv.org/abs/1401.7259) addresses reduced alternating rational three-tangles. No alternating hypothesis is used in this finite calculation.
