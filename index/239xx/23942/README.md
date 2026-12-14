# 23942: Series expansion of integral left with dummy variable

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23942](https://github.com/sympy/sympy/issues/23942) |
| **State** | open |
| **Labels** | `integrals`, `series` |
| **Opened** | 2022-08-18 |
| **Updated** | 2023-10-29 |

## Body

For some reason the series expansion of the integral below ends up replacing x with a dummy variable. Probably `as_dummy` is used somewhere:
```python
In [32]: a, x, z = symbols('a, x, z')

In [33]: I = Integral(1/sqrt(a*(1 + x)**3 + (1 + x)**2), (x, 0, z))

In [34]: I
Out[34]: 
z                              
⌠                              
⎮             1                
⎮ ────────────────────────── dx
⎮    _______________________   
⎮   ╱          3          2    
⎮ ╲╱  a⋅(x + 1)  + (x + 1)     
⌡                              
0                              

In [35]: I.series(a, 1, n=1)
Out[35]: 
z                                                    
⌠                                                    
⎮              1                                     
⎮ ─────────────────────────── d(_0) + O(a - 1; a → 1)
⎮    ________________________                        
⎮   ╱   3       2                                    
⎮ ╲╱  _0  + 4⋅_0  + 5⋅_0 + 2                         
⌡                                                    
0 

In [37]: I.as_dummy()
Out[37]: 
z                                   
⌠                                   
⎮              1                    
⎮ ──────────────────────────── d(_0)
⎮    _________________________      
⎮   ╱           3           2       
⎮ ╲╱  a⋅(_0 + 1)  + (_0 + 1)        
⌡                                   
0 
```
