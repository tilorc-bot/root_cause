# 5949: integration of (x**(n-1))*sqrt(1+x**n)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#5949](https://github.com/sympy/sympy/issues/5949) |
| **State** | open |
| **Labels** | `Bug`, `imported`, `integrals` |
| **Opened** | 2011-11-17 |
| **Updated** | 2021-11-19 |

## Body

```
The integration of (x**(n-1))*sqrt(1+x**n) fails,
if n is a negative integer.

Example:
In [234]: integrate((x**-2)*sqrt(1+x**-1), x)
⌠               
⎮     ⎽⎽⎽⎽⎽⎽⎽   
⎮    ╱     1    
⎮   ╱  1 + ─    
⎮ ╲╱       x    
⎮ ─────────── dx
⎮       2       
⎮      x        
⌡               

Gabor Takacs
```

Original issue for #5949: http://code.google.com/p/sympy/issues/detail?id=2850
Original author: https://code.google.com/u/114262867030455207545/
Referenced issues: #4492

