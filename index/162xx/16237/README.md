# 16237: PurePoly: Mul(p, p) != p*p

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16237](https://github.com/sympy/sympy/issues/16237) |
| **State** | open |
| **Labels** | `core`, `polys` |
| **Opened** | 2019-03-12 |
| **Updated** | 2019-03-12 |

## Body

Maybe I'm just misunderstanding how this works but I thought that `Mul(p, p)` would generally be equivalent to `p * p` but it doesn't seem to be here:
```julia
In [14]: p = PurePoly(x**2-1)                                                                                                                                 

In [15]: p                                                                                                                                                    
Out[15]: PurePoly(x**2 - 1, x, domain='ZZ')

In [16]: p * p                                                                                                                                                
Out[16]: PurePoly(x**4 - 2*x**2 + 1, x, domain='ZZ')

In [17]: Mul(p, p)                                                                                                                                            
Out[17]: 
                                  2
PurePoly(x**2 - 1, x, domain='ZZ') 

In [18]: Mul(p, p) == p * p                                                                                                                                   
Out[18]: False
```
