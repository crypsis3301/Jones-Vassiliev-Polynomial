# Independent check of pairing.tex §§21–22

I reviewed the local draft against geometric.md, Proposition 2, and
the sibling Detection_5/jones-widths.tex §§1, 10, 13 at the baseline
specified in target.md (1cef0bf). Both additions check out. I use
the ranks of the braid pieces from §§19–20 and the Floer input of the
cited §13. This check concerns what follows from those inputs.

## The remaining differential

Use the four-point disk gluing with the marked point at the cut and
all-zero open complexes modulo \(u\). For equal matchings the unmarked
boundary circle supplies the upper and lower layers. Unequal matchings
give the middle layer. Evaluation at zero and insertion of \(X\) give
the two adjacent maps, as in geometric.md. Write \(d_i=\partial_i\).
Over \(\mathbb F_2\), the components of \(d^2=0\) give
\[
d_0d_1=d_1d_0,\qquad d_1^2=d_0d_2+d_2d_0 .
\]
For \(x\) representing a class in \(\ker S_M\), a middle lift
\(d_0y=d_1x\) exists by definition. Then \(d(x+y)=d_2x+d_1y\)
is a bottom cycle. Changing the lift adds an element of
\(\operatorname{im} S_W\) in bottom homology. Changing \(x\) by
\(d_0z\) and \(y\) by \(d_1z\) adds the boundary \(d_0d_2z\).
This proves the displayed formula for \(T\) on the stated quotient.
The filtration has no further possible differential, so the rank
loss is exactly \(2\operatorname{rank}T\).

For \(3\mid n,\ n\ge3\), write \(u_0,v,w= f_{2n-1},f_{2n},f_{2n+1}\),
respectively. Then \(m=\dim M=v(u_0+w)=f_{4n}\) by doubling, and
\(\dim W=u_0^2+vw\). The first local homologies of §20 are supported
on the same matching. The two-way complex therefore has homology only
in \(M\), of dimension \(r=(v-u_0)(w-v)=f_{2n-2}f_{2n-1}\).
Unfolding to three layers adds \(m\) dimensions and preserves the sum
of the two arrow ranks. Thus \(\dim E=m+r\), with zero middle group.
The closed unknot has rank one, so \(\operatorname{rank}T=(m+r-1)/2\).
Its kernel and cokernel have total dimension one, proving maximality.
Numerically \((m,r,\operatorname{rank}T)\) is \((144,15,79)\) for
\(n=3\) and \((46368,4895,25631)\) for \(n=6\).

## The rank-17 extension

The added block has polynomial \((1+x)(1+x^3y^2)(1+xy)\).
Each \(c\)-arrow is a contractible transfer pair with jump \((3,2)\).
For the proposed initial block, \(d=j-i=-b\) and \(j\bmod2=a+c\bmod2\).
At each fixed \(b\) the rows are \(-2,-1,1,2\). Increasing \(a\)
pairs consecutive rows within each of the two intervals. Increasing
\(c\) sends \(-2\) to \(1\) and \(-1\) to \(2\), both with coefficient
\(W\) and jump \((3,3)\). There is one arrow in each parity direction
at each level per copy. Two copies plus the origin therefore reproduce
the cited §13 transfer and its distinguished generator. Adding any
\(p\ge0\) contractible blocks preserves the transfer up to homotopy
and gives \(h=17+8p\).

All Bar–Natan bars have length one. Toggling \(b\) pairs starts at
fixed \(j\) and distance one. This cancels their signed contributions
at cutoff zero, and only the origin remains for every larger cutoff.
In any positive tensor power toggle \(b\) on the first nonfree factor
in §2's indexing, leaving every other letter fixed. This is a fixed-point
free pairing with the same distance. These conclusions concern formal
Khovanov data. The uniform sublinear estimate for actual Jones units
remains open. The stated conditional detection argument is valid by
rank multiplicativity, subadditivity of crossing number, distinctness
of powers by genus, and reduced Khovanov unknot detection.
