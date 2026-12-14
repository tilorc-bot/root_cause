# 12558: manualintegrate of sec(4*x)**2 doesn't give tan(4*x)/4

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#12558](https://github.com/sympy/sympy/issues/12558) |
| **State** | open |
| **Labels** | `integrals.manualintegrate` |
| **Opened** | 2017-04-18 |
| **Updated** | 2019-04-04 |

## Body

On master (4138c0fbf459e69bdbebddca6cc39afdce0a74fa)

```
In [1]: from sympy import *

In [2]: init_session()
IPython console for SymPy 1.0.1.dev (Python 3.4.3-64-bit) (ground types: python)

These commands were executed:
>>> from __future__ import division
>>> from sympy import *
>>> x, y, z, t = symbols('x y z t')
>>> k, m, n = symbols('k m n', integer=True)
>>> f, g, h = symbols('f g h', cls=Function)
>>> init_printing()

Documentation can be found at http://docs.sympy.org/dev


In [3]: manualintegrate.manualintegrate(sec(4*x)**2, x)
Out[3]:
⌠
⎮    2
⎮ sec (4⋅x) dx
⌡
```

This should be `tan(4*x)/4`
