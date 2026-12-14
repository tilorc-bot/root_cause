# 15753: Powers of CRootOf don't reduce

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#15753](https://github.com/sympy/sympy/issues/15753) |
| **State** | open |
| **Labels** | `polys`, `solvers.dsolve` |
| **Opened** | 2019-01-08 |
| **Updated** | 2026-10-20 |

## Body

It should be possible to simplify expressions involving `CRootOf` where they are substituted into the polynomial that they solve:
```julia
In [1]: r = CRootOf(x**5 - x + 1, 0)                                                                                                                          

In [2]: r**5 - r + 1                                                                                                                                          
Out[2]: 
                      5                             
       ⎛ 5           ⎞               ⎛ 5           ⎞
CRootOf⎝x  - x + 1, 0⎠  + 1 - CRootOf⎝x  - x + 1, 0⎠

In [3]: simplify(r**5 - r + 1)                                                                                                                                
Out[3]: 
                      5                             
       ⎛ 5           ⎞               ⎛ 5           ⎞
CRootOf⎝x  - x + 1, 0⎠  + 1 - CRootOf⎝x  - x + 1, 0⎠
```

It should be straightforward to do this by reducing e.g. `CRootOf(x**5-x+1,0)**n` where `n >= 5` e.g.:

```
CRootOf(x**5 - x + 1, 0)**5    ----->   CRootOf(x**5 - x + 1, 0) - 1
```

With that reduction the expressions above would cancel to zero.
