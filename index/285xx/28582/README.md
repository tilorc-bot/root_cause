# 28582: Inconsistent numeric evaluation in codegen.cfunctions: Cbrt, Sqrt, fma, and hypot don't evaluate

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#28582](https://github.com/sympy/sympy/issues/28582) |
| **State** | open |
| **Labels** | `codegen` |
| **Opened** | 2025-11-10 |
| **Updated** | 2025-12-08 |

## Body

### Problem

Several functions in `sympy.codegen.cfunctions` don't evaluate when given numeric arguments, creating inconsistency within the module.

### Current Behavior

```python
from sympy.codegen.cfunctions import *

# These evaluate correctly ✓
expm1(0)      # Returns: 0
log1p(0)      # Returns: 0
exp2(10)      # Returns: 1024
log2(1024)    # Returns: 10
log10(100)    # Returns: 2

# These don't evaluate ✗
Cbrt(8)       # Returns: Cbrt(8)     Expected: 2
Sqrt(4)       # Returns: Sqrt(4)     Expected: 2
fma(2, 3, 4)  # Returns: fma(2, 3, 4)  Expected: 10
hypot(3, 4)   # Returns: hypot(3, 4)   Expected: 5
```*
