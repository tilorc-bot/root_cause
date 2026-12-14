# 25200: Inconsistency between passing assumptions with assuming vs with ask

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25200](https://github.com/sympy/sympy/issues/25200) |
| **State** | open |
| **Labels** | `assumptions` |
| **Opened** | 2023-06-03 |
| **Updated** | 2023-07-16 |

## Body

```
from sympy import assuming, Q, ask
from sympy.abc import x, y

print(ask(x>y, x>y)) # returns True as I would expect. 

with assuming(x>y):
    print(ask(x>y)) # returns None when I would expect it to return True
```

The problem occurs in the following lines of the [ask function](https://github.com/sympy/sympy/blob/master/sympy/assumptions/ask.py)
```
# direct resolution method, no logic
res = key(*args)._eval_ask(assumptions)
if res is not None:
    return bool(res)
```
Here only the assumptions are passed to _eval_ask. Any that may have been introduced with assuming or global_assumptions.add() are ignored.

Edit: simplified
