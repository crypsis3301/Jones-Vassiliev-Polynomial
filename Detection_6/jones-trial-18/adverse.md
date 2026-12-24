# Unbounded ranks on a single nonunit Jones fiber with trivial Alexander polynomial

The target at [ab17fb76](https://github.com/crypsis3301/Jones-Vassiliev-Polynomial/tree/ab17fb76) is finiteness of nontrivial classical prime knots with normalized Jones polynomial **one**. The following obstruction concerns other fibers. I used [Trial 17's rank theorem](../jones-trial-17/explore.md) and [finite tests](../jones-trial-17/finite-tests-review.md). The construction below is a candidate proof with a reproducible small calculation.

**Claim.** Given an integer $E>0$, there is a single Laurent polynomial $P\ne1$ and infinitely many distinct prime ribbon knots of bridge number at most five with
```math
 V=P,\qquad \Delta=1.
```
In every cyclic branched degree at least two their groups have only trivial maps to every finite group of exponent dividing $E$, and also to every finite group whose nonabelian composition factors have exponent dividing $E$. We can impose $P(\zeta)=1$ for any prescribed finite set of roots of unity. In particular $P(-1)=1$ and $P''(1)=0$. Yet their triple covers have infinitely many profinite types, hence unbounded stripped multiplicative rank over varying targets by Trial 17. Each individual target has bounded counts by the five-bridge presentation and the wreath product formula there. The choice of $P$ can depend on the tests.

A separate immediate example with hyperbolicity follows from [Kanenobu](https://cir.nii.ac.jp/crid/1363670318945221632) and [Lobb, Theorems 1.1–1.2](https://arxiv.org/pdf/1105.3985). The even family $K(2n,-2n)$ shares the polynomial of $4_1\#4_1$ and the indicated homologies. It has determinant 25. The construction below gives determinant one and imposes the additional tests. I have not established hyperbolicity for it.

## The plat

Read braid words top to bottom. Use $[x,y]=xyx^{-1}y^{-1}$. In the six-strand pure braid group put
```math
 R_m=[[[\sigma_1^2,\sigma_2^{2m}],\sigma_4\sigma_3^2\sigma_4^{-1}],\sigma_5^2].
```
Cable the strands in widths $(2,1,1,1,1,2)$ without twisting and add a straight strand at either side to obtain a ten-strand braid $C_m$. Use the word
```math
 \sigma_2^{2n}\sigma_8^{-2n} C_m \sigma_1\sigma_3^{-1}\sigma_7\sigma_9^{-1}.
```
Pair adjacent endpoints at the top starting with $(1,2)$, and at the bottom starting with $(2,3)$ and ending with the outer $(10,1)$. This gives a knot by tracing the permutation. The odd strands start downwards, even strands upwards. Writhe is zero since the commutators are of pure braids, the opposite twists cancel and the last four crossings cancel in pairs.

The doubled strands are two bands. Cutting either band across its two sides and capping on either side gives the two-component unlink, for arbitrary independent full twists in both bands. Here are details for recognizing this move. Pull the hairpins back along the band from the cut to both ends, removing any twists as curls. This deletes the corresponding core strand in $R_m$. Forgetting strand 1 or 6 kills the nested commutator. The remaining diagram has straight middle braid. In the left block of four strands the outside two cross **over** the inside two in the final shuffle, then are joined by the bottom cap $(2,3)$. This overpassing arc can be moved above the twist to join the tops of the two inside strands, making the twists removable curls. The right block is identical. In a cut block the same move gives an isolated trivial circle and the lower cap. Without either cut the straight middle diagram is an unknot. These moves work also for a cut made when there are no twists.

Consequently each knot is a fusion of the two-component unlink by one band. The Jones skein relation for one extra antiparallel full twist gives $V_{\rm new}-1=t^{\pm2}(V_{\rm old}-1)$, since switching one crossing cancels the pair and smoothing cuts the band, with a curl on the unlink. The signs agree for like twists in both sites. Thus $V=P_m$ is independent of $n$. The Conway relation gives the same independence for $\Delta$ because the smoothing has zero Conway polynomial.

## Exact Alexander check

Take $n=0$. With alternating directions as above give the five top pairs colors $a,b,c,d,e$ over $\mathbb Z[t^{\pm1}]$. At a braid letter of sign $s$ let $u,v$ be the over and under colors, and let $\epsilon$ equal $1$ for a downward overstrand and $-1$ otherwise. Replace $v$ by $u+t^{s\epsilon}(v-u)$ then exchange positions including directions. This is Wirtinger linearization up to inverting $t$. The four bottom differences at positions $(2,3),(4,5),(6,7),(8,9)$ are
```math
 a-b,\quad b-c+m(t-1)^4(e-d),\quad
 c-d+mt^{-3}(t-1)^4(b-a),\quad d-e .
```
For reproducibility, the short calculation uses the word recipe below and this loop, with top colors repeated twice each.

    for i in word:
        j = abs(i)-1
        x,y = (j,j+1) if i>0 else (j+1,j)
        z = direction[x] * (1 if i>0 else -1)
        color[y] = color[x]+t**z*(color[y]-color[x])
        for v in (color,direction):
            v[x],v[y] = v[y],v[x]

I checked the differences for $m=0,\ldots,9$ by exact Laurent addition and exponent shifts. This suffices since the two opposite strands in each $\sigma_2^{2m}$ occurrence in $R_m$ have full twist matrix $I+N$ with $N^2=0$ by the same rule. There are eight occurrences counting inverses, so degree at most eight in $m$. The first and last differences clear the extra terms in the others. After setting one top color to zero this gives a unit minor, proving $\Delta=1$.

## Distinctness and nontriviality

Write $B_j(m,n)$ for the bracket of the blackboard $j$-parallel with each circle worth $\delta=-A^2-A^{-2}$, including the first circle. Both $B_1,B_2$ are invariants here since writhe is zero. At $A=2$ modulo $1000003$ the unlink of one component gives $B_1=749998$. The computed rows $(B_1,B_2)$ are

| $m$ | $n$ | $B_1$ | $B_2$ |
|---|---|---|---|
| 1 | 0 | 89757 | 188836 |
| 1 | 1 | 89757 | 892733 |

Here is complete Python to reproduce the table. A state is the pairing above the next crossing. The two smoothings leave it unchanged or pair the two positions and their former partners.

    p,A = 1000003,2
    B = pow(A,-1,p)
    D = -(A*A+B*B)%p
    def inv(w):
        return [-a for a in reversed(w)]
    def comm(u,v):
        return u+v+inv(u)+inv(v)
    def cab(w,s):
        s=s[:]
        out=[]
        for i in w:
            k=abs(i)-1
            h=sum(s[:k])
            a,b=s[k:k+2]
            for j in range(b):
                for l in range(a,0,-1):
                    out.append((1 if i>0 else -1)*(h+j+l))
            s[k:k+2]=[b,a]
        return out
    def plat(m,n):
        r=comm(comm(comm([1,1],[2,2]*m),[4,3,3,-4]),[5,5])
        c=[i+1 if i>0 else i-1 for i in cab(r,[2,1,1,1,1,2])]
        return [2,2]*n+[-8,-8]*n+c+[1,-3,7,-9]
    def pairing(caps,d):
        t=[0]*(10*d)
        for i,j in caps:
            for a in range(d):
                u,v=(i-1)*d+a,j*d-1-a
                t[u],t[v]=v,u
        return tuple(t)
    def bracket(w,d):
        v={pairing([(1,2),(3,4),(5,6),(7,8),(9,10)],d):1}
        for i in cab(w,[d]*10):
            a,b=(A,B) if i>0 else (B,A)
            x,y=abs(i)-1,abs(i)
            u={}
            for t,c in v.items():
                l,r=t[x],t[y]
                if l==y:
                    u[t]=(u.get(t,0)+c*(a+b*D))%p
                else:
                    u[t]=(u.get(t,0)+a*c)%p
                    s=list(t)
                    s[x],s[y],s[l],s[r]=y,x,r,l
                    s=tuple(s)
                    u[s]=(u.get(s,0)+b*c)%p
            v=u
        h=pairing([(1,10),(2,3),(4,5),(6,7),(8,9)],d)
        ans=0
        for t,c in v.items():
            S=set(range(10*d))
            while S:
                c=c*D%p
                j=min(S)
                while j in S:
                    S.remove(j)
                    S.remove(t[j])
                    j=h[t[j]]
            ans=(ans+c)%p
        return ans
    for n in range(2):
        print([bracket(plat(1,n),j) for j in (1,2)])

For the passage to infinity use $A=1+h$. A braid generator acts at $h=0$ as $1+e_i$, whose square is one. Thus the pairing representation at zero factors through the symmetric group and every pure braid acts as identity. The parallel of a pure braid is pure. For every fixed Taylor order the entries of the powers of such a matrix are polynomials in the exponent, by the binomial theorem. This works for inverse powers too. Hence each Taylor coefficient of either bracket is a polynomial in $m,n$. The table proves that both
```math
 B_1(m,0)-\delta,\qquad B_2(m,1)-B_2(m,0)
```
have a coefficient nonzero at $m=1$. Exclude the finitely many integral roots of these two nonzero coefficient polynomials. For every remaining positive $m$, $P_m\ne1$ and a coefficient of $B_2(m,n)$ is nonconstant in $n$. This yields infinitely many distinct knots even with $m$ fixed, indeed at least linearly many in the crossing budget. A nonconstant polynomial takes any one value only boundedly often and the word length is $O_m(1+n)$.

All are prime by [Bleiler and Eudave-Muñoz, Theorem 1.3](https://doi.org/10.1090/S0002-9947-1990-0968881-9). A composite knot sliced by one band has a nontrivial two-bridge summand. Its determinant is greater than one, impossible by multiplicativity.

## Imposing the tests

Take such an $m$ divisible by $E$ and all specified root orders. At $t=A^{-4}\ne-1$ the two-strand bracket eigenvalues for a full twist are $A^2,A^{-6}$ with the two smoothing projectors defined since $\delta\ne0$. Their $m$th powers agree at the prescribed roots. The central leaf $\sigma_2^{2m}$ in $R_m$ acts on two single strands, hence by a scalar. The nested commutator disappears, leaving the unknot. At $-1$ use $\Delta=1$.

For the group tests use any branched degree $r\ge2$. As in Trial 17 induce a homomorphism of the cover group into $G$ to a knot representation in $G^r\rtimes C_r$ with prescribed meridian the pure shift. Label the ten transverse punctures by consistently downward meridians, so projections onto $C_r$ alternate in sign. The Artin action of a full twist on two labels is simultaneous conjugation by their product or its inverse, as follows by squaring $(a,b)\mapsto(aba^{-1},a)$. In the central leaf the two strands are positions 4 and 5, with opposite projections since each whole pure block restores the permutation. Their product belongs to $G^r$. If the exponent of $G$ divides $E$, this leaf to power $m$ acts trivially on every such tuple. The nested commutator acts trivially as well. The top and bottom constraints therefore give exactly the colorings of the straight-middle unknot, with unique propagation through the braid. Every label there is a shift power, which also holds at every intermediate crossing of the original braid. The cover map is trivial. Since $\Delta=1$, all cyclic branched covers have perfect fundamental group. Descending a composition series now gives the stated extension as in Trial 17.

The proof excludes a bound valid on every Jones fiber even with these simultaneous tests. It supplies no example on the fiber $P=1$ and no bound there. The original finiteness problem remains open.
