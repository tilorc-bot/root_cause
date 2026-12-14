# 28077: convert_to leads to wrong unit

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#28077](https://github.com/sympy/sympy/issues/28077) |
| **State** | open |
| **Labels** | `physics.units` |
| **Opened** | 2025-05-18 |
| **Updated** | 2025-05-25 |

## Body

physics.units `convert_to` gives the wrong unit in this simple example. Run under SymPy 1.14.0 (Python 3.13.2-64-bit)

```python
from sympy.physics.units import *
expr = K * (gram / kilogram * J / K + J / K)

print(convert_to(expr, J).simplify())
# 1001*joule**2/(1000000*kelvin)

print(convert_to(expr.simplify(), J))
# 1001*joule/1000
```
