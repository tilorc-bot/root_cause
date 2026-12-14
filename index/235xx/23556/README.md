# 23556: Unexpected plot() behavior: won't in range defined by xlim

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23556](https://github.com/sympy/sympy/issues/23556) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2022-05-29 |
| **Updated** | 2022-05-29 |

## Body

```python
from sympy import *
x = Symbol('x')

f = x - 10
plot(f, xlim=[10, 20], backend='text')
```

Produces:
```
      0 |                                                     ..
        |                                                  ...  
        |                                                ..     
        |                                             ...       
        |                                          ...          
        |                                        ..             
        |                                     ...               
        |                                  ...                  
        |                                ..                     
        |                             ...                       
    -10 |--------------------------...--------------------------
        |                       ...                             
        |                     ..                                
        |                  ...                                  
        |               ...                                     
        |             ..                                        
        |          ...                                          
        |       ...                                             
        |     ..                                                
        |  ...                                                  
    -20 |_______________________________________________________
         -10                        0                          10
```

Which is unexpected. Why plotting `[-10, 10]`, when I ask from `[10, 20]`? Similarly, the `matplotlib` backend fails. `sympy.__version__ '1.10.1'`. Tested on debianLinux local 5.10.0-14-amd64 sympy/sympy.github.com#1 SMP Debian 5.10.113-1 (2022-04-29) x86_64 GNU/Linux. Python version 3.9.2
 
