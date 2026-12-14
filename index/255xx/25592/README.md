# 25592: factor_list sometimes generates PolificationFailed errors with algebraic extensions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25592](https://github.com/sympy/sympy/issues/25592) |
| **State** | open |
| **Labels** | `polys` |
| **Opened** | 2023-08-25 |
| **Updated** | 2024-01-20 |

## Body

When factoring certain polynomials with `factor_list` while using an algebraic extension, specifically those of the form `(_+_*extension)*polynomial`, sympy will raise a `PolificationFailed: can't construct a polynomial from _+_*extension` error. I think that the `factor_list` function is attempting to turn the constant factor into a polynomial.

Note that these polynomials are factored correctly within the `factor` function, so this is an error exclusive to `factor_list`.

**Examples**
```
from sympy import *
x = Symbol("x")
poly = x-x*sqrt(5)
print(factor_list(poly, extension = sqrt(5)))
```
gives `PolificationFailed: can't construct a polynomial from 1 - sqrt(5)`, when it should output `(1-sqrt(5), [(x,1)])` 

```
from sympy import *
x = Symbol("x")
poly = (36+2*sqrt(301))*(x**2 - 301)
print(factor(poly, extension = sqrt(301)))
```
gives `PolificationFailed: can't construct a polynomial from 36 + 7*sqrt(301)`, when it should output `(36+2*sqrt(301), [(x + sqrt(301),1), (x - sqrt(301),1)])`
