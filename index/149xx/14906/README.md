# 14906: Crash: (Piecewise / 2).simplify()

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14906](https://github.com/sympy/sympy/issues/14906) |
| **State** | open |
| **Labels** | `simplify` |
| **Opened** | 2018-07-13 |
| **Updated** | 2024-09-21 |

## Body

```
import sympy
n = sympy.symbols('n', integer=True)
(sympy.Piecewise((-2*sympy.I*sympy.I**n/(sympy.pi*n) + 2*sympy.I*sympy.I**(-n)/(sympy.pi*n), (n > -sympy.oo) & (n < sympy.oo) & sympy.Ne(n, 0)), (2, True)) / 2).simplify()
```
The error message ends:

```
c:\users\pafh2\appdata\local\programs\python\python36\lib\site-packages\sympy\simplify\powsimp.py in powsimp(expr, deep, combine, force, measure)
    361         check = len(c_powers)
    362         c_powers = dict(c_powers)
--> 363         assert len(c_powers) == check  # there should have been no duplicates
    364         # ==============================================================
    365 

AssertionError: 
```
