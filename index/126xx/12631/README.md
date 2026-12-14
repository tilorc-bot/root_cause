# 12631: piecewise_fold does not handle bound variables

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#12631](https://github.com/sympy/sympy/issues/12631) |
| **State** | open |
| **Labels** | `functions` |
| **Opened** | 2017-05-11 |
| **Updated** | 2019-08-02 |

## Body

Sympy 1.0-2 from Manjaro repository.

```python
In [1]: import sympy as sp

In [2]: sp.init_session()
IPython console for SymPy 1.0 (Python 3.6.0-64-bit) (ground types: gmpy)

These commands were executed:
>>> from __future__ import division
>>> from sympy import *
>>> x, y, z, t = symbols('x y z t')
>>> k, m, n = symbols('k m n', integer=True)
>>> f, g, h = symbols('f g h', cls=Function)
>>> init_printing()

Documentation can be found at http://docs.sympy.org/1.0/

In [3]: k, i, n = sp.symbols('k, i, n', integer=True)

In [4]: p = sp.SeqFormula(sp.Piecewise((k, sp.Eq(i, 0)), (0, True)), (i, 0, 5))

In [5]: p
Out[5]: [k, 0, 0, 0, …]

In [6]: sp.piecewise_fold(p)
Out[6]: 
⎧[k, k, k, k, …]  for i = 0
⎨                          
⎩[0, 0, 0, 0, …]  otherwise
```

Needless to say, [5] and [6] should be identical.
