# 27878: `ask(Q.positive(x), Q.positive(x**3))` gives None instead of True

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#27878](https://github.com/sympy/sympy/issues/27878) |
| **State** | open |
| **Labels** | `assumptions` |
| **Opened** | 2025-04-02 |
| **Updated** | 2026-03-27 |

## Body

```python
from sympy import ask, Q
from sympy.abc import x

print(ask(Q.positive(x), Q.positive(x**3))) # None
print(ask(Q.positive(x**3), Q.positive(x))) # True
```

This is an interesting example of the assumption system not being able to do something, because its one that the recursive handler's approach used in the ask function is incapable of handling. I believe this is one of the reasons we should move away from the recursive handlers system — inferences can be made about expressions based on their subexpressions but not the other way around. 
