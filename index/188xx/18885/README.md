# 18885: Different results for QQ<sqrt(5)>() and QQ<sqrt(5)>

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#18885](https://github.com/sympy/sympy/issues/18885) |
| **State** | open |
| **Labels** | `polys` |
| **Opened** | 2020-03-17 |
| **Updated** | 2020-03-19 |

## Body

I expected to get the same results for calculations in `QQ<sqrt(5)>()` as `QQ<sqrt(5)>` but in this example I do not:
```julia
In [44]: K, (a, b) = sfield([-7 - 3*sqrt(5), -3*sqrt(5) - 3], extension=True)                                                                                 

In [45]: K = K.to_domain()                                                                                                                                    

In [46]: K                                                                                                                                                    
Out[46]: QQ<sqrt(5)>()

In [47]: K.to_sympy(a)                                                                                                                                        
Out[47]: -7 - 3⋅√5

In [48]: K.to_sympy(b)                                                                                                                                        
Out[48]: -3⋅√5 - 3

In [49]: K.to_sympy(a/b)                                                                                                                                      
Out[49]: 
3⋅√5 + 7
────────
3 + 3⋅√5

In [50]: K.domain                                                                                                                                             
Out[50]: QQ<sqrt(5)>

In [51]: a = K.domain.convert(a.as_expr())                                                                                                                    

In [52]: b = K.domain.convert(b.as_expr())                                                                                                                    

In [53]: K.domain.to_sympy(a)                                                                                                                                 
Out[53]: -7 - 3⋅√5

In [54]: K.domain.to_sympy(b)                                                                                                                                 
Out[54]: -3⋅√5 - 3

In [55]: K.domain.to_sympy(a/b)                                                                                                                               
Out[55]: 
2   √5
─ + ──
3   3 
```
