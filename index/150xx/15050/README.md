# 15050: AttributeError when run solve on MatrixSymbol

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#15050](https://github.com/sympy/sympy/issues/15050) |
| **State** | open |
| **Labels** | `matrices.expressions`, `solvers.solve` |
| **Opened** | 2018-08-07 |
| **Updated** | 2019-02-01 |

## Body

```python
import sympy
sympy.__version__
```
> '1.2'

When I run
```python
from sympy import *
m1 = MatrixSymbol('m_1', 2, 2)
m2 = MatrixSymbol('m_2', 2, 2)

solve(m1 - 2 * m2, m1)
```

Get 
```
AttributeError                            Traceback (most recent call last)
<ipython-input-60-b0f831235047> in <module>()
      2 m2 = MatrixSymbol('m_2', 2, 2)
      3 
----> 4 solve(m1 - 2 * m2, m1)

~/local/anaconda3/lib/python3.6/site-packages/sympy/solvers/solvers.py in solve(f, *symbols, **flags)
   1150         return any([_has_piecewise(a) for a in e.args])
   1151     for i, fi in enumerate(f):
-> 1152         if _has_piecewise(fi):
   1153             f[i] = piecewise_fold(fi)
   1154 

~/local/anaconda3/lib/python3.6/site-packages/sympy/solvers/solvers.py in _has_piecewise(e)
   1148         if e.is_Piecewise:
   1149             return e.has(*symbols)
-> 1150         return any([_has_piecewise(a) for a in e.args])
   1151     for i, fi in enumerate(f):
   1152         if _has_piecewise(fi):

~/local/anaconda3/lib/python3.6/site-packages/sympy/solvers/solvers.py in <listcomp>(.0)
   1148         if e.is_Piecewise:
   1149             return e.has(*symbols)
-> 1150         return any([_has_piecewise(a) for a in e.args])
   1151     for i, fi in enumerate(f):
   1152         if _has_piecewise(fi):

~/local/anaconda3/lib/python3.6/site-packages/sympy/solvers/solvers.py in _has_piecewise(e)
   1148         if e.is_Piecewise:
   1149             return e.has(*symbols)
-> 1150         return any([_has_piecewise(a) for a in e.args])
   1151     for i, fi in enumerate(f):
   1152         if _has_piecewise(fi):

~/local/anaconda3/lib/python3.6/site-packages/sympy/solvers/solvers.py in <listcomp>(.0)
   1148         if e.is_Piecewise:
   1149             return e.has(*symbols)
-> 1150         return any([_has_piecewise(a) for a in e.args])
   1151     for i, fi in enumerate(f):
   1152         if _has_piecewise(fi):

~/local/anaconda3/lib/python3.6/site-packages/sympy/solvers/solvers.py in _has_piecewise(e)
   1148         if e.is_Piecewise:
   1149             return e.has(*symbols)
-> 1150         return any([_has_piecewise(a) for a in e.args])
   1151     for i, fi in enumerate(f):
   1152         if _has_piecewise(fi):

~/local/anaconda3/lib/python3.6/site-packages/sympy/solvers/solvers.py in <listcomp>(.0)
   1148         if e.is_Piecewise:
   1149             return e.has(*symbols)
-> 1150         return any([_has_piecewise(a) for a in e.args])
   1151     for i, fi in enumerate(f):
   1152         if _has_piecewise(fi):

~/local/anaconda3/lib/python3.6/site-packages/sympy/solvers/solvers.py in _has_piecewise(e)
   1148         if e.is_Piecewise:
   1149             return e.has(*symbols)
-> 1150         return any([_has_piecewise(a) for a in e.args])
   1151     for i, fi in enumerate(f):
   1152         if _has_piecewise(fi):

~/local/anaconda3/lib/python3.6/site-packages/sympy/solvers/solvers.py in <listcomp>(.0)
   1148         if e.is_Piecewise:
   1149             return e.has(*symbols)
-> 1150         return any([_has_piecewise(a) for a in e.args])
   1151     for i, fi in enumerate(f):
   1152         if _has_piecewise(fi):

~/local/anaconda3/lib/python3.6/site-packages/sympy/solvers/solvers.py in _has_piecewise(e)
   1146     # functions depends on one of the symbols we are solving for.
   1147     def _has_piecewise(e):
-> 1148         if e.is_Piecewise:
   1149             return e.has(*symbols)
   1150         return any([_has_piecewise(a) for a in e.args])

AttributeError: 'str' object has no attribute 'is_Piecewise'
```
