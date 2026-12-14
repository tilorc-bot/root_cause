# 11898: no easy way set default backend for plotting module

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11898](https://github.com/sympy/sympy/issues/11898) |
| **State** | open |
| **Labels** | `plotting` |
| **Opened** | 2016-12-04 |
| **Updated** | 2019-03-13 |

## Body

lets say i have `matplotlib` installed but i still want to use `text` backend. I should be able to pass a parameter `backend="text"` or some thing like that to `Plot`, but that wont work.

How can i set a default backend?

example:
```
>>> from sympy import symbols
>>> from sympy.plotting import plot
>>> x = symbols('x')
>>> p1 = plot(x*x,backend="text")  <--- this won't work
``` 
