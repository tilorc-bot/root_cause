# 11476: Rewriting expressions to minimize loss of signifance

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11476](https://github.com/sympy/sympy/issues/11476) |
| **State** | open |
| **Labels** | `Enhancement`, `codegen`, `core.evalf` |
| **Opened** | 2016-08-05 |
| **Updated** | 2016-08-08 |

## Body

For code generation, it would be nice to have a function that generically rewrites expressions to minimise the loss of significance (floating point precision loss). See https://en.wikipedia.org/wiki/Loss_of_significance.

For example, the quadratic equation, usually represented as `(-b +/- sqrt(b**2 - 4*a*c))/(2*a)` loses precision when `c` is small. It can be rewritten as `x1 = (-b - sign(b)*sqrt(b**2 - 4*a*c))/(2*a)`, `x2 = c/(a*x1) = 2*c/(-b - sign(b)*sqrt(b**2 - 4*a*c))` (assuming the discriminant is positive and b != 0).

Someone at SciPy (I forget who) mentioned that they saw a paper that discussed a generic algorithm to do this. If anyone knows what that paper might be, or has any suggestions on how to do this generically, please let me know here. 

I think a related algorithm would be to replace a numerically unstable expression with a numerically stable approximation, which is accurate to floating point precision (say, a rational approximation). 

