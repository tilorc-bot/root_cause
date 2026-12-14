# 22745: plot_implicit fails when complex arithmetic is involed

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22745](https://github.com/sympy/sympy/issues/22745) |
| **State** | open |
| **Labels** | `plotting` |
| **Opened** | 2021-12-23 |
| **Updated** | 2021-12-30 |

## Body

The following code fails with the exception: TypeError: unsupported operand type(s) for *: 'complex' and 'interval'

`from sympy import Eq, I, im, plot_implicit, re, symbols, zeta

x, y = symbols('x y')
eq = Eq(re(zeta(x + y * I)), 0)
plot_implicit(eq, (x, -1, 2), (y, -10, 10), adaptive=False)`
