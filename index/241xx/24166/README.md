# 24166: SymPy does not seem to be able to set the print format of numbers in expression

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#24166](https://github.com/sympy/sympy/issues/24166) |
| **State** | open |
| **Labels** | `Documentation`, `printing` |
| **Opened** | 2022-10-24 |
| **Updated** | 2022-10-25 |

## Body

For example
```
>>> expr = sympy.sympify("0.00001 + x")
>>> print(expr)
x + 1.0e-5
```
SymPy  seems to automatically convert "0.00001" to "1.0e-5" for display.
