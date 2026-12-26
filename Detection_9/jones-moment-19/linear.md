# Linear crossing cost for a growing period

Use the two-slot proof of final Section 19 in markers19.tex. This strengthens and supersedes the cubic choice in moving.md. Write $D$ for an even common period as in Section 9. Put $p=8D,\ q=4D+1$. They are coprime. Starting from $(-1/p)+(1/q)$ apply $U_j$ (turn then append j) for $j=8D+4,-D,-4$ in that order. In $(a,b)$ coordinates the initial homological kernel $(p-q,pq)$ becomes
$$
(-4,4D-1),\quad(1,-4),\quad(0,1).
$$
At old tests the starting row reduces to $e+[1]$ up to curls and the successive reduced corrections are $U_4,U_0,U_{-4}$, so the slopes are $\infty,4,-1/4,0$. As before, use either zero or $D$ half twists at one horizontal cap to avoid the old fiber slope. The total added crossing count is bounded by $C=22D+9$.

Now take a finite field of odd characteristic containing $y$ with $y^2-y+2=0$ and $y^{4D}=-1$. To prove existence, take $a,\bar a$ the complex roots of the quadratic. The integer
$$
 \mathrm{Res}(X^2-X+2,X^{4D}+1)=2^{4D}+1+a^{4D}+\bar a^{4D}
$$
is at least $(2^{2D}-1)^2>2$. It is $2\bmod4$, since the power sums start at $2,1$ and satisfy $r_n=r_{n-1}-2r_{n-2}$, hence $r_{4D}=1\bmod4$. Any odd prime divisor supplies a common root over a finite extension. Use $t=-y$. Then $y\ne0,1$, $y^p=1$ and $y^{-q}=-y^{-1}=y+y^{-1}-1$. Consequently $d^2=2-y-y^{-1}\ne0$ and $d^2-1=-y^{-q}\ne0$. The two terms therefore annihilate one another as in Section 10 and work for the recognition argument. This gives the full injection and all bounds with an unspecified fresh finite field evaluation.

For the moving folds in moving.md, replace $C_r\ll r^3$ by $C_r=88r+9$ with $D=4r$. Replace the condition on $h$ by $h(N)^{2+\delta}=o(\log\log G(N))$. For $G(N)=N^\alpha$ it suffices that $h(N)^2=o(\log\log N)$. The same weighted telescoping proof uses $r^{-2-\delta}$, and the same union bound in the power case uses $\sum_{r\le R} C_r=O(R^2)$.
