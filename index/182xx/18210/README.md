# 18210: Make cache thread-local

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#18210](https://github.com/sympy/sympy/issues/18210) |
| **State** | open |
| **Labels** | `core` |
| **Opened** | 2020-01-03 |
| **Updated** | 2020-03-03 |

## Body

Please refer to PR #18198.

SymPy's global parameters are now thread-local, but cache is not. This leads to undesired result in multi-threading process.

I have tried to make cache thread-local by modifying `sympy.core.cache` like this:
``` python
>>> import threading
>>> ns = threading.local()
>>> ns.CACHE = _cache()
```
However, this was not working. Cache in one thread was still intefering the other.
Any suggestion on this, please?
