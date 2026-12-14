# 12285: at least one of the definitions of cosine integral (Ci) is not recognised as cosine integral

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#12285](https://github.com/sympy/sympy/issues/12285) |
| **State** | open |
| **Labels** | `functions`, `integrals` |
| **Opened** | 2017-03-10 |
| **Updated** | 2019-03-12 |

## Body

```python
from sympy import cos, Integral, Symbol, oo
t = Symbol('t')
x = Symbol('x')
Integral(-cos(t)/t, (t, x, oo)).doit()
```
```
Out[1]: -Integral(cos(t)/t, (t, x, oo))
```
