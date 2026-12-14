# 28150: ask(Q.real(Pow(0, -1, evaluate=False))) gives True

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#28150](https://github.com/sympy/sympy/issues/28150) |
| **State** | open |
| **Labels** | `Wrong Result`, `assumptions` |
| **Opened** | 2025-06-14 |
| **Updated** | 2025-09-28 |

## Body

```python
from sympy import ask, Q, Pow
ask(Q.real(Pow(0, -1, evaluate=False))) # gives True wrongly
```

I believe this behavior is a consequence of the following helper function:
https://github.com/sympy/sympy/blob/e17302a7e58f564550f0517061bf9ad376e5957f/sympy/assumptions/handlers/sets.py#L232-L239
