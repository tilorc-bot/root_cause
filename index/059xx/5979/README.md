# 5979: segmentation fault after plotting

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#5979](https://github.com/sympy/sympy/issues/5979) |
| **State** | open |
| **Labels** | `Bug`, `imported`, `plotting` |
| **Opened** | 2011-11-29 |
| **Updated** | 2015-04-17 |

## Body

```
I use "IPython console for SymPy 0.7.1 (Python 2.7.2-32-bit)", and when I try to close the window of some plot, I found a segmentation fault.
Here is what I typed:

IPython console for SymPy 0.7.1 (Python 2.7.2-32-bit) (ground types: python)

These commands were executed:
>>> from __future__ import division
>>> from sympy import *
>>> x, y, z, t = symbols('x y z t')
>>> k, m, n = symbols('k m n', integer=True)
>>> f, g, h = symbols('f g h', cls=Function)

Documentation can be found at http://www.sympy.org In [1]: Plot(sin(x))
Out[1]: [0]: sin(x), 'mode=cartesian'

In [2]: Erreur de segmentation

The windows opened correctly, and I could see the graph.
```

Original issue for #5979: http://code.google.com/p/sympy/issues/detail?id=2880
Original author: https://code.google.com/u/103557502496508617861/

