# 7109: integrate(sqrt(a**2/(a**2-x**2)), x) can't do it

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#7109](https://github.com/sympy/sympy/issues/7109) |
| **State** | open |
| **Labels** | `integrals` |
| **Opened** | 2013-09-09 |
| **Updated** | 2019-04-16 |

## Body

```
>>> var("x a")
(x, a)
>>> integrate(sqrt(a**2/(a**2-x**2)), x)
⌠                   
⎮       _________   
⎮      ╱     2      
⎮     ╱     a       
⎮    ╱   ───────  dx
⎮   ╱     2    2    
⎮ ╲╱     a  - x     
⌡
```

Original issue for #7109: http://code.google.com/p/sympy/issues/detail?id=4010
Original author: https://code.google.com/u/104039945248245758823/

