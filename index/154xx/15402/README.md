# 15402: Wrong results. (Integral, Trigonometric function(sin, cos), Absolute value)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#15402](https://github.com/sympy/sympy/issues/15402) |
| **State** | open |
| **Labels** | `Wrong Result`, `functions.elementary.piecewise`, `integrals`, `integrals.definite`, `solvers`, `solvers.solve`, `solvers.solveset` |
| **Opened** | 2018-10-17 |
| **Updated** | 2020-03-08 |

## Body

```python
from sympy import pprint, symbols, Integral, sin, pi

x = symbols('x')
Integral(abs(sin(x)), (x, 0, 7 * pi)).doit()
```
Result is 2, but correct result is 14.

[My Step-by-Step Solution](https://www.mkamimura.com/2018/10/python-javascript_17.html)

[\integral^7*pi_0\abs(sin(x)) - Wolfram|Alpha](https://www.wolframalpha.com/input/?i=Integral%5E7*pi_0+%7Csin(x)%7C+dx)
