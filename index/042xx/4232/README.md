# 4232: integrate(exp(x)*cos(a+b*x)*sin(c+d*x), x) fails

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#4232](https://github.com/sympy/sympy/issues/4232) |
| **State** | open |
| **Labels** | `Bug`, `imported`, `integrals` |
| **Opened** | 2008-10-03 |
| **Updated** | 2019-04-25 |

## Body

bc.. from sympy import *
var('x a b c d')
integrate(exp(x)_cos(a+b_x)_sin(c+d_x), x)

Raises "IndexError: list index out of range" in poly_lcm.

p. Original issue for "#4232":https://github.com/sympy/sympy/issues/4232: "http://code.google.com/p/sympy/issues/detail?id=1133":http://code.google.com/p/sympy/issues/detail?id=1133

p. Original author: "https://code.google.com/u/111502149103757882156/":https://code.google.com/u/111502149103757882156/

p. Original owner: "https://code.google.com/u/asmeurer@gmail.com/":https://code.google.com/u/asmeurer@gmail.com/

