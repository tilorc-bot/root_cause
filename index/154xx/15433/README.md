# 15433: NonElementaryIntegral compares unequal to Integral

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#15433](https://github.com/sympy/sympy/issues/15433) |
| **State** | open |
| **Labels** | `integrals` |
| **Opened** | 2018-10-27 |
| **Updated** | 2021-04-13 |

## Body

While working on `dsolve` I found a confusing situation arising from the fact that `NonElementaryIntegral` compares unequal to `ElementaryIntegral` even if they are the same integral:
```julia
In [2]: from sympy.integrals.risch import NonElementaryIntegral

In [3]: from sympy.integrals.integrals import Integral

In [4]: NonElementaryIntegral(x, x) == Integral(x, x)
Out[4]: False

In [5]: e1 = NonElementaryIntegral(x, x)

In [6]: e2 = Integral(x, x)

In [8]: e1
Out[8]: 
⌠     
⎮ x dx
⌡     

In [9]: e2
Out[9]: 
⌠     
⎮ x dx
⌡     

In [10]: e1 == e2 # <--------- ?
Out[10]: False

In [11]: repr(e1) == repr(e2)
Out[11]: True

In [12]: e1.args == e2.args
Out[12]: True
```
