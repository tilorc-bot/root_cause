# 25052: Negative result when integrating a non-negative function

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25052](https://github.com/sympy/sympy/issues/25052) |
| **State** | open |
| **Labels** | `functions.elementary.piecewise`, `integrals`, `integrals.meijerg` |
| **Opened** | 2023-04-14 |
| **Updated** | 2026-09-05 |

## Body

Minimum working example: 

```
import sympy as sp
x = sp.symbols('x')
integral = sp.integrate(sp.Abs(sp.cos(x)) , (x,-sp.pi/2, 0))
print(integral)
```
prints -1 on sympy version 1.11.1.

Correct result is 1
https://www.wolframalpha.com/input?i=Integrate%5BAbs%5BCos%5Bx%5D%5D+%2C+%7Bx%2C-pi%2F2%2C+0%7D%5D


