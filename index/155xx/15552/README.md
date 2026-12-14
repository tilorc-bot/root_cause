# 15552: rootof fails to find solvable roots of some quartics

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#15552](https://github.com/sympy/sympy/issues/15552) |
| **State** | open |
| **Labels** | `polys` |
| **Opened** | 2018-11-27 |
| **Updated** | 2019-01-25 |

## Body

The `rootof` function fails to find the roots of `x**4 + 4*x**1 + 1` and returns a `CRootOf` instead. It works for other quartics but not this one:
```julia
In [1]: rootof(x**4 + x**2 + 1, 0)                                                                                                                            
Out[1]: 
  1   √3⋅ⅈ
- ─ - ────
  2    2  

In [2]: rootof(x**4 + 4*x**2 + 1, 0)                                                                                                                          
Out[2]: 
       ⎛ 4      2       ⎞
CRootOf⎝x  + 4⋅x  + 1, 0⎠

In [3]: roots(x**4 + 4*x**2 + 1)                                                                                                                              
Out[3]: 
⎧     _________         _________          ________         ________   ⎫
⎨-ⅈ⋅╲╱ -√3 + 2 : 1, ⅈ⋅╲╱ -√3 + 2 : 1, -ⅈ⋅╲╱ √3 + 2 : 1, ⅈ⋅╲╱ √3 + 2 : 1⎬
⎩                                                                      ⎭
```
