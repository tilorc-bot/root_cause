# 23563: Series expansion of `airyai` at infinity undefined

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23563](https://github.com/sympy/sympy/issues/23563) |
| **State** | open |
| **Labels** | `series` |
| **Opened** | 2022-05-31 |
| **Updated** | 2022-05-31 |

## Body

A colleague asked if SymPy could handle this but apparently it cannot:
```python
In [13]: series(airyai(x), x, oo)
---------------------------------------------------------------------------
PoleError: 
Asymptotic expansion of airyai around [oo] is not implemented.
> /home/oscar/current/sympy/sympy.git/sympy/core/function.py(658)_eval_aseries()
    656         """
    657         from sympy.utilities.misc import filldedent
--> 658         raise PoleError(filldedent('''
    659             Asymptotic expansion of %s around %s is
    660             not implemented.''' % (type(self), args0)))
```
Also I don't know what this is:
```python
In [14]: series(airyai(x), x, zoo)
Out[14]: Ai(zoo)

In [15]: series(exp(x), x, zoo)
Out[15]: nan
```
Should expansion at `zoo` be the same as at `oo`?
