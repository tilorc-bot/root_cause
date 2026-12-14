# 27705: Inconsistency in ask(Q.finite(oo * y), Q.zero(y)) returning False instead of None

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#27705](https://github.com/sympy/sympy/issues/27705) |
| **State** | open |
| **Labels** | `assumptions` |
| **Opened** | 2025-03-06 |
| **Updated** | 2025-03-31 |

## Body

**Issue Description:**
There is an inconsistency in how ask evaluates the finiteness of oo * y when y is zero. The two similar queries give different results:

**Expected Behavior:**
Multiplying infinity (oo) by zero (0) is an indeterminate form, so it should return None (unknown), not False.

**Current Behavior:**
```
from sympy import oo, ask, Q
print(ask(Q.finite(oo * y), Q.eq(y, 0)))   # Returns None (correct)
print(ask(Q.finite(oo * y), Q.zero(y)))    # Returns False (incorrect)
```

The first query correctly returns ```None```, indicating uncertainty.
The second query incorrectly returns ```False```, which suggests that ```oo * 0``` is definitively not finite.
