# 17028: Matching does not work properly for MatrixExpr

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17028](https://github.com/sympy/sympy/issues/17028) |
| **State** | open |
| **Labels** | `Matching`, `NonCommutative` |
| **Opened** | 2019-06-14 |
| **Updated** | 2019-06-14 |

## Body

In a very simple example:
```python
a = Wild('a')
x = Symbol('x')
A = Symbol('A')
expr = A * x
print(expr.match(a * x))
```
gives `{a_: A}` but
```python
a = Wild('a')
x = MatrixSymbol('x', M, 1)
A = MatrixSymbol('A', N, M)
expr = A * x
print(expr.match(a * x))
```
gives `None`. Am I doing something wrong or is this a bug/not implemented?
