# 11332: Implement sum of squares polynomial algorithm

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11332](https://github.com/sympy/sympy/issues/11332) |
| **State** | open |
| **Labels** | `polys` |
| **Opened** | 2016-06-30 |
| **Updated** | 2023-12-08 |

## Body

See https://andrescaicedo.wordpress.com/2008/11/11/275-positive-polynomials/ for mathematical details, and http://www.mathcs.emory.edu/~vicki/pub/sos.pdf for the algorithm. Also https://en.wikipedia.org/wiki/Polynomial_SOS. The idea is an algorithm that can write any real polynomial (in any number of variables) as a sum of squares of polynomials, or prove that it can't be done. 

It would also be nice to do this for a sum of squares of rational functions, which is possible for any nonnegative polynomial, but I don't know the algorithm for that. See also https://en.wikipedia.org/wiki/Hilbert%27s_seventeenth_problem.

