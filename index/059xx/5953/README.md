# 5953: summation(exp(-l_1*i - l_2*j), (j, 0, i), (i, 0, n)) doesn't work

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#5953](https://github.com/sympy/sympy/issues/5953) |
| **State** | open |
| **Labels** | `Bug`, `concrete`, `imported` |
| **Opened** | 2011-11-19 |
| **Updated** | 2021-11-19 |

## Body

```
In [74]: var('i j l_1 l_2')
Out[74]: (i, j, l₁, l₂)

In [76]: summation(exp(-l_1*i - l_2*j), (j, 0, i), (i, 0, n))
Out[76]: 
  n     i                
 ___   ___               
 \  `  \  `              
  \     \    -i⋅l₁ - j⋅l₂
  /     /   ℯ            
 /__,  /__,              
i = 0 j = 0              

In [77]: summation(exp(-l_1*i - l_2*j).expand(), (j, 0, i), (i, 0, n))
Out[77]: 
  n     i                
 ___   ___               
 \  `  \  `              
  \     \    -i⋅l₁  -j⋅l₂
  /     /   ℯ     ⋅ℯ     
 /__,  /__,              
i = 0 j = 0              

In [78]: summation(x**i*y**j, (j, 0, i), (i, 0, n))
Out[78]: 
  ⎛   n    n    ⎞         n + 1      
y⋅⎝x⋅x ⋅y⋅y  - 1⎠      - x      + 1  
───────────────── + ─────────────────
(y - 1)⋅(x⋅y - 1)   (-x + 1)⋅(-y + 1)

In [79]: summation(x**-i*y**-j, (j, 0, i), (i, 0, n))
Out[79]: 
    -n - 1         -n  -n ⎛   n    n    ⎞
 - x       + 1    x  ⋅y  ⋅⎝x⋅x ⋅y⋅y  - 1⎠
─────────────── - ───────────────────────
⎛    1⎞ ⎛    1⎞      (y - 1)⋅(x⋅y - 1)   
⎜1 - ─⎟⋅⎜1 - ─⎟                          
⎝    x⎠ ⎝    y⎠                          


As you can see, it should work (the first two are the same as the last two, only with x and y replaced with some constant exponentials, but summation doesn't recognize them as powers, so it doesn't work.
```

Original issue for #5953: http://code.google.com/p/sympy/issues/detail?id=2854
Original author: https://code.google.com/u/asmeurer@gmail.com/

