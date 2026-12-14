# 15444: Calling expand( ) on matrix expressions raises an exception 

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#15444](https://github.com/sympy/sympy/issues/15444) |
| **State** | open |
| **Labels** | `matrices.expressions` |
| **Opened** | 2018-10-31 |
| **Updated** | 2018-10-31 |

## Body

```python
M = MatrixSymbol("M", k, k)
N = MatrixSymbol("N", k, k)
expr = M*(P + P.T)*N + N*(P + P.T)*M
expr.expand()
```

Expansion raises an exception. It shouldn't.
