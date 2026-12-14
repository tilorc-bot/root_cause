# 20133: evalf does not evaluate a particular integral involving log

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20133](https://github.com/sympy/sympy/issues/20133) |
| **State** | open |
| **Labels** | `core.evalf`, `integrals` |
| **Opened** | 2020-09-22 |
| **Updated** | 2020-11-24 |

## Body

As the following example shows, there are some integrals involving log that are not numerically evaluated by evalf:

```
In [699]: y=symbols('y',real=True)
     ...: intg=integrate(1/log(1/(1 - y)), (y, 0, S(1)/5))/integrate(1/log(1/(1 - y)), (y, 0, 1))
     ...: intg.evalf(20)
     ...: 
Out[699]: 
1/5              
 ⌠               
 ⎮      1        
 ⎮  ────────── dy
 ⎮     ⎛  1  ⎞   
 ⎮  log⎜─────⎟   
 ⎮     ⎝1 - y⎠   
 ⌡               
 0               
─────────────────
 1               
 ⌠               
 ⎮     1         
 ⎮ ────────── dy 
 ⎮    ⎛  1  ⎞    
 ⎮ log⎜─────⎟    
 ⎮    ⎝1 - y⎠    
 ⌡               
 0               
```
