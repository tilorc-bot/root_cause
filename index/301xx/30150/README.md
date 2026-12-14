# 30150: logic: `satisfiable` raises an `AssertionError` for queries involving `Q.ne`

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#30150](https://github.com/sympy/sympy/issues/30150) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-07-26 |
| **Updated** | 2026-07-27 |

## Body

```python
from sympy import symbols, Q, ask
from sympy.logic.inference import satisfiable

a, b = symbols('a b')
assumption = Q.gt(a, b)

print(ask(Q.ne(a, b), assumption))  # Prints None
print(satisfiable(Q.ne(a, b) & assumption, use_lra_theory=True)) # Raises AssertionError 
```

`satisfiable` raises an `AssertionError` for the same problem when `use_lra_theory` is set to True.

Code Tested on:
Py version: Python 3.13.5
OS: Ubuntu 24.04.3
Version of sympy: Master branch of sympy (1.15.0.dev0)
