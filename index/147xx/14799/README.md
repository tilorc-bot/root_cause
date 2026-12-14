# 14799: Faster and more accurate solve_poly_system

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14799](https://github.com/sympy/sympy/issues/14799) |
| **State** | open |
| **Labels** | `polys`, `solvers`, `solvers.solve` |
| **Opened** | 2018-06-16 |
| **Updated** | 2018-06-16 |

## Body

So I was reading the source code of the solve_poly_system function. This is a function that finds the
solutions of a system of multivariate polynomial equations. As far as I understand it, the solutions are found by elimination of the variables, i.e. first, we compute the groebner basis with respect to the lexicographic ordering of the monomials and subsequently, backsubstitution is used to collect the solutions.
This method has at least two issues, however. First of all, groebner bases with respect to the lexicographic ordering are often very large and expensive to compute. Second issue is the backsubstitution. On each level of the backsubsitution, an univariate polynomial has to be solved and these solutions are then substituted into the levels above. Most of the time, univarariate polynomials can only be solved numerically, so we always have just an approximate solution. So on each level of the substitution, we accumulate an error and this error grows in each step of backsubstitution. After several steps, this error can be significant.
The first issue can be solved with easy modification. We can compute the groebner basis w.r.t. to the grevlex ordering, which often requires far less computation and then we can use the FGLM algorithm to convert it to groebner basis w.r.t. the lexicographic ordering.
There is however a better method, which solves both problems of the backsubstitution method simultaneously. The problem of finding a solution to a system of polynomial equations can be reduced to finding eigenvectors of a suitable matrix. This reduction still requires computation of a groebner basis, however, we can use whichever ordering of monomials we like. When we find the eigenvectors of this matrix, we obtain all coordinates of the solutions at once. No error is accumulated. This method is described e.g. in "Cox, David A., John Little, and Donal O'shea. Using algebraic geometry.
So I suggest that either the solve_poly_system is rewritten to use the eigenvalue method, or we allow the user to choose the strategy. If you guys think this is a good idea, I would love to implement it. Thank you!
