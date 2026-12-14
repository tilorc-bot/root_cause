# 17879: ap monitor tutorial sp.print

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17879](https://github.com/sympy/sympy/issues/17879) |
| **State** | open |
| **Labels** | `Could Close` |
| **Opened** | 2019-11-11 |
| **Updated** | 2019-11-13 |

## Body

import sympy as sp
sp.init_printing()
---------------------------------------------------------------------------
NameError                                 Traceback (most recent call last)
<ipython-input-1-36653ed3b040> in <module>
----> 1 x = sp.Symbol('x')
      2 y,z = sp.symbols('y,z')
      3 
      4 f= sp.Function('f')
      5 g = x**2 + y++2 + z**2

NameError: name 'sp' is not defined
