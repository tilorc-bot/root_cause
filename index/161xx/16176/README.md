# 16176: retain function assumptions when replacing them with symbols

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16176](https://github.com/sympy/sympy/issues/16176) |
| **State** | open |
| **Labels** | `assumptions` |
| **Opened** | 2019-03-06 |
| **Updated** | 2019-03-06 |

## Body

Sometimes in solvers and differentiation code, something like the following happens:

```python
if not x.is_Symbol:
    d = Dummy()
    eq = eq.subs(x, d)
```
It might be worth considering retention of the assumptions. I am not sure of an easy way to do this, however. Maybe a function that would do something like the following would be useful.
```python
from sympy.core.assumptions import _assume_defined
assumptions = {}
for a in _assume_defined:
    k = 'is_' + a
    ai = getattr(x, k, None)
    assumptions[k] = ai
assumptions['is_scalar'] = v.is_scalar  # I'm not sure what others aren't part of the assumption system...
d = Dummy(**assumptions)
```

I am just leaving this here as an idea. Maybe it's not necessary because after working with the dummy symbol, the real expressions are returned and any simplification can happen then.
