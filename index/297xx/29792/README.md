# 29792: wrong result: `integrate(sqrt(2 - x) * sqrt(1 / (2 - x)), (x, 0, 1))`

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#29792](https://github.com/sympy/sympy/issues/29792) |
| **State** | open |
| **Labels** | `Wrong Result`, `integrals`, `integrals.meijerg` |
| **Opened** | 2026-05-24 |
| **Updated** | 2026-10-24 |

## Body

sympy commit hash: c0a595d78fb2a2c4b0dfa7f2ee720fde84918c6c


```python
In [1]: integrate(sqrt(2 - x) * sqrt(1 / (2 - x)), (x, 0, 1))
Out[1]: -1
```

Expected:

```python
1
```

