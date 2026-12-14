# 19331: sympy.factor() doesn't have an effect on matrix?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19331](https://github.com/sympy/sympy/issues/19331) |
| **State** | open |
| **Labels** | `core`, `matrices` |
| **Opened** | 2020-05-15 |
| **Updated** | 2020-11-20 |

## Body

When I call `sympy.expand()` on a matrix, all matrix elements get expanded, as expected.

However, when I call `sympy.factor()`, nothing happens?

```pycon
>>> import sympy as sp
>>> a, b = sp.symbols('a b')
>>> one = sp.Matrix([(a - b)**2])
>>> one
Matrix([[(a - b)**2]])
>>> two = sp.expand(one)
>>> two
Matrix([[a**2 - 2*a*b + b**2]])
>>> sp.factor(two)
Matrix([[a**2 - 2*a*b + b**2]])
```

Expected result:

```pycon
>>> sp.factor(two)
Matrix([[(a - b)**2]])
```

Am I doing something wrong?

I'm using the `master` branch of SymPy.
