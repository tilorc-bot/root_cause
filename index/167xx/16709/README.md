# 16709: Differentiation of product of non-commutative function and symbol does not preserve order

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16709](https://github.com/sympy/sympy/issues/16709) |
| **State** | open |
| **Labels** | `NonCommutative`, `calculus` |
| **Opened** | 2019-04-22 |
| **Updated** | 2019-04-22 |

## Body

```import sympy as sy

t = sy.Symbol('t')
A = sy.Symbol('A', commutative = False)
B = sy.Function('B', commutative = False)(t)

print(sy.diff(A*B))
```

This prints ```Derivative(B(t), t)*A``` which is incorrect order.

I have sympy version 1.3.
