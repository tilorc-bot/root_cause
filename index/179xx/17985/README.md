# 17985: Symbolic differentiation freezes computer and causes kernel to crash

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17985](https://github.com/sympy/sympy/issues/17985) |
| **State** | open |
| **Labels** | `Performance`, `simplify` |
| **Opened** | 2019-12-01 |
| **Updated** | 2019-12-05 |

## Body

Python version: 3.6.8
Sympy version: 1.4

The following program causes my entire computer to freeze for several minutes and ends with the python kernel being killed. It runs fine when 80000 is replaced by a smaller number.

This is as minimal as I can get it as testing the program is obviously somewhat painful.

```
import sympy as sym
x=sym.symbols('x',positive=True)
F=lambda x: sym.sqrt(x)*sym.sin(80000*x)
f=lambda x: sym.diff(F(x),x).simplify()
f(x)
```
