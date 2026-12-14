# 14142: Sum(binomial(n,m)*x**m, (m, 0, n)) is given an irrelevant convergence condition and there is a strange factorization when y's are present

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14142](https://github.com/sympy/sympy/issues/14142) |
| **State** | open |
| **Labels** | `concrete` |
| **Opened** | 2018-02-10 |
| **Updated** | 2019-02-26 |

## Body

```
>>> pprint(Sum(binomial(n,m)*x**m, (m, 0, n)).doit())
⎧         n               
⎪  (x + 1)     for │x│ ≤ 1
⎪                         
⎪  n                      
⎪ ____                    
⎪ ╲                       
⎨  ╲    m ⎛n⎞             
⎪   ╲  x ⋅⎜ ⎟             
⎪   ╱     ⎝m⎠   otherwise 
⎪  ╱                      
⎪ ╱                       
⎪ ‾‾‾‾                    
⎩m = 0
>>> pprint(Sum(binomial(n,m)*x**m*y**(n-m), (m, 0, n)).doit())
⎧              n                 
⎪     n ⎛x    ⎞           │x│    
⎪    y ⋅⎜─ + 1⎟       for │─│ ≤ 1
⎪       ⎝y    ⎠           │y│    
⎪                                
⎪  n                             
⎪ ____                           
⎨ ╲                              
⎪  ╲    m  -m  n ⎛n⎞             
⎪   ╲  x ⋅y  ⋅y ⋅⎜ ⎟             
⎪   ╱            ⎝m⎠   otherwise 
⎪  ╱                             
⎪ ╱                              
⎪ ‾‾‾‾                           
⎩m = 0
```

Closing this issue would close #5446 

