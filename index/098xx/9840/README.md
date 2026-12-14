# 9840: Hessian of a Matrix function (MatrixSymbol object has no attribute _diff_wrt)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#9840](https://github.com/sympy/sympy/issues/9840) |
| **State** | open |
| **Labels** | `Could Close`, `matrices.expressions` |
| **Opened** | 2015-08-19 |
| **Updated** | 2019-03-21 |

## Body

This input: 

```
H = MatrixSymbol('H', 3,3)
X = MatrixSymbol('x', 3, 1)
C = MatrixSymbol('c', 3, 1)
f = (1/2)*X.T*H*X + C.T*X
```

Gives

```
>>> hessian(f, [X])
Traceback (most recent call last):
  File "<string>", line 1, in <module>
  File "/base/data/home/apps/s~sympy-live-hrd/45.380685391411058699/sympy/sympy/matrices/dense.py", line 1453, in hessian
    if not getattr(f, 'diff'):
AttributeError: 'MatAdd' object has no attribute 'diff'

```

Bypassing this by simply finding the 1st derivative and combining the terms into a single matrix like

```
>>> Matrix((1/2)*X.T*H*X + C.T*X).diff(X)
Traceback (most recent call last):
  File "<string>", line 1, in <module>
  File "/base/data/home/apps/s~sympy-live-hrd/45.380685391411058699/sympy/sympy/matrices/matrices.py", line 3157, in diff
    lambda i, j: self[i, j].diff(*args))
  File "/base/data/home/apps/s~sympy-live-hrd/45.380685391411058699/sympy/sympy/matrices/dense.py", line 587, in _new
    rows, cols, flat_list = cls._handle_creation_inputs(*args, **kwargs)
  File "/base/data/home/apps/s~sympy-live-hrd/45.380685391411058699/sympy/sympy/matrices/matrices.py", line 155, in _handle_creation_inputs
    for j in range(cols)])
  File "/base/data/home/apps/s~sympy-live-hrd/45.380685391411058699/sympy/sympy/matrices/matrices.py", line 3157, in <lambda>
    lambda i, j: self[i, j].diff(*args))
  File "/base/data/home/apps/s~sympy-live-hrd/45.380685391411058699/sympy/sympy/core/expr.py", line 2775, in diff
    return Derivative(self, *new_symbols, **assumptions)
  File "/base/data/home/apps/s~sympy-live-hrd/45.380685391411058699/sympy/sympy/core/function.py", line 1005, in __new__
    if v._diff_wrt:
AttributeError: 'MatrixSymbol' object has no attribute '_diff_wrt'


```

The hessian should collapse to something like `H+1/2*H.T`. How to get this functionality?

