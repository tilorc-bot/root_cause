# 30830: simplify supports matrices, but its type annotation doesn't reflect that

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#30830](https://github.com/sympy/sympy/issues/30830) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-10-24 |
| **Updated** | 2026-10-24 |

## Body

Example:

```python
from sympy import Matrix, cos, simplify, sin, symbols

x = symbols("x")
simplify(Matrix([[sin(x) ** 2 + cos(x) ** 2]]))  # Matrix([[1]])
```

`pyright`'s output:

```text
repro.py
  repro.py:4:7 - error: No overloads for "simplify" match the provided arguments (reportCallIssue)
  repro.py:4:16 - error: Argument of type "MutableDenseMatrix" cannot be assigned to parameter "expr" of type "Basic" in function "simplify"
    "MutableDenseMatrix" is not assignable to "Basic" (reportArgumentType)
2 errors, 0 warnings, 0 informations
```
