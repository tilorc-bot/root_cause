# 26208: Asymptotic series expansions for Shi & Chi functions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#26208](https://github.com/sympy/sympy/issues/26208) |
| **State** | open |
| **Labels** | `series` |
| **Opened** | 2024-02-10 |
| **Updated** | 2026-02-24 |

## Body

Though the limits work for most general points, these limits can also work more simply through gruntz if we have asymptotic series expansions. Currently we have none 
```
>>> Shi(x).series(x, oo)
Traceback (most recent call last):
...................
sympy.core.function.PoleError:
Asymptotic expansion of Shi around [oo] is not implemented.
>>>
>>> Chi(x).series(x, oo)
Traceback (most recent call last):
.................
sympy.core.function.PoleError:
Asymptotic expansion of Chi around [oo] is not implemented.
```
