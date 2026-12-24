# A central Jones coefficient of one with unbounded hidden rank

At the source revision dcdfcce1 the target is detection of the unknot by the ordinary normalized Jones polynomial. This calculation answers the narrower question at the end of [the gap construction](strategy.md). It uses that note's braid calculation, reduced Künneth and mirror duality. There are still nonzero coefficients outside the window.

**Claim.** For every integer $k\ge1$ there is a classical knot with reduced Euler polynomial $F$ and total reduced mod-two Khovanov rank $H_J$ in quantum degree $J$ such that
$$
 F\equiv1\pmod{q^{48k}-1},\qquad [q^J]F=\mathbf1_{J=0}\quad (|J|<48k-12),
$$
$$
 H_J\ge64k^5+\mathbf1_{J=0}\quad (J\text{ even},\ |J|\le k).
$$
The full polynomial has 66 terms and coefficient norm $\sum_J|[q^J]F|=377$, independently of $k$.

## Six factors

Write $D_m=T(3,m)$ for positive $m$, and $D_{-m}$ for its reverse mirror. Put $L=24k$. Form the connected sum of the $D_m$ with parameters
$$
 3L+1,\quad 3L-1,\quad -(2L+1),\quad -(2L-1),\quad -(L+1),\quad -(L-1).
$$
Every parameter is prime to three. With $t=q^2$ and $A=t+t^{-1}$, the normalized factor from (1) of [the gap construction](strategy.md) is
$$
 At^m-t^{2m}=-t^{2m}(1-At^{-m}).
$$
At $t^L=1$ the parameter reduces to $\pm1$, and each factor reduces to one. The six signed parameters sum to zero, so the prefactors multiply to one.

Treat $z=t^L$ temporarily as independent. For a pair $cL\pm1$ the remaining factors give
$$
 (1-At^{-1}z^{-c})(1-Atz^{-c})=P(z^{-c}),\qquad
 P(w)=1-A^2 w+A^2w^2 .
$$
Thus $F=P(z^{-3})P(z^2)P(z)$. The solutions of $-3i+2j+h=0$ for $i,j,h\in\{0,1,2\}$ are precisely $(0,0,0),(1,1,1),(2,2,2)$. Hence the constant coefficient in $z$ is exactly $1-A^6+A^6=1$. Every other power of $z$ carries $t$-degrees between $-6$ and $6$ before substitution. Substitution therefore leaves the stated central interval unchanged and separates all powers of $z$. The $z^{-6}$ coefficient is $A^2$, so this polynomial differs from one.

For a direct count, in the order $s=-6,\ldots,6$, the numbers of nonzero coefficients and the coefficient norms of the Laurent polynomials $[z^s]F$ in $t$ are
$$
\begin{array}{c|rrrrrrrrrrrrr}
s&-6&-5&-4&-3&-2&-1&0&1&2&3&4&5&6\\ \hline
\#&3&5&0&7&7&7&1&7&7&7&5&5&5\\
\|\cdot\|_1&4&16&0&60&32&64&1&44&64&48&12&16&16
\end{array}
$$
These follow by adding $(-1)^{i+j+h} A^{2d}$ for each triple with $-3i+2j+h=s$, where $d$ counts its nonzero entries, and expanding by the binomial theorem.

## Five free indices

Use raw rows $x_1,x_2,y_1,y_2,y_3,y_4$ of the six positive braids in the displayed order of absolute parameters, before mirroring the last four. The normalization shifts cancel. The final quantum degree is $x_1+x_2-\sum_i y_i$. Recall the two consequences of the braid calculation for each $a\ge1$. Row $6a+2$ has dimension at least two whenever $m\ge3a+2$, and some $r_a\in\{-2,0\}$ gives dimension at least two at $6a+r_a$ whenever $m\ge3a+1$. Choose $r_a$ once for each $a$.

Fix even $J$ with $|J|\le k$. Choose independently integers
$$
 6k\le u<7k,\qquad 2k\le v_i<3k\ (i=2,3,4),\qquad 7k\le a<8k .
$$
Set $x_2=6u+2$ and $y_i=6v_i+2$ for $i=2,3,4$. All four rows are available since $3u+2\le21k-1$ and $3v_i+2\le9k-1$. It remains to achieve
$$
 x_1-y_1=D,\qquad D=J-6(u-v_2-v_3-v_4)+4.
$$
Take $r=2$ if $6\mid D$ and $r=r_a$ otherwise. Use the first applicable line
$$
\begin{array}{c|c|c}
 \text{condition}&a'&(x_1,y_1)\\ \hline
 D\equiv r-2\pmod6 & a+(r-2-D)/6 &(6a+r,6a'+2)\\
 D\equiv 2-r\pmod6 & a+(D-2+r)/6 &(6a'+2,6a+r).
\end{array}
$$
The two residues cover all required cases because $D$ is even and, for $r\in\{-2,0\}$, the residues are two and four in some order. We have $|D|\le19k+4$, hence $|a'-a|\le(19k+8)/6<5k$. Both $a,a'$ lie between $2k$ and $13k$, so the rows are available even on the shorter of the two remaining braids, of length parameter $48k+1$.

The ordered row tuple recovers $u,v_2,v_3,v_4$ and therefore $D$. For $6\mid D$ the first line recovers $a$ from $x_1$. Otherwise the unique member of $(x_1,y_1)$ incongruent to two modulo six is $6a+r_a$, which determines $a$ as well. Consequently the $k^5$ tuples yield distinct direct summands under reduced Künneth, each of dimension at least $2^6$. Finally the rank at zero is odd by its Euler coefficient, giving the additional one.

Thus even the entire Jones window of an unknot and agreement on any fixed finite list of roots of unity (by taking $k$ divisible enough) allow unbounded central rank. The global detection question still requires controlling the terms outside the window.
