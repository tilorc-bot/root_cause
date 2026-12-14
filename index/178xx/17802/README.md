# 17802: trigsimp does not simplify test case

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17802](https://github.com/sympy/sympy/issues/17802) |
| **State** | open |
| **Labels** | `simplify` |
| **Opened** | 2019-10-25 |
| **Updated** | 2019-10-28 |

## Body

(Edited to actually demonstrate the issue)

I am running SymPy 1.4 in Python 2.7. I have confirmed that this issue is also present in SymPy Live Shell.

I have a simple trigonometric expression that I am trying to simplify:

```
from sympy import sin, cos, symbols, trigsimp
x_0, y_0, theta_0 = symbols("x_0 y_0 theta_0")
trigsimp((x_0*cos(2*theta_0) + x_0 + y_0*sin(2*theta_0))/(2*cos(theta_0)))
```
Expected simplification:
`x_0 * cos(theta_0) + y_0 * sin(theta_0)`

Actual simplification (no change):
`(x_0 * cos(2 * theta_0) + x_0 + y_0 * sin(2 * theta_0)) / (2 * cos(theta_0)) `
