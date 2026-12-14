# 18413: exception while simplifying product over matrices

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#18413](https://github.com/sympy/sympy/issues/18413) |
| **State** | open |
| **Labels** | `concrete`, `matrices` |
| **Opened** | 2020-01-20 |
| **Updated** | 2020-01-21 |

## Body

```
a, b = symbols("a b")
k = Symbol("k", integer=True)
n = Symbol("n", integer=True)
expr = Product(Matrix([[a, b], [b, a]]), (k, 1, n))
```
Now `expr.simplify()` results in the exception `TypeError: cannot add <class 'sympy.matrices.immutable.ImmutableDenseMatrix'> and <class 'int'>`.
