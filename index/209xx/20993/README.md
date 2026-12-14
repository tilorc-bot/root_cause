# 20993: Quantity don't get replaced properly when using subs

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20993](https://github.com/sympy/sympy/issues/20993) |
| **State** | open |
| **Labels** | `physics.units` |
| **Opened** | 2021-02-22 |
| **Updated** | 2021-02-23 |

## Body

Why does `Quantity` objects don't get replaced as `Symbol`s when using subs? Is this expected? Is there any workaround or should I just use subs twice?

Ex:
```python
>>> from sympy import symbols
>>> from sympy.physics.units import cm
>>> x, y = symbols("x y")
>>> x.subs({x: 2 * y,  y: 1})
2
>>> # expecting the following to return "2" but it doesn't sub the cm
>>> x.subs({x: 2 * cm,  cm: 1})
2*cm
>>> # I have to use subs twice...
>>> x.subs({x: 2 * cm}).subs({cm: 1})
2
```
