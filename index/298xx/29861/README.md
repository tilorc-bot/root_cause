# 29861: `ask(Q.eq(a, a+1))` gives False

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#29861](https://github.com/sympy/sympy/issues/29861) |
| **State** | open |
| **Labels** | `Wrong Result`, `assumptions` |
| **Opened** | 2026-06-10 |
| **Updated** | 2026-06-16 |

## Body

```python
from sympy.abc import a
from sympy import ask, Q
ask(Q.eq(a, a+1)) # False
```
This may seem correct at first but it's not. Suppose a=oo, then Q.eq(oo, oo+1) should be true. 


I suspect this is caused by `is_eq` relying on sympy's deeply flawed automatic simplification: 
https://github.com/sympy/sympy/blob/301aa35b33dcfeee83387c7026b414a73a1c1109/sympy/core/relational.py#L1594-L1603

~I don't think it's possible to fix this bug in `is_eq` without fundamentally changing how it and/or automatic simplification works. Instead, I think we should prevent the new assumption system from using it or depending on any core relational method. See https://github.com/sympy/sympy/issues/29413 for another example where this led to a bug.~
