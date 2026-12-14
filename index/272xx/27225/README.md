# 27225: floor() called on a non-primitive datatype(e.g. a Matrix) causes a RecursionError

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#27225](https://github.com/sympy/sympy/issues/27225) |
| **State** | open |
| **Labels** | `core`, `matrices` |
| **Opened** | 2024-11-06 |
| **Updated** | 2026-11-10 |

## Body

MWE:
```
from sympy import Matrix, floor

floor(Matrix([1,1,0]))
```

It seems that this ought to gracefully throw an error when called on something non-number like this.
