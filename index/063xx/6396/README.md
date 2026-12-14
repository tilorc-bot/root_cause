# 6396: sum not recognized by summation  --- wishlist

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6396](https://github.com/sympy/sympy/issues/6396) |
| **State** | open |
| **Labels** | `Bug`, `concrete`, `imported` |
| **Opened** | 2012-06-18 |
| **Updated** | 2021-11-19 |

## Body

```
summation cannot do the following sum, which should be possible to identify as a polylogarithm:

In [4]: summation( t**z * exp(-t),(t,1,oo))
Out[4]: 
  ∞         
 ___        
 ╲          
  ╲    z  -t
  ╱   t ⋅ℯ  
 ╱          
 ‾‾‾        
t = 1
```

Original issue for #6396: http://code.google.com/p/sympy/issues/detail?id=3297
Original author: https://code.google.com/u/101829861740325140319/

