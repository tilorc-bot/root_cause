# 14174: x - 1 is not recognized as a factor of x**n - 1

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14174](https://github.com/sympy/sympy/issues/14174) |
| **State** | open |
| **Labels** | `polys` |
| **Opened** | 2018-02-12 |
| **Updated** | 2019-02-26 |

## Body

```
>>> n = symbols('n', positive=True, integer=True)
>>> factor(x**(2*n) - 1)
(x**n - 1)*(x**n + 1)
>>> factor(x**n - 1)
x**n - 1
```
Preferably, it would return
```
x - 1                                      if n = 1


        n - 1   
         ___    
         ╲      
          ╲    k                           otherwise
(x - 1)⋅  ╱   x 
         ╱      
         ‾‾‾    
        k = 0           
```
