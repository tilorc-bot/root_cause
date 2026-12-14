# 21560: `1**x == 1` but `1**oo -> nan`

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21560](https://github.com/sympy/sympy/issues/21560) |
| **State** | open |
| **Labels** | `core` |
| **Opened** | 2021-06-01 |
| **Updated** | 2021-11-21 |

## Body

Both of the autosimplifications cannot be true. In the context of AccumBounds I could believe that `1**oo -> 1` might not be what you want but in other contexts it seems that an exact `1` raised to any power, even `oo`, should be 1 as the symbolic case asserts.

Here are some other cases:
```python
>>> x**0
1
>>> 0**z  #if z != 0 because x**0 == 1
0
>>> nan**z #if z != 0 else 1 for the same reason
nan

Note that 0**z behaves well since it is 
  1 if z is 0, 
  nan if z is nan or not real, 
  zoo if z is negative,
  0 otherwise:

>>> 0**z 
0**z
```
see also #6275
