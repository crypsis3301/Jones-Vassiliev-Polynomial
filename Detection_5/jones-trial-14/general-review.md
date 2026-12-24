# Independent review of the arbitrary-width argument

I checked [general.md](general.md) and [general_check.py](general_check.py) against the question at [dcdfcce1](https://github.com/crypsis3301/Jones-Vassiliev-Polynomial/tree/dcdfcce1e3889396c889ecd871b7abbe9cff4740). Must every classical knot in $S^3$ with normalized $V_K=1$ be the unknot? Equations (1)–(7) and the longer-bar bound hold under the stated inputs. The argument supplies necessary conditions. It leaves the all-knots question open.

## Inputs and comparison

The [local Floer source](../../Detection_1/JVP_rank_nine.tex) and the [fixed-revision source](https://github.com/crypsis3301/Jones-Vassiliev-Polynomial/blob/dcdfcce1e3889396c889ecd871b7abbe9cff4740/Detection_1/JVP_rank_nine.tex) both have Git blob `078fa579926796c96298f5bdccd28eab4aed9abd`. I used its two-variable conventions, the $S^3$ specialization and the Alexander inputs, independently of the small-rank argument. See also [Hom, §3.1](https://arxiv.org/pdf/2108.10400#page=9) for the free bigraded model and hat quotient. In the convention $(M,M-2a)$ a term from $i$ to $j$ has
$$
 2u=M_j-M_i+1,\qquad 2v=(M_j-2a_j)-(M_i-2a_i)+1 .
$$
The $(1,1)$ specialization has homology of dimension one also directly by localizing the ordinary $(U,1)$ model of $S^3$ and then setting $U=1$. Its homology is free there, so no extra torsion class appears. Symmetry makes $\Delta(-1)-\Delta(1)$ a multiple of four. The determinant condition thus selects $+1$. The signed second moment is $\Delta''(1)+\Delta'(1)=0$.

I retain the hypotheses of [Trial 13, §§8–9](../jones-rows.tex) for the marked comparison. [Nahm, Lemma 11.21 and the following paragraph](https://arxiv.org/pdf/2505.01914#page=54) give the relevant relative grading information. I did not independently prove the entire marked reduction. The connecting map after removing constant pairs identifies the single-level linear ranks. Recovering all intervals by the proposed route uses the stronger graded equivalence. For a finite homogeneous map between minimal models invertible modulo $W$, order levels increasingly after aligning shifts. The diagonal blocks are constant and invertible, with all other entries strictly triangular. Thus its inverse is polynomial and the map at $W=1$ preserves the filtration in both directions. The two alternating totals fix the parities of the shifts because constant cancellation removes opposite signs in both totals.

## Independent rank and moment check

For any fixed minor, the displayed degree equations fix the two exponent sums independently of the determinant permutation. A minor surviving at $(0,1)$ therefore survives at $(1,1)$, including after restricting to rows and columns in an interval and columns of one sign. On the full complex of dimension $N$ the ranks for both signs sum to $(N-1)/2$. Hence both individual full ranks agree between specializations.

For a pivot $x\to y$ of smallest level increase, all terms of $\partial x$ are at least as high as $y$, and any other column hitting $y$ is at most as high as $x$. Replacing $y$ and clearing its row thus gives a filtered basis. In that basis $\partial^2=0$ forbids any incoming term to $x$. The pair splits and the argument iterates. The vertical pivot preserves the assigned $M$ on each basis replacement. Passing to each interval keeps exactly internal pairs, so one splitting suffices simultaneously. The weighted lift respects parity because equal Maslov signs imply that the difference of Alexander parities equals the difference of levels modulo two. Summing ranks over translates of an interval of $k-1$ levels counts a pair $(k-v)_+$ times. Subtracting from $k$ times the common count proves the truncated length inequality.

Write $h=a+C_P-H$ at a source. Its target has value $h+b_{PQ}$. The signed differences of first and second powers are $-\epsilon_P b_{PQ}$ and $-\epsilon_P b_{PQ}(2h+b_{PQ})$. The survivor contributes $B-H$ and $(B-H)^2$. Conjugation kills linear terms separately in each sector and $v-g\le a\le g$ gives $|2a-v|\le 2g-v$. This proves (2)–(3). In (4) the survivor contributes $-d_*$ to its own first moment and $+d_*^2$ to the signed square, confirming both signs. On vertical pairs the signed sum of $M$ is the sum of source signs. It equals the signed sum of $d$, whose equal-variable expansion is $d_E+\sum_E\epsilon_P(1-v)$. Full rank equality gives (5). The vertical first Alexander moment likewise gives $d_*=\sum_F\epsilon_P v$. The two sign-specific differences of total lengths are nonnegative and their difference is $d_*-d_E$, giving the asserted absolute-value bound.

## Two levels

Two occupied levels must have opposite parity by the determinant sum. Using the signs in order $(e,0),(e,1),(o,0),(o,1)$ gives $+,-,-,+$. The first offset moment is $-Du$ and its raw signed square is $2D\sigma m-D^2u$. Subtracting $D^2u^2$ gives the claimed centered result. The exceptional within-level source satisfies $2p=1+\sigma$ and has defect $-2$. Thus choosing $\sigma=-\operatorname{sgn}D$ selects $p=0$ for increasing $e\to o$ and $p=1$ for increasing $o\to e$. Each exception costs at most $4(g+L\max(|u|,|u+1|))$. The left side stays positive at $m=0$ by occupancy. This verifies (6).

With the opposite choice of $\sigma$ and zero rank in that direction, the survivor offset is either $-e$ or $2\operatorname{sgn}D-e$. Equating it to $-Du$ and setting the centered square to zero gives (7). Since $u(u+1)$ is even, $m$ is divisible by $L$. The cases $u=0,-1$ violate occupancy or nonnegativity. At $o$ the longer bars give a signed sum equal to $u$ if the survivor is elsewhere and $u+1$ otherwise. In either case its absolute value is at least $(\sqrt{1+8m/L}-1)/2$. This also verifies the length-one exclusion with the single-direction assumption.

## Counterexample search and scope

The supplied command `python3 -IB jones-trial-14/general_check.py` returned 409,088 profiles and 86 passing both scalar equalities. Its loops test offset arithmetic only. Separately I enumerated all five-element subsets of $(d,a)\in\{0,1,2\}\times\{-2,-1,0,1,2\}$. For each subset I independently included or omitted every entry with nonnegative integral $u,v$ satisfying the two degree equations above and $u+v>0$. Of 263,709 matrices, 81,988 squared to zero and 6,793 of these had both ranks two. Checking the square at $(1,1)$ suffices by homogeneity of every two-step product for fixed endpoints. Binary column elimination on the six intervals and two signs gave 81,516 comparisons, including 1,030 strict inequalities and no failures. This test uses formal matrices without the knot constraints.

There is a direct obstruction to inferring triviality from these tests alone. Place an isolated generator at $(d,a)=(0,0)$ and for each $d=0,1$ take generators $x,y,z_+,z_-$ on that level with $a=0,0,1,-1$, respectively. Set
$$
 \partial x=U z_+ + V z_-,\qquad
 \partial z_+=V y,\qquad \partial z_-=U y,\qquad \partial y=0 .
$$
Over $\mathbb F_2$ the square vanishes. The two blocks cancel in the Alexander Euler characteristic. Each contributes one linear pair of each source parity to both specializations, with no longer bars. Conjugation exchanges $z_+,z_-$ and $U,V$. Taking $g=1$ gives $m=2,u=0$ and all the interval and moment constraints, with mixed directions. This is only a formal complex. Neither its realization with Jones polynomial one nor any counterexample knot follows. Additional restrictions on the actual knot or comparison data remain essential.
