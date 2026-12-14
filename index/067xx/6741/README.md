# 6741: rename __name__ string for singletons

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6741](https://github.com/sympy/sympy/issues/6741) |
| **State** | open |
| **Labels** | `Bug`, `core`, `imported` |
| **Opened** | 2013-02-15 |
| **Updated** | 2021-11-19 |

## Body

```
>>> S((1+x).func.__name__)
<class 'sympy.core.add.Add'>
>>> S(S.One.func.__name__)
One
>>> S('S.One')
1
>>> S('One')
One
```
If `S.One.func.__name__` was "S.One" instead of "One" it would roundtrip through sympify. What the above shows is that S("One") becomes Symbol("One") instead of S.One.


Original issue for #6741: http://code.google.com/p/sympy/issues/detail?id=3642
Original author: https://code.google.com/u/117933771799683895267/

