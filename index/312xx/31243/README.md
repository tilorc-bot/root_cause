# 31243: diophantine with permute=True adds spurious solutions to quadratic equations

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#31243](https://github.com/sympy/sympy/issues/31243) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-11-22 |
| **Updated** | 2026-11-22 |

## Body

```python
>>> from sympy import diophantine, symbols
>>> x, y = symbols("x y", integer=True)
>>> sorted(diophantine(x**2 + x + y**2, permute=True))
[(-1, 0), (0, 0), (1, 0)]
```

The expected result is `[(-1, 0), (0, 0)]`. Substituting `(1, 0)` gives `2`.

The sign check combines the linear coefficients with `and`, so the zero coefficient of `y` enables an invalid sign flip of `x`. [Source](https://github.com/sympy/sympy/blob/bcf9f79d0fa0435b853d98e405810234d3fff2ee/sympy/solvers/diophantine/diophantine.py#L1424-L1435)

Reproduced on SymPy 1.14.0 and `master` at `bcf9f79`.
