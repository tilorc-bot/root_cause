# 5156: Units do not work together with evalf?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#5156](https://github.com/sympy/sympy/issues/5156) |
| **State** | open |
| **Labels** | `Bug`, `Matching`, `Needs Better Patch`, `imported` |
| **Opened** | 2010-09-17 |
| **Updated** | 2021-11-19 |

## Body

```
Hi everybody,

while working with the sympy.physics module an issue with the units appeared. I hope I am using the module correctly. While trying to calculate some real numbers the usual f.evalf(subs=...) did not work as without the units:

>>> from sympy import *
>>> from sympy.physics import units
>>>
>>> v = Symbol('v')

# expected behavior
>>> g = v / 100
>>> g.evalf(subs={v:10})
0.100000000000000

>>> g = v/units.c
>>> g
v*s/(299792458*m)
# substitution did not happen here: 
>>> g.evalf(subs={v:10})
3.33564095198152e-9*v*s/m

# no substitution here either:
>>> g.evalf(subs=({v:1000*units.m/units.s}))
3.33564095198152e-9*v*s/m

# but it works with this syntax:
>>> g.evalf().subs({v:1000*units.m/units.s})
3.33564095198152e-6

Am I missing something or is this a bug that can be fixed/worked around?

Alexander
```

Original issue for #5156: http://code.google.com/p/sympy/issues/detail?id=2057
Original author: https://code.google.com/u/115849668097078750829/

