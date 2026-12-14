# 27828: Why is S('x') + S('6/4',evaluate=False) evaluated to x + 3/2?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#27828](https://github.com/sympy/sympy/issues/27828) |
| **State** | open |
| **Labels** | `unevaluated` |
| **Opened** | 2025-03-25 |
| **Updated** | 2025-03-26 |

## Body

```py
from sympy import S
print(S('x + 6/4',evaluate=False))
print(S('x') + S('6/4',evaluate=False)) # why is it evaluated?
print(S('1 + 6/4',evaluate=False))
print(S('1') + S('6/4',evaluate=False))
```
```
x + 6/4
x + 3/2
1 + 6/4
1 + 6/4
```

