# 23395: Why is there excess "1" in term ?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23395](https://github.com/sympy/sympy/issues/23395) |
| **State** | open |
| **Labels** | `core.sympify`, `unevaluated` |
| **Opened** | 2022-04-19 |
| **Updated** | 2022-04-19 |

## Body

```
from sympy import I, Symbol, sympify
x = Symbol('x')
lcls = {'x': x, 'i': I}
solve1 = 'sin(x)**2+2*sin(x)-3'
sympify(solve1, locals=lcls, evaluate=False)
sin(x)**2 + 2*sin(x) - 1*3
import sympy
sympy.__version__
'1.10.1'
```

About **1*3**
