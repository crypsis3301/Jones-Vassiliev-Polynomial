# Arithmetic and complexity of the Jones polynomial

The first paper determines what finite Jones data allow for the homology of a double branched cover and constructs knots whose entire polynomial reduces to one modulo a prescribed integer. The second studies the cost of computing derivatives at two points where the value itself is easy to compute.

| Manuscript | Main statements | Files | Original checks |
| --- | --- | --- | --- |
| Two applications of the Jones–Vassiliev expansion to branched covers and modular knot polynomials | Theorems 2.1, 4.1 and 5.1 | [PDF](JVP_applications.pdf) · [TeX](JVP_applications.tex) | [Braid and coefficient checks](../../01-applications/JVP_check.py) |
| Jones derivatives at minus one and at a cube root of unity, with applications to Kirby Problem 1.90 | Theorems 1.1 and 1.2 | [PDF](JVP_Kirby_190.pdf) · [TeX](JVP_Kirby_190.tex) | [Tensor, Pfaffian and graph checks](../../04-kirby-1-90/JVP_Kirby_check.py) |

## A sharp homology criterion

Fix a knot $K$ and $n\ge2$. Consider all knots $K'$ agreeing with $K$ on rational finite-type invariants through order $n$. Theorem 2.1 of *Two applications* says that a finite abelian group $G$ occurs as the first integral homology of the double cover branched over such a $K'$ exactly when

$$
|G|\equiv \pm\det K\pmod{2^{n+2}}.
$$

The criterion stays the same if only the first $n$ Jones–Vassiliev coefficients are fixed. The construction also allows any prescribed nonsingular symmetric linking pairing on $G$. Theorem 4.1 classifies the attainable finite lists of Jones coefficients and specifies which paired groups can occur with each list.

For the unknot at order three, the group of order 17 passes the proposed congruence modulo 16 in [Stoimenow, Question 5.4](https://arxiv.org/abs/math/9909050) but fails the required congruence modulo 32. Order 33 is attainable. [Nikkuni](https://arxiv.org/abs/1602.02584) proved related divisibility results. The converse here realizes the full group and its pairing.

## Jones polynomials modulo an integer

[Pagel, Problem 2 and §5](https://doi.org/10.5802/crmath.106) singled out modulus six. Theorem 5.1 constructs knots presented as four-braid closures for every $m>1$ whose prime factors belong to $\{2,3,5\}$. Their Jones polynomials satisfy

$$
V_K(t)\ne 1,\qquad V_K(t)\equiv 1\pmod m
$$

coefficient by coefficient. One may prescribe the first nonzero order of $V_K-1$ at $t=1$ to be any $q\ge7$, or any $q\ge3$ if $5\nmid m$. The knots also agree with the unknot on rational finite-type invariants through order $q-1$. The general modulus question remains open.

## Derivatives and Kirby Problem 1.90

[Kirby's problem list, pp. 68–70](https://aimath.org/~farmer/tmp/kirbyproblems.pdf) records questions of Przytycka and Przytycki about Taylor coefficients and derivatives. The two theorems address part (1) and the primitive cube roots in part (2). Let $N=1+c+\ell$ for a diagram with $c$ crossings and $\ell$ components. The derivative order $j$ is fixed.

| Point | Exact task | Result |
| --- | --- | --- |
| $-1$ | All Taylor coefficients through order $j\ge0$ for links | $O_j(N^3+N^j)$ field operations and polynomial bit time, including determinant zero |
| Either primitive cube root of unity | The derivative of order $j\ge1$ | $\#\mathrm P$-hard under polynomial-time Turing reductions, even for alternating knots |

The algorithm at $-1$ uses planar matchings and a Pfaffian calculation that handles singular matrices. At a primitive cube root, the reduction recovers planar two-terminal reliability. The distinction concerns exact derivatives at fixed order. Approximation and a classification at all roots are separate problems.

[All four collections](../README.md)
