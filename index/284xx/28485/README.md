# 28485: integrate error for assuming negative=True

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#28485](https://github.com/sympy/sympy/issues/28485) |
| **State** | open |
| **Labels** | `integrals.definite`, `integrals.meijerg` |
| **Opened** | 2025-10-19 |
| **Updated** | 2025-11-06 |

## Body

import sympy as sp
x=sp.symbols('x')
a=sp.symbols('a',negative=True)
sp.integrate( sp.exp(a*(x**2+2*x)) ,(x, -sp.oo, sp.oo))

gives the error result  $$ \frac{i \sqrt{\pi} e^{- a} \operatorname{erfc}{\left(i \sqrt{a} \right)}}{\sqrt{a}} $$

a=sp.symbols('a',positive=True)
sp.integrate( sp.exp(-a*(x**2+2*x)) ,(x, -sp.oo, sp.oo))
gives the right result $$ \frac{\sqrt{\pi} e^{a}}{\sqrt{a}} $$
