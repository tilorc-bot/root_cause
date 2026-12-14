# 14559: cse does unnecessary replacements of Matrix symbols

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14559](https://github.com/sympy/sympy/issues/14559) |
| **State** | open |
| **Labels** | `simplify` |
| **Opened** | 2018-03-26 |
| **Updated** | 2019-02-26 |

## Body

```python
>>> from sympy import *
>>> from sympy.simplify import cse
>>> A = MatrixSymbol('A',2,2)
>>> B = MatrixSymbol('B',2,1)
>>> replacements, new = cse(Matrix(A*B))
>>> replacements
[(x0, A), (x1, B), (x2, x1[0, 0]), (x3, x1[1, 0])]
>>> new
[Matrix([
[x2*x0[0, 0] + x3*x0[0, 1]],
[x2*x0[1, 0] + x3*x0[1, 1]]])]
```
(x0, A), (x1, B) isn't wrong I guess but doesn't seem necessary?
I would expect:

```python
>>> replacements
[(x0, B[0, 0]), (x1, B[1, 0])]
>>> new
[Matrix([
[x0*A[0, 0] + x1*A[0, 1]],
[x0*A[1, 0] + x1*A[1, 1]]])]
```

Maybe related to #11991
