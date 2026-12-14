# 24394: calling invert on a symbol returns 0

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#24394](https://github.com/sympy/sympy/issues/24394) |
| **State** | open |
| **Labels** | `polys` |
| **Opened** | 2022-12-16 |
| **Updated** | 2023-03-22 |

## Body

Here is an example :
```
import sympy
multiplicate_inverse = sympy.Symbol("x").invert(7)
print(multiplicate_inverse) # 0
```

