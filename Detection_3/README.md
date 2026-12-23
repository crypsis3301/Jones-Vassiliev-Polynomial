# Counting knots with Jones polynomial one

[Read the research draft](jones-unit-counts.pdf) · [Self-contained TeX](jones-unit-counts.tex)

The paper counts distinct unoriented knot types admitting **one diagram** with at most $N$ crossings and Seifert-algorithm genus at most $g$. It includes the unknot and distinguishes different mirrors. Write $B(N,g)$ for the number with ordinary Jones polynomial one.

For integers $g\ge2$ and $N\ge2^{15g}$ the draft proves

$$
B(N,g)\le 2^{(33/16)g^2+O(g\log(g+1))}N^{4g-4}.
$$

For the uniform distribution on these knot types the corresponding probability has power $-2g-1$ in $N$. For all $N\ge1,\ g\ge2$ the same absolute count estimate holds with $12$ in place of $33/16$. The paper builds on the [earlier count](../Detection_2/jones-three-skill.tex) at revision 809962f.

Section 2 classifies growth along every exhaustion with $g\to\infty$ and $N/g\to\infty$. If there are exactly $q$ oriented prime examples, with $0<q<\infty$, then $B\sim c g^q$. The leading coefficient is a convex volume adjusted for reversal. If there are infinitely many, $B$ grows faster than every fixed power of $g$. The case $q=0$ is precisely unknot detection. **The upper bounds do not decide which case occurs.**

Section 7 gives a lower bound conditional on a nontrivial knot having reduced zero-framed third color one. The paper establishes no implication from ordinary Jones unity to this hypothesis.

## Reproduction

Run the following in this directory with pdfLaTeX and Python 3.10 or later. The Python programs use only the standard library.

~~~sh
pdflatex -no-shell-escape -halt-on-error jones-unit-counts.tex
pdflatex -no-shell-escape -halt-on-error jones-unit-counts.tex
pdflatex -no-shell-escape -halt-on-error jones-unit-counts.tex
python3 -I -B check_circuits.py
python3 -I -B check_count_costs.py
~~~

[The circuit checks](check_circuits.py) enumerate selected finite models, including mixed circles and 342 interleavings of parallel bundles. [The cost checks](check_count_costs.py) test small binary quotients, 678,274 parameter tuples and exponent inequalities through genus 500. The arguments have undergone independent model review. Neither these checks nor that review constitute formal verification or external peer review.
