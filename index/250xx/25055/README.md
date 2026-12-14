# 25055: (3 % (c + 1)) where c is positive integer wrongly evaluates to 2 - c

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25055](https://github.com/sympy/sympy/issues/25055) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2023-04-15 |
| **Updated** | 2023-04-15 |

## Body

```
import sympy
c = sympy.Symbol('c', positive=True, integer=True)
print(3 % (c + 1))
```

prints 2 - c. But, e.g.,`(3 % (c + 1).xreplace({c: 20}))` prints 3

This behavior persists as of  bce780e23c0408e76c83d1c2866b469baa1e1e66

cc @asmeurer 
