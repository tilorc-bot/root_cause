# 15083: Piecewise float/int <= bounds

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#15083](https://github.com/sympy/sympy/issues/15083) |
| **State** | open |
| **Labels** | `core` |
| **Opened** | 2018-08-12 |
| **Updated** | 2019-01-31 |

## Body

This difference doesn't make sense.
When 1 is a float
```
>>> x = Symbol('x')
>>>Piecewise((123, x < 1), (456, x >= 1.0))
Piecewise((123, x < 1), (456, x >= 1.0))
```
but if 1 is an int
```
>>> Piecewise( (123, x<1), (456 , x>=1) )
Piecewise((123, x < 1), (456, True))
```
I think there is the 'otherwise' behavior here. If I put more (exprs, conds) after the second Piecewise, they don't show up.
```
>>>Piecewise( (123, x<1), (456 , x>=1) , (789, x>4) )
Piecewise((123, x < 1), (456, True))
```
It shows up using the float(1).
```
>>>Piecewise( (123, x<1), (456 , x>=1.) , (789, x>4) )
Piecewise( (123, x<1), (456 , x>=1.) , (789, x>4) )
```
