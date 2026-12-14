# 24821: Wrong answer when evaluating improper integral

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#24821](https://github.com/sympy/sympy/issues/24821) |
| **State** | open |
| **Labels** | `Performance`, `integrals.definite`, `integrals.meijerg` |
| **Opened** | 2023-02-28 |
| **Updated** | 2026-09-05 |

## Body

Using SymPy 1.11.1 follwing code will print inifinity (after a while)
```
import sympy
x = sympy.Symbol("x")
J = sympy.Integral(x**2 * (sympy.cos(x)/x**2 - sympy.sin(x)/x**3)**3, (x, 0, sympy.oo))
sympy.pretty_print(J.doit())
```
but [Wolframalpha](https://www.wolframalpha.com/input?i2d=true&i=Integral%5C%2840%29Power%5Bx%2C2%5D*Power%5B%5C%2840%29Divide%5Bcos%5C%2840%29x%5C%2841%29%2CPower%5Bx%2C2%5D%5D+-+Divide%5Bsin%5C%2840%29x%5C%2841%29%2CPower%5Bx%2C3%5D%5D%5C%2841%29%2C3%5D%5C%2841%29+from+0+to+infinity) manages to produce -5pi/192.


