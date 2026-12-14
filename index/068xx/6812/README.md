# 6812: integrate() not evaluating the desired final solution

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6812](https://github.com/sympy/sympy/issues/6812) |
| **State** | open |
| **Labels** | `Bug`, `imported`, `integrals` |
| **Opened** | 2013-03-24 |
| **Updated** | 2021-11-19 |

## Body

```
>>> from sympy import *
>>> init_printing(use_unicode=False, wrap_line=False, no_global=True)
>>> x = Symbol('x')
>>> n = Symbol('n')


>>> integrate(exp(-x**2)*exp(-(n - x)**2), x)
  /                  
 |                   
 |    2          2   
 |  -x   -(n - x)    
 | e   *e          dx
 |                   
/        


>>> integrate(exp(-2*x**2 - n**2 + 2*n*x), x)
                 2                       
               -n                        
               ---    /  ___            \
   ___   ____   2     |\/ 2 *n     ___  |
-\/ 2 *\/ pi *e   *erf|------- - \/ 2 *x|
                      \   2             /
-----------------------------------------
                    4                    


The integrands in both the cases are equivalent but the first one does not give the desired solution.
```

Original issue for #6812: http://code.google.com/p/sympy/issues/detail?id=3713
Original author: https://code.google.com/u/110118527174861881051/

