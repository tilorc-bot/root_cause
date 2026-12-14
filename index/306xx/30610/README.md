# 30610: ask(Q.extended_real(sqrt(x)), Q.negative(x)) wrongly gives True

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#30610](https://github.com/sympy/sympy/issues/30610) |
| **State** | open |
| **Labels** | `Wrong Result`, `assumptions` |
| **Opened** | 2026-09-29 |
| **Updated** | 2026-09-29 |

## Body

```python
from sympy import symbols, sqrt, ask, Q
from sympy.abc import x
print(ask(Q.extended_real(sqrt(x)), Q.negative(x))) # True
print(sqrt(-1).is_extended_real) # False
```
