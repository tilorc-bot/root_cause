# 10642: AppliedUndef does not evaluate

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#10642](https://github.com/sympy/sympy/issues/10642) |
| **State** | open |
| **Labels** | `core`, `core.evalf`, `functions` |
| **Opened** | 2016-02-20 |
| **Updated** | 2019-03-20 |

## Body

```
>>> from sympy import *
>>> f=Function('f')
>>> f(sqrt(3)).n(2)
f(sqrt(3))
```

expecting `f(1.7)`

See also #10641

