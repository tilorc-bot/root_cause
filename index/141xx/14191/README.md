# 14191: Sum doit for series which are demonstrably divergent

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14191](https://github.com/sympy/sympy/issues/14191) |
| **State** | open |
| **Labels** | `concrete`, `series` |
| **Opened** | 2018-02-13 |
| **Updated** | 2019-02-26 |

## Body

```
>>> Sum(((-1)**k), (k, 0, oo)).is_convergent()
False
>>> Sum(((-1)**k), (k, 0, oo)).doit()
  ∞        
 ___       
 ╲         
  ╲       k
  ╱   (-1) 
 ╱         
 ‾‾‾       
k = 0      
```
Returning the given expression gives no information to the user
If the convergence check was run after the summation failed, then useful information would have been provided to the user
