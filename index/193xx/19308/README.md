# 19308: Q.commutative contradicts is_commutative of Determinant

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19308](https://github.com/sympy/sympy/issues/19308) |
| **State** | open |
| **Labels** | `matrices`, `matrices.expressions` |
| **Opened** | 2020-05-13 |
| **Updated** | 2026-03-27 |

## Body

I'm confused by this behavior:
```python
>>> from sympy import *
>>> f = MatrixSymbol(Symbol('f'), Integer(2), Integer(2))
>>> x = Mul(Integer(-1), Determinant(f))
>>> x.is_commutative
False
>>> ask(Q.commutative(x))
True
```

Is there a bug here? Or do the two "commutative"s mean very different things?
