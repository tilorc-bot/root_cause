# 26041: factor()/factor_nc() don't properly respect non-commutative symbols

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#26041](https://github.com/sympy/sympy/issues/26041) |
| **State** | open |
| **Labels** | `NonCommutative` |
| **Opened** | 2024-01-04 |
| **Updated** | 2024-01-19 |

## Body

```
>>> from sympy import *
>>> x, y = symbols('x y', commutative=False)
>>> x.is_commutative
False
>>> y.is_commutative
False
>>> factor(x**2 + 2*x*y + y**2)
(x + y)**2
>>> factor_nc(x**2 + 2*x*y + y**2)
(x + y)**2
```

To make the bug explicit, since `x` and `y` are non-commutative, `(x+y)**2` expands to `x**2 + x*y + y*x + y**2` which is *not* equal to the original `x**2 + 2*x*y + y**2`.

The bug occurs both on the main branch of this repo and also in the sympy-1.12 package.

`factor` is calling `factor_nc` under the hood, of course, so no surprise that they return the same result. I'm having some trouble reasoning about the `factor_nc` function - the whole masking aspect seems strange and means that it breaks for e.g. symbolic matrices (https://github.com/sympy/sympy/issues/24980). Since it also isn't even handling basic non-commutative factoring correctly either, maybe the approach to factoring expressions with non-commutative symbols should be rethought.

One idea that seems appealing to me is that if an expression has non-commutative symbols, then for the purpose of factoring, the non-commutative symbols should be treated as indeterminates and any commutative symbols should be treated as symbolic coefficients. (i.e. if x is non-commutative and a and b are commutative, then `a**2*x**2 + b**2*x**2` is a monomial of degree two and coefficient `a**2+b**2`)

This arxiv paper (https://arxiv.org/abs/1002.3180) has an (exponential-time) algorithm to produce the set of factorizations of a polynomial with non-commutative indeterminates. It was brought up as potentially interesting in a sympy discussion 12 years ago: https://github.com/sympy/sympy/pull/422

I also found this paper (https://arxiv.org/pdf/1907.04328.pdf) with a promising title, but it is abstruse enough that I'm not even sure whether it's relevant.


