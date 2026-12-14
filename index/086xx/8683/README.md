# 8683: wrong pretty print

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#8683](https://github.com/sympy/sympy/issues/8683) |
| **State** | open |
| **Labels** | `Bug`, `printing` |
| **Opened** | 2014-12-23 |
| **Updated** | 2026-11-12 |

## Body

In master:
Different result for pretty print on two python scripts

``` python
from sympy import *
x = Symbol('x', real=True)
solve1 = sympify('((Abs(2*x+3)))+((Abs(7-3*x)))', evaluate=False, locals={'x': x})
import sympy
x = sympy.Symbol('x')
with sympy.evaluate(False):
    expr = (sympy.Abs(x-1)-sympy.Abs(2*x+1) - 3).subs({sympy.Abs(x-1): -x+1, sympy.Abs(2*x + 1): - 2*x - 1})
    print expr
    print sympy.pretty(expr, use_unicode=False)
Result:
-(-2*x - 1) - x + 1 - 3
--2*x - 1 + -x + 1 - 3
```

But

``` python
import sympy
x = sympy.Symbol('x')
with sympy.evaluate(False):
    expr = (sympy.Abs(x-1)-sympy.Abs(2*x+1) - 3).subs({sympy.Abs(x-1): -x+1, sympy.Abs(2*x + 1): - 2*x - 1})
    print expr
    print sympy.pretty(expr, use_unicode=False)
Result:
-(-2*x - 1) - x + 1 - 3
-(-2*x - 1) + -x + 1 - 3
```

