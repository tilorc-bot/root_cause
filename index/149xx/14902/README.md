# 14902: Members not showing in Piecewise Sphinx docs

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14902](https://github.com/sympy/sympy/issues/14902) |
| **State** | open |
| **Labels** | `Documentation` |
| **Opened** | 2018-07-12 |
| **Updated** | 2018-07-14 |

## Body

[The Sympy docs for elementary functions](http://docs.sympy.org/latest/modules/functions/elementary.html) include this example:

```
from sympy import Piecewise, log, ITE, piecewise_fold
from sympy.abc import x, y
f = x**2
g = log(x)
p = Piecewise((0, x < -1), (f, x <= 1), (g, True))
p.subs(x,1)
```

Subs enables further evaluation if you know exactly what value x will take, but what if you only know that `x < -1`? Can I ask Sympy "what is p assuming that `x < -1`" and get the specific result back from Sympy?
