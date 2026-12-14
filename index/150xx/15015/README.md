# 15015: Numerically solving system of PDAEs using polynomial power series

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#15015](https://github.com/sympy/sympy/issues/15015) |
| **State** | open |
| **Labels** | `series`, `solvers.dsolve` |
| **Opened** | 2018-08-02 |
| **Updated** | 2019-02-01 |

## Body

I requested this feature firstly [here in the Mailing list](https://groups.google.com/forum/#!topic/sympy/X3h38SqQBCo) and [this Reddit post](https://www.reddit.com/r/Python/comments/92cehq/using_sympy_for_solving_pdaes_as_taylor_series/), and then followed by [this post on cs.stackexchange](https://cs.stackexchange.com/questions/95886/algorithm-for-using-power-series-to-numerically-solve-a-partial-differential-equ), which was kindly responded by @asmeurer.

Basically I'm looking for a method similar to Mathematica's `AsymptoticDSolveValue` which takes an ODE and initial conditions, plus a positive integer `d`, and returns a power series (i.e. polynomial  of the degree `d`) as approximation of the solution (more info [here](http://blog.wolfram.com/2018/07/19/getting-to-the-point-asymptotic-expansions-in-the-wolfram-language/)). I think it is feasible to implement a function to solve system of partial differential equations. A function:

    AsymptoticPdeSolve(eqns,fs,vars,D)

Where `eqns` is the set of symbolic partial differential and algebraic expressions plus boundary conditions, `fs` are the set of functions we want to solve, `vars` are the variables and `D` is the dimension of our multivariate polynomials.

**P.S.**

1. Maple's `dsolve` also has a series option.
