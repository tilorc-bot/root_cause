# 18431: Add class Map for array and Matrix(Symbol)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#18431](https://github.com/sympy/sympy/issues/18431) |
| **State** | open |
| **Labels** | `matrices`, `tensor` |
| **Opened** | 2020-01-22 |
| **Updated** | 2020-03-09 |

## Body

I don't know if sympy support SIMD feature for Sympy collections operation.

The collection here include Array, Matrix, Matrix Symbol.

for example like this:
```python3
>>> M=Matrix([1,2,3])
>>> Map(M, Lambda(x, sin(x)))
⎡sin(1)⎤
⎢      ⎥
⎢sin(2)⎥
⎢      ⎥
⎣sin(3)⎦
```

If it is MatrixSymbol, it would become like that:

```python3
>>> M=MatrixSymbol('M')
>>> Map(M,Lambda(y,cos(y)))
Map(M, y ↦ cos(y))
```

