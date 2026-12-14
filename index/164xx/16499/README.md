# 16499: (sin(x)/cos(x)).rewrite(tan(x)) should give tan(x)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16499](https://github.com/sympy/sympy/issues/16499) |
| **State** | open |
| **Labels** | `core` |
| **Opened** | 2019-03-30 |
| **Updated** | 2019-03-30 |

## Body

Rewrite tan could be improved here:
```julia
In [39]: expr = sin(x)/cos(x)                                                                                                                  

In [40]: expr                                                                                                                                  
Out[40]: 
sin(x)
──────
cos(x)

In [41]: expr.rewrite(tan)                                                                                                                     
Out[41]: 
       ⎛x⎞ 
  2⋅tan⎜─⎟ 
       ⎝2⎠ 
───────────
       2⎛x⎞
1 - tan ⎜─⎟
        ⎝2⎠
```
I would like that to be just `tan(x)`.
