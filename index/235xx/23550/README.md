# 23550: error integration to error function: exp(-a**2*x**2+b)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23550](https://github.com/sympy/sympy/issues/23550) |
| **State** | open |
| **Labels** | `integrals` |
| **Opened** | 2022-05-28 |
| **Updated** | 2022-05-29 |

## Body

```python
from sympy import *

a = Symbol('a')
b = Symbol('b')
x = Symbol('x')
integrate(exp(-a*x**2/2), x)

/                /  ___   ___  \            
|  ___   ____    |\/ 2 *\/ a *x|            
|\/ 2 *\/ pi *erf|-------------|            
|                \      2      /            
<-------------------------------  for a != 0
|                ___                        
|            2*\/ a                         
|                                           
\               x                 otherwise 

integrate(exp(-a*x**2/2+b), x)

   ___   ____    / -1    b     |\/ 2 *a*x| 
-\/ 2 *\/ pi *  /  --- *e *erfi|---------| 
              \/    a          |     ____| 
                               \ 2*\/ -a / 
-------------------------------------------
                     2                     
```
obviously, the latter should not have `erfi`
