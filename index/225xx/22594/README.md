# 22594: Gaussian quadrature rule for arbitrary weight function and interval 

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22594](https://github.com/sympy/sympy/issues/22594) |
| **State** | open |
| **Labels** | `calculus` |
| **Opened** | 2021-12-03 |
| **Updated** | 2024-10-14 |

## Body

Currently we have Gaussian quadrature rules for several weights:

https://github.com/sympy/sympy/blob/52f606a503cea5e9588de14150ccb9f7f9ed4752/sympy/integrals/quadrature.py

But sometimes one needs to accurately integrate a function with a different weight. Here is one such example:

https://fortran-lang.discourse.group/t/accurate-computation-of-exp-x-2-erfc-x/2360

And so we should have a module where you can specify the symbolic weight function and it calculates the Gaussian points and weights accurately to double precision.

Here is one way how to do it:

https://www.sciencedirect.com/science/article/abs/pii/S0010465505000676
