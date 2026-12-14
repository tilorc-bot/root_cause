# 27964: `ask(False, False)` wrongly gives False

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#27964](https://github.com/sympy/sympy/issues/27964) |
| **State** | open |
| **Labels** | `Wrong Result`, `assumptions` |
| **Opened** | 2025-04-17 |
| **Updated** | 2025-04-17 |

## Body

```python
from sympy import ask, Implies
print(ask(False, False)) # False (unexpected)
print(ask(Implies(False, False))) # True (expected)
```

It's a bit unintuitive, but both $F \implies F$ and $F \implies T$ are considered True. 

Edit: it would be better if `ask(False, False)` raised an inconsistent assumptions exception 
