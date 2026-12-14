# 8457: Handle difference in numpy angle/arctan2 in plotting

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#8457](https://github.com/sympy/sympy/issues/8457) |
| **State** | open |
| **Labels** | `plotting` |
| **Opened** | 2014-11-15 |
| **Updated** | 2014-11-15 |

## Body

See http://stackoverflow.com/a/26867218/161801. 

``` py
import sympy as sp
c = sp.cos(x)
sp.plot(sp.atan2(sp.im(c),sp.re(c)))
sp.plot(sp.arg(c))
```

gives different plots, because they compile down to numpy's `angle` and `arctan2`, which have different definitions from SymPy. I'm not entirely clear what the source of the problem is, but we should aim for plotting to give the same numeric values that SymPy itself uses.

