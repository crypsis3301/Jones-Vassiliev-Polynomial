# Independent review of the central interval

I accept the claim of [middle.md](middle.md) relative to the braid computation in [strategy.md](strategy.md), reduced Künneth over $\mathbb F_2$ and mirror duality. I received the six parameters, then the proposed index formulas, and checked the polynomial and bounds before reading the finished proof. The source revision is identified in the notes as `dcdfcce1`.

For $L=24k$, $k\ge1$, the six signed parameters are prime to three and sum to zero. Factoring $t^m$ from each normalized factor gives, with $A=t+t^{-1}$ and $z=t^L$,
$$
 F=\prod_{c\in\{3,-2,-1\}}(A^2-A^2 z^c+z^{2c}).
$$
Only the three diagonal triples solve $3i=2j+h$ in $\{0,1,2\}^3$. Hence $[z^0]F=A^6-A^6+1=1$. Each block has $t$-degrees in $[-6,6]$ before substitution. The blocks are disjoint and those at $z^{-1},z$ are $-A^6,A^6-A^4-A^2$ respectively. Both endpoints $\pm(48k-12)$ in $q$ are therefore attained. I also expanded all $3^6$ choices directly, summing the products of signs at each exponent pair from the three terms $t^{m-1},t^{m+1},-t^{2m}$. This reproduces every table entry, 66 terms and norm 377. Modulo $t^L-1$ each individual factor becomes $At^{\pm1}-t^{\pm2}=1$. Choosing $k$ divisible by all prescribed orders gives simultaneous agreement at the corresponding roots in either variable.

For the rank bound, the persistent rows in the braid calculation work uniformly because all later filtration pieces start above the selected raw degrees. Mirror duality negates the four normalized degrees and the total shift cancels. Fix even $|J|\le k$. The four indices $u,v_2,v_3,v_4$ leave $D=J-6(u-\sum v_i)+4$, with $-3k+3\le u-\sum v_i\le k-1$. Thus $|D|\le19k+4$. The two choices in the note solve $x_1-y_1=D$ with $|a'-a|\le(19k+8)/6<5k$. In particular $2k<a'<13k$, so $3a'+2\le39k-1<48k+1$. The four fixed rows recover their four indices. When $6\mid D$, $x_1$ recovers $a$. Otherwise the unique coordinate of residue different from two recovers $6a+r_a$ and hence $a$. I tested these inequalities and injectivity for every even $|D|\le19k+4$, both possible predecessor choices where applicable and $1\le k\le50$. The argument works for every $k$ and counts $k^5$ independent summands of dimension at least 64. At zero the Euler coefficient forces odd rank, giving the extra one.

This resolves the proposed local test. The outer terms prevent these knots from answering the global Jones detection question.
