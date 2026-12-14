# 16851: make SymPy safer in terms of decision with precisionless numbers

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16851](https://github.com/sympy/sympy/issues/16851) |
| **State** | open |
| **Labels** | `core.evalf`, `floats` |
| **Opened** | 2019-05-17 |
| **Updated** | 2019-06-06 |

## Body

Perhaps we should make relationals **reject evaluation of a relational** involving Float that had `_prec=1` so `z.n() < 1` would yield something like `1.e-124 < 0` or raise an error saying that it didn't evaluate. Of course one could get around this by doing `z.n().n()` unless we also **disabled evaluation** of a precisionless number, too.
```python
>>> z = cos(1)**2+sin(1)**2 - 1
>>> z.n()
-0.e-124
>>> _._prec
1 -> this is mpmath's way of saying it doesn't know what the value is
>>> z.n().n()
-3.78182804184504e-124
>>> _._prec
53
```

I forget right now if there is anything that can be said about such a number. It is tempting to say that `z < 1e-12` should pass but there may be surprising situations where, with greater precision, a larger value results for some expressions.
