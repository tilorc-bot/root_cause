# 15919: Evalf doesn't work for expressions involving Symbols

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#15919](https://github.com/sympy/sympy/issues/15919) |
| **State** | open |
| **Labels** | `core.evalf` |
| **Opened** | 2019-02-04 |
| **Updated** | 2020-05-27 |

## Body

See also #15897 

```julia
In [1]: r = RootOf(x**5 - x + 1, 0)                                                                                               

In [2]: r                                                                                                                         
Out[2]: 
       ⎛ 5           ⎞
CRootOf⎝x  - x + 1, 0⎠

In [3]: r.evalf()                                                                                                                 
Out[3]: -1.16730397826142

In [4]: exp(r*x)                                                                                                                  
Out[4]: 
          ⎛ 5           ⎞
 x⋅CRootOf⎝x  - x + 1, 0⎠
ℯ                        

In [5]: exp(r*x).evalf()                                                                                                          
Out[5]: 
          ⎛ 5           ⎞
 x⋅CRootOf⎝x  - x + 1, 0⎠
ℯ                        
```
