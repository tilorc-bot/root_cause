# 21466: Regression for `match` for differential binomial expression

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21466](https://github.com/sympy/sympy/issues/21466) |
| **State** | open |
| **Labels** | `core` |
| **Opened** | 2021-05-14 |
| **Updated** | 2021-05-18 |

## Body

```
from sympy import *

a, b, k, m, n = symbols('a b k m n', cls=Wild)
x = Symbol('x')
pattern = x**n * (a + b * x**k)**m
expr = x**(S(1)/3)*(3 - x**2)**(S(1)/3)
expr.match(pattern)
```
It was `{k_: 2, b_: -1, a_: 3, m_: 1/3, n_: 1/3}` for sympy 1.6
but after sympy 1.7, it had changed to `{b_: 3, k_: 0, a_: -x**2, m_: 1/3, n_: 1/3}`
