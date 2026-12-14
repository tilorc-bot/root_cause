# 27983: sympy.Eq cannot evaluate some expressions with sympy.oo

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#27983](https://github.com/sympy/sympy/issues/27983) |
| **State** | open |
| **Labels** | `assumptions`, `core.evalf`, `core.relational`, `functions` |
| **Opened** | 2025-04-23 |
| **Updated** | 2025-04-23 |

## Body

The example of what sympy.Eq cannot evaluate (it just runs without printing result):
```
import sympy as sp
sp.init_printing()
x = sp.symbols('x')

# Calculation (definite integral which equals to infinity)
e1 = sp.Integral(1/x, (x, 0, 1))
e2 = e1.doit()

# The following works fine (i.e. the simple calculation above is correct)
print(e1, e2)

# The following just runs, prints nothing and never stops (until keyboard interrupt)
sp.Eq(e1, e2)
```
Version of my software: Win11, Python 3.11.6, Sympy 1.12
Thanks in advance for any explanation.
