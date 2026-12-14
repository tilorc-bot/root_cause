# 30407: Add test to prevent direct import of mpmath

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#30407](https://github.com/sympy/sympy/issues/30407) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-09-03 |
| **Updated** | 2026-09-09 |

## Body

We should not allow expressions like:

```python
import mpmath
from mpmath import workprec
```

correct way is to add relative imports inside methods:

```python
from sympy.external.mpmath import prec_to_dps, local_workprec
```

This could be enforced by a code quality check.
