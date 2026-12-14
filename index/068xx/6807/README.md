# 6807: atoms does not work correctly in the otherwise case of Piecewise

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6807](https://github.com/sympy/sympy/issues/6807) |
| **State** | open |
| **Labels** | `Bug`, `core`, `functions.elementary.piecewise`, `imported` |
| **Opened** | 2013-03-20 |
| **Updated** | 2021-11-19 |

## Body

```
Currently, the recomended use of Piecewise is

from sympy.abc import x, f, g

p = Piecewise( (0, x<-1), (f, x<=1), (g, True))

where the last case represents the "otherwise" in a Piecewise function.

However,

p.atoms(Symbol) 

equals to

[x, f, g , True]

creating a probem for code generation. Drilling down, the problem seems to be that the method atoms of sympy.basic.Basic wraps the literal value True with a symbol of type Dummy .

I went down the structure but I didn't find the extact place in the basic.py module where this happens
```

Original issue for #6807: http://code.google.com/p/sympy/issues/detail?id=3708
Original author: https://code.google.com/u/114436063493239873789/
Referenced issues: #5630

