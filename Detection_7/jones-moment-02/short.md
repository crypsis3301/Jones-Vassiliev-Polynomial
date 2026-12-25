# Short chords and connected coefficients of the Jones polynomial

Fix a labelled, oriented, classical knot shadow with \(n\) crossings. The two visits to each crossing give a chord of the traversal circle. Two vertices of the interlacement graph \(G\) are adjacent when their visits alternate. Resolve the crossings by independent fair signs and denote the resulting knot by \(K\). Write \(c(K)\) for its crossing number and normalize \(V_{\bigcirc}=1\).

A short chord can trace a loop surrounding a complicated part of the diagram. We count the crossings that interlace it. A chord with at most \(M\) visits on one side has degree at most \(M\). Moreover, even a long chord can meet at most \(2M\) such short chords. This second bound lets us separate many small configurations while allowing their long chords to interlace one another.

**Short-chord theorem.** For each integer \(d\ge2\) there is a \(\delta_d>0\) independent of \(M\) with the following property. Fix an integer \(M\ge1\). Call a chord short if the smaller of the two numbers of visits strictly between its ends is at most \(M\). If at most \(\delta_d n\) chords are long, then
\[
 \Pr\big(c(K)=n,\ V_K=1\big)
     = O_{d,M}\big(n^{-(d-1)/3}\big).                         \tag{1}
\]
The same proof works with exponent \(\theta(d-1)\) for any fixed \(0<\theta<1/2\), allowing the constant to depend on \(\theta\). In particular, for a target \(o(n^{-D})\) one can first choose \(d>3D+1\), then choose \(M\) as large as needed in a complementary argument.

We give the two estimates behind (1) separately, since both apply without a chord length bound.

## Small components and crossing number

**Component lemma.** If \(G\) has \(b\) connected components of order less than \(a\), where \(a\ge2\), then
\[
 \Pr(c(K)=n)\le (1-2^{1-a})^b.                              \tag{2}
\]
In particular one can take \(a=d\).

Let \(C\) be such a component. Mark all its visits on the traversal circle. A chord outside \(C\) has both visits in a single gap between successive marks. Indeed it interlaces no member of \(C\), so each chord of \(C\) lies on one side of it. If the outside chord had visits in two distinct gaps, each side would contain marks. The two nonempty groups of chords of \(C\) on opposite sides would have no edge between them.

Each gap containing visits therefore traces an arc whose internal crossings involve only that arc. To see the resulting connected sum on \(S^2\), cut the arc at regular points just inside the gap. Take a thin closed regular neighborhood of the intervening planar graph, meeting the remainder in two short end segments. The rest of the curve is connected, so it lies in one complementary disk of the neighborhood. The boundary of this disk meets the diagram twice and separates the crossings of the gap from all others. Closing the pieces along the boundary gives two diagrams with crossing counts adding to the original count. Repeat on the remaining piece for the other gaps. The diagram on the crossings of \(C\) alone is thus a connected-sum factor. This also covers the case of a single component, when there are no gaps to remove.

Fix a regular base point for that factor. The assignment making the first visit to each crossing an overpass gives a descending diagram and hence the unknot. Indeed the traversed arc can be drawn with strictly decreasing height and closed at the base point by a vertical segment. Horizontal segments joining the arc to the closing segment at each height sweep out an embedded disk. This assignment depends only on the \(|C|\) signs of the factor. Whenever it occurs, the other factors give a diagram of \(K\) with at most \(n-|C|\) crossings. These events for distinct components use disjoint signs and each has probability \(2^{-|C|}\ge2^{1-a}\), proving (2).

## Why take the logarithm

A mixed difference of the Jones polynomial can see a disconnected set of chords by multiplying contributions on the separate pieces. We need a coefficient that vanishes on just such a choice, even when the pieces are joined by other, unchosen chords.

Use a bit for each crossing, with the value one for a positive sign. Write
\[
 f_j=[u^j]V_K(1+u),\qquad
 g_j=j![u^j]\log V_K(1+u).
\]
The logarithm is formal since \(V_K(1)=1\). The unique multilinear polynomial on the bits representing \(f_j\) is integral of degree at most \(j\). On a set \(S\) of exactly \(j\) distinct bits its monomial coefficient is
\[
 W(S)=\sum_{T\subseteq S}2^{|S|-|T|}(-2)^{\nu(T)},           \tag{3}
\]
where \(\nu(T)\) is the nullity of the adjacency matrix of \(G[T]\) over \(\mathbb F_2\). These facts follow from the skein difference and the component count for simultaneous oriented smoothings in [the proof of the top difference](star.md#the-top-difference). Set \(W(\varnothing)=1\). Expanding the logarithm, every term contributing to \(g_j\) is an integral multiple of \(f_{i_1}\cdots f_{i_k}\) with positive indices adding to \(j\), since \(j!/k\) is integral for \(1\le k\le j\). Thus \(g_j\) is also integral of degree at most \(j\).

To get a monomial in \(j\) distinct bits from this product, each factor must contribute its top degree and the chosen sets must be disjoint. We can therefore compute this coefficient using commuting variables \(x_v\) satisfying \(x_v^2=0\). Put \(x_T=\prod_{v\in T}x_v\). For \(|S|=j\), the coefficient in \(g_j\) is
\[
 j![x_S]\log\left(\sum_{T\subseteq S}W(T)x_T\right).
\]
In this ring (3) gives the factorization
\[
 \sum_{T\subseteq S} W(T)x_T
 =\prod_{v\in S}(1+2x_v)
     \sum_{T\subseteq S}(-2)^{\nu(T)}x_T.
\]
The first factor contributes only degree one to the logarithm. The alternating adjacency matrix has even rank. Write
\[
 t=\tfrac14,\qquad h(T)=t^{\operatorname{rank}_{\mathbb F_2}(G[T])/2},
 \qquad
 \kappa(S)=[x_S]\log\left(\sum_{T\subseteq S}h(T)x_T\right),
\]
where the rank means adjacency rank. Since \((-2)^{\nu(T)}=(-2)^{|T|}h(T)\), the coefficient of the monomial on \(S\) in \(g_j\) for \(j\ge2\) is
\[
                    j!(-2)^j\kappa(S).                        \tag{4}
\]
If \(G[S]\) is disconnected, the ranks add across its components, so the series for \(h\) factors across them. The logarithm is a sum over components and \(\kappa(S)=0\). All these computations take place over \(\mathbb Q\) before reducing any integer coefficients modulo a modulus.

## Three nonzero coefficients

For each of the following induced graphs on \(j\ge2\) vertices, (4) is nonzero.

* **Star \(K_{1,j-1}\).** Let \(x\) mark the center and let \(P=\prod_i(1+x_i)\) over the leaves. The rank is two exactly when the center and at least one leaf are present, and zero otherwise. The series inside the logarithm is \(P+x(tP+1-t)\). The coefficient of \(x\) in its logarithm is \(t+(1-t)/P\), giving
  \[
                  \kappa(K_{1,j-1})=(-1)^{j-1}(1-t).
  \]

* **Path \(P_j\).** The adjacency rank is \(2\lfloor j/2\rfloor\), by eliminating the first two vertices as a nonsingular pair and continuing on the shorter path. Exponentiating the defining logarithm gives
  \(h(S)=\sum_\pi\prod_{B\in\pi}\kappa(B)\),
  summed over set partitions of \(S\). For a path, every contributing block is connected and hence an interval. Decomposing at the first interval gives the ordinary generating functions
  \[
    H(z)=\sum_{j\ge0}t^{\lfloor j/2\rfloor}z^j
        =\frac{1+z}{1-tz^2},\qquad
    H(z)=1+\left(\sum_{j\ge1}\kappa(P_j)z^j\right)H(z).
  \]
  Thus \(\kappa(P_j)=(-1)^{j-1}(1-t)\) for \(j\ge2\).

* **Clique \(K_j\).** The adjacency matrix over \(\mathbb F_2\) is the identity plus the all-ones matrix, with nullity zero for even \(j\) and one for odd \(j\). Every subset again induces a clique. The set partition identity now gives the exponential generating function
  \[
    \sum_{j\ge1}\kappa(K_j)\frac{z^j}{j!}
      =\log\left(\cosh(z/2)+2\sinh(z/2)\right)
      =\log\left(\frac{3e^{z/2}-e^{-z/2}}2\right).
  \]
  Expanding \(\log(1-e^{-z}/3)\) near zero gives
  \[
      \kappa(K_j)=(-1)^{j+1}\sum_{\ell\ge1}\frac{\ell^{j-1}}{3^\ell}
                  \ne0\qquad(j\ge2).
  \]

## Many connected patterns

**Pattern lemma.** Suppose \(L\) disjoint vertex sets of order \(d\) each induce a path, a star \(K_{1,d-1}\), or a clique in \(G\). Choose one applicable description for each set. Mark an endpoint for a path, the center for a star, and any vertex for a clique. Allow edges between distinct sets only between their marked vertices. There is a prime \(p_d\) depending only on \(d\) such that for any positive power \(m\) of \(p_d\), and any prescribed residues \(a_2,\ldots,a_d\),
\[
 \Pr\big(g_j\equiv a_j\bmod m\text{ for all }2\le j\le d\big)
 \le m^{-(d-1)}+\exp(-2^{3-2d}L/m^2).                       \tag{5}
\]
This holds conditionally on any fixed signs off the selected sets. In particular, \(V_K=1\) has probability \(O_{d,\theta}(L^{-\theta(d-1)})\) for fixed \(0<\theta<1/2\) and \(L\ge1\).

Choose a prime avoiding the finitely many nonzero integer coefficients (4) just computed for \(2\le j\le d\). For any nonzero frequency vector modulo \(m\), let \(j\) be the largest index with \(\lambda_j\ne0\bmod m\) in the phase \(F=\sum_{i=2}^d\lambda_i g_i\), taking zero representatives above \(j\). Keep \(j\) bits from each set, including the mark, so they still induce the corresponding graph of order \(j\). For paths take the initial segment from the mark. Freeze the other bits. Index the unmarked bits by \(1,\ldots,j-1\) in each set, and group bits of the same index into a vector \(X_i\) of length \(L\). Denote the marked bits by \(Y_b\) for \(1\le b\le L\).

A monomial using one bit of every vector \(X_i\) and a marked bit has degree \(j\). Its coefficient is zero if it uses more than one set. Indeed, a set contributing unmarked bits without its own mark has no edge to the other chosen vertices. Hence the induced graph is disconnected and (4) vanishes. For a choice from just set \(b\), the coefficient is \(\lambda_j c_b\), where \(c_b\) is a unit modulo \(m\) by construction. Freezing signs cannot change these coefficients of degree \(j\).

Put \(e_m(x)=\exp(2\pi\mathrm i x/m)\). Apply Cauchy–Schwarz successively to difference \(X_1,\ldots,X_{j-1}\), using an independent copy \(X_i'\) at each step. In one step, with \(Z\) denoting all other variables, one uses
\[
 \big|\mathbb E_{X,Z}e_m(F)\big|^2
 \le \mathbb E_Z\big|\mathbb E_X e_m(F)\big|^2
 = \mathbb E_{Z,X,X'}e_m\big(F(X,Z)-F(X',Z)\big).
\]
After \(j-1\) steps every term missing a vector has disappeared. The degree bound makes all remaining terms involving marks equal in sum to
\[
       \sum_{b=1}^L \lambda_j c_b Y_b
           \prod_{i=1}^{j-1}(X_{i,b}-X'_{i,b}).
\]
Average over the marks and take absolute values. Independently for each \(b\), the coefficient of \(Y_b\) is nonzero modulo \(m\) with probability \(2^{1-j}\). In that case the average over \(Y_b\) has modulus at most \(\cos(\pi/m)\). Thus
\[
 \big|\mathbb E e_m(F)\big|^{2^{j-1}}
 \le \big(1-2^{1-j}(1-\cos(\pi/m))\big)^L.
\]
Since \(1-\cos(\pi/m)\ge2/m^2\), taking the root bounds the bias by \(\exp(-2^{3-2d}L/m^2)\). Fourier inversion, with the zero frequency contributing \(m^{-(d-1)}\), proves (5). For the final assertion use zero residues and, for sufficiently large \(L\), take \(m\) to be the largest power of \(p_d\) at most \(L^\theta\).

**Connected sets lemma.** Let \(r\) be the diagonal Ramsey number for cliques or independent sets of size \(d-1\), and put
\[
               R(d)=1+\sum_{i=0}^{d} r^i.
\]
If \(G\) contains \(L\) pairwise disjoint connected vertex sets of size at least \(R(d)\), with no edge between different sets, then (5) holds. Here connectedness means that each set induces a connected subgraph. Signs outside the union may again be fixed arbitrarily.

In each induced subgraph, a vertex with at least \(r\) neighbors yields a clique or a star of order \(d\) by Ramsey's theorem on the neighbors. If all degrees are smaller, a ball of radius \(d-2\) has at most \(\sum_{i=0}^{d-2}r^i\) vertices. A shortest path from its center to a vertex at distance \(d-1\) is an induced path of order \(d\). Apply the pattern lemma to the selected vertices, averaging over all unused signs if necessary.

## Packing the short chords

Write \(R=R(d)\) and take
\[
                 \delta_d=\frac{1}{4(1+rR)}.
\]
Form \(H\) by deleting all edges of \(G\) joining two long chords. A short vertex has degree at most \(M\), since each neighbor has a visit strictly inside the shorter interval. For a long vertex, each short neighbor has a short interval containing one of the two long visits. The clockwise end of that interval is among the next \(M\) visits after the contained long visit. Those ends are distinct, proving \(\Delta(H)\le 2M\).

Consider two kinds of sets of order \(d\) eligible for the pattern lemma.

1. All vertices are short and induce a path, a star or a clique, marked as in the lemma.
2. The mark is long and the other \(d-1\) vertices are short neighbors of the mark inducing a clique or an independent set.

Choose a maximal family of such sets with distance at least two between different sets in \(H\). They are disjoint, and the only possible edges of \(G\) between them join two long marks. They therefore satisfy the pattern lemma. Write \(L\) for the number selected.

We count short vertices using the connected components of the subgraph induced by the short vertices. In a component of size at least \(R\), each vertex \(v\) lies within distance \(d\) in \(H\) of an eligible set. Indeed, if there is a short vertex in that component at distance \(d-1\) from \(v\) within the component, use a shortest path starting at \(v\). Otherwise the component is a ball of radius at most \(d-2\) about \(v\). By its size some vertex has at least \(r\) neighbors there, so the same Ramsey argument gives a set of the first kind.

In a smaller component adjacent to a long vertex with at least \(r\) short neighbors, every vertex is within \(R\) steps of a set of the second kind. Use that long vertex as the mark. Smaller components adjacent to long vertices but only to ones with fewer than \(r\) short neighbors contain at most \(Rr\) times the number of long vertices in total. Each such component uses at least one incidence with a long vertex. Finally, a smaller component with no long neighbor is itself a connected component of \(G\).

Together, the long vertices and the smaller components charged to long vertices of low short degree account for at most \((1+rR)\delta_dn=n/4\) vertices. If at least \(n/4\) vertices lie in smaller components with no long neighbor, there are at least \(n/(4R)\) such components. The component lemma with \(a=R\) gives an exponentially small bound.

Otherwise at least \(n/2\) vertices lie within distance \(R+d\) of eligible sets. By maximality each eligible set meets a selected one or has an edge to it in \(H\). Every eligible set has diameter at most \(d-1\) in \(H\). Hence the \(dL\) selected vertices have balls of radius \(R+2d\) in \(H\) covering at least \(n/2\) vertices. In particular
\[
                 L\ge \frac{n}{2d\sum_{i=0}^{R+2d}(2M)^i}.
\]
Now (5) gives (1) and its stated variants. The dependence on \(M\) entered only in this last packing bound.
