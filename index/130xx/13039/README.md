# 13039: Problem in pretty printing

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#13039](https://github.com/sympy/sympy/issues/13039) |
| **State** | open |
| **Labels** | `printing`, `vector` |
| **Opened** | 2017-07-25 |
| **Updated** | 2017-08-09 |

## Body

>>>from sympy import *
>>>from sympy.vector import *
>>>x=symbols('x')
>>>e=CoordSys3D('e')
>>>e=((x/2)**x)*e.i
>>> pprint(e)
`
Gives output:
⎛   x⎞ e_i
⎜⎛x⎞ e_i ⎟
⎜⎜─⎟ ⎟    
⎝⎝2⎠ ⎠  

Which isn't proper ( **exponent breaks the bracket** ). Is there any way to fix this?
