# 25327: add name attribute to defined functions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25327](https://github.com/sympy/sympy/issues/25327) |
| **State** | open |
| **Labels** | `functions` |
| **Opened** | 2023-07-05 |
| **Updated** | 2023-07-18 |

## Body

From [here](https://stackoverflow.com/questions/59853725/sympy-get-symbol-name/59862015#59862015) 
```python
>>> s=Symbol('s');f=Function('f');a=f(s);b=tan(s)
>>> s.name
's'
>>> f.name
'f'
>>> a.func.name
'f'
>>> str(b.func)
'tan'
```
Should we have a `name` attribute for defined functions so `tan(x).func.name` would give `tan`?
