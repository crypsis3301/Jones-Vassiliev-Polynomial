# Terminal knots beyond minimum diagrams

I used [the target](target.md) at revision 9886e08473f894aaa4a4941c458e15037a510631 plus Notes 08–11 and [the Note 12 draft](descent.tex), in particular the two diagram theorems, rational costs, and the Khovanov switch sequences. The original question asks whether every classical knot in the three-sphere with normalized ordinary Jones polynomial one is the unknot. The additional question is finiteness of prime nontrivial examples. Neither is settled here. The claims below are conditional on a nontrivial unit existing and concern a selected knot. I claim no strict global exclusion relative to C2 with the additional Note 05 tests.

## A prime unit with two crossings to spare

**Claim.** If a nontrivial unit exists, there is a nontrivial **prime** unit $K$ for which every negative crossing, in every diagram of any cost, with unknot nonoriented smoothing and linking-zero oriented smoothing has the following property. Switching it gives a prime nontrivial unit $J$ with
$$
                    c(J)\ge c(K)+3 .
$$
In particular no such crossing occurs in **any** diagram having at most $c(K)+2$ crossings. The prime selected here need not be of least crossing number.

First, every prime factor of a unit is a unit. Laurent polynomial units are signed monomials and the knot values and first derivatives at one fix their normalizations. There is therefore a prime nontrivial unit. Use reduced mod-two Khovanov cohomology and write $z_+(K)$ for the largest $(j-2i)/2$ with $i>0$ and nonzero $H^{i,j}$. Some prime unit has such a class, by the Euler identity, unknot detection by the reduced rank, and mirroring as in the draft. Minimize
$$
                         c(K)-3z_+(K)
$$
over prime nontrivial units with such a class. This is a nonempty set of nonnegative integers by the draft's diagonal bound.

At a crossing as in the claim, use the notation of the draft with $U$ the unknot, $L$ the link and $W$ the exterior writhe factor. The zero linking condition gives $\langle U\rangle=W$. Solving the negative crossing equation gives $\langle L\rangle=\delta W$, hence the positive crossing gives a unit. This calculation uses no crossing minimality. The exterior cover is a knot exterior in $S^3$ by the unknot filling. It cannot be a solid torus since the original nontrivial knot has determinant one. The determinant-zero slope of $L$ is the longitude, and the crossings give the two unit surgeries. By the uniqueness and surgery arguments in the draft's rational filling proof both crossings give nontrivial prime knots. In particular a composite knot could never supply the indicated local configuration. The prime requirement avoids a vacuous choice.

Persistence in positive homological degrees gives $z_+(J)\ge z_+(K)+1$. Minimality of the displayed integer gives the claim even when the crossing sits in a very expensive presentation. No second unit filling is an input.

A quantitative variant starts at a prime nontrivial unit of cost $C$ and switches whenever the same geometric conditions hold and the output costs at most the input cost plus two. After $d$ moves the cost is at most $C+2d$. The draft's path theorem implies
$$
                d\le C/3+(C+2d)/3-1,\qquad d\le 2C-3 .
$$
Thus a terminal prime can be chosen of cost at most $5C-6$. One may instead start at the absolute minimum $c_*$ without assuming primality, obtaining that cost bound for a terminal knot which might be composite if the walk never starts.

## A test on pairs of edges of every face

Take a minimum diagram of the prime in the claim. In any crossing-free disk containing two parallel arcs with coherent orientation, replace the arcs by the cup and cap. The exterior strings join diagonally since the original is a knot with coherent strands. Thus the new closure is a knot. Let $w_{12}$ be the signed sum of crossings between the exterior strings with their original orientations.

**It is impossible for the cup and cap to give the unknot and $w_{12}=-1$.** Insert a cancelling pair of crossings in the disk. At the negative crossing the nonoriented smoothing is the cup and cap closure up to a curl. The oriented smoothing leaves the positive crossing, so its linking number is $(w_{12}+1)/2=0$. The diagram has only two extra crossings. This proves the test, simultaneously for all eligible choices of arcs on a face.

In particular take the pair just above a crossing of sign $\epsilon$ in a coherent chart. The cap and cup give its nonoriented smoothing up to a curl. If the oriented smoothing of the old crossing has linking number $\ell$, then $w_{12}=2\ell+\epsilon$. Thus an unknot smoothing excludes **both** the case $\epsilon=-1,\ell=0$ and the case $\epsilon=+1,\ell=-1$. The second test uses the two extra crossings.

## A four-ended version

In any diagram of the selected prime, expose a rational disk of slope $\alpha$ with $n$ crossings outside. Suppose a Farey neighbor $\beta$ gives the unknot. The exterior cover has first homology $\mathbb Z$ as in the draft. Choose signs so the rational longitude $\lambda$ equals $\beta-\alpha$, possible since the two slopes have determinant-one fillings and their mutual distance is one. Use the collar chart taking the knot smoothing to $\beta$ and the oriented smoothing to $\lambda$. The old filling is a crossing. If its oriented sign in this chart is negative and the longitude closure has linking number zero, then
$$
             n+h(2\beta-\alpha)\ \ge\ c(K)+3 ,
$$
where $h$ is planar rational height. Indeed the opposite crossing is $\gamma=\beta+\lambda=2\beta-\alpha$. Its closure can be redrawn directly at cost $n+h(\gamma)$. The diagram exhibiting the switch itself need not be economical.

In a minimum diagram let $r=h(\alpha)$. If $h(\beta)\le r$, the displayed inequality is impossible. For $r>0$, the two neighbors of $\alpha$ of no greater cost are exactly its Farey parents. In the quadrant of $\alpha$ write $\alpha=v+w$ with $v$ the chosen parent. Up to sign $\gamma$ is $\alpha+2v$ or $\alpha-2v$. The first is two steps farther along the fan of $v$ and costs $r+2$ by successive insertion. The second is $w-v$. For $r=1$ this is the other diagonal. For $r>1$ the later of $v,w$ was the sum of the earlier one and another parent, so the difference costs less than $r$. For $r=0$ the two slopes are opposite axes and either choice costs two. The height check does not extend automatically to $h(\beta)=r+1$. For example $\alpha=(1,0)$ and $\beta=(1,1)$ allow $\alpha+2\beta=(3,2)$ of height three.

The test uses the unknot and the linking number as explicit geometric certificates. It covers a negative crossing in the re-marked chart even if the longitude is the *more* expensive child and there is only one cheaper unknot slope. It supplies no such certificate in general. In particular the multiplicity of potentially testable disks cannot replace existence of a successful one.

## Why a third extra crossing is different

The best remaining test I see for this argument is to exclude an infinite chain at the equality threshold. Suppose the conclusion with allowance three fails for every nontrivial prime unit. Starting at the minimizer, successive switches in diagrams of cost at most $c(K)+3$ then give
$$
       c(K_n)=c(K_0)+3n,\qquad z_+(K_n)=z_+(K_0)+n .
$$
Each term remains a minimizer. The switched diagram is always minimum for its output. Every minimum diagram of $K_n$ has $p=2n+O(1)$, $m=n+O(1)$ and $s_A=O(1)$ by $2z_+\le p-s_A+1\le\min(p,2m)$. Every reduced rank is at most $h_0+2n$ by the two exact sequences through the same link with rank-one unknot term. The homological degrees stay in the union of the initial degrees and $\{-1,0,1\}$. Eventually there is no negative quantum degree, since outside degree zero all surviving classes translate by two at each step and the only births have $j=2$. The Euler identity then gives the degree-zero assertion too.

These numerical restrictions admit an infinite *formal* example. In $(i,j)$ at index $n\ge0$ take one central class and the two pairs
$$
 ((1,2n+2),(2,2n+4)),\qquad ((2,2n+2),(3,2n+4)).
$$
There is Euler polynomial one and $z_+=n$. Both pairs have the shifts of length-one reduced Bar–Natan bars. For the intermediate link put the four noncentral classes one quantum degree higher than at index $n$, with two additional classes $(0,\pm1)$. In the negative sequence the connecting map from the shifted unknot kills the link class shifted to $(0,-2)$. In the positive sequence the link class shifted to $(0,2)$ maps onto the shifted unknot. All other connecting maps vanish. The two endpoints have exactly the stated groups at $n,n+1$. This can be implemented by direct sums of one-dimensional complexes and a single isomorphism in each extension. The numerical parameters $p=2n+4$, $m=n+4$, $s_A=1$, $s_B=1+(n\bmod2)$ respect the state and diagonal bounds. These checks do not realize the extensions by simultaneous saddle maps of a genuine diagram, or give a knot.

## Assessment

The diagram theorems make it unpromising to force a crossing by local equations on an arbitrary presentation, even with all the exterior data. Exact minimality now has a small but usable margin. I would first test the all-face criterion on minimum prime presentations and seek a proof involving minimality of the outside arcs. A second approach would exploit the simultaneous saddle maps or topology of the equality chain above. The bare state and rank inequalities survive the displayed formal example. [Note 11](../jones-moment-11/README.md) also gives actual nonunits with extensive simultaneous finite agreement and exponential rank. That result precludes deriving uniform sublinear log rank from just those finite tests. It does not give examples of the equality chain or of a terminal unit. The missing step toward detection is to force one prohibited configuration at the selected prime or independently exclude that prime. The new bounds do not establish such an implication.
