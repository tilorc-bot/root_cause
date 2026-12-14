# 14577: Alternative definition of binomial coefficients for negative arguments and associated documentation

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14577](https://github.com/sympy/sympy/issues/14577) |
| **State** | open |
| **Labels** | `Needs Decision`, `functions` |
| **Opened** | 2018-03-29 |
| **Updated** | 2022-10-23 |

## Body

According to this paper (https://arxiv.org/pdf/1105.3689.pdf), if we define binomial coefficients `binomial(n,k)` in terms of gamma functions, then it follows formula (2.1) of the paper for negative integer n and integer k, that for example gives binomial(-1,-1) as 1 in contradiction with SymPy that gives 0. This is the definition taken by the Wolfram Language (http://mathworld.wolfram.com/BinomialCoefficient.html). Should we follow this definition, since we are defining binomial with gamma functions?

SymPy currently defines for the sake of convenience for negative integer 'k' that this function will return zero no matter what valued is the other argument. Why? Is SymPy following the definition of (https://www.johndcook.com/blog/computing_binomial_coefficients/) ? Can this be more precisely defined as the definition in http://functions.wolfram.com/GammaBetaErf/Binomial/02/ ?
