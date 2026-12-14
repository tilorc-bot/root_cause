# 17657: Convert integral piecewise to piecewise integral

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17657](https://github.com/sympy/sympy/issues/17657) |
| **State** | open |
| **Labels** | `functions.elementary.piecewise`, `integrals` |
| **Opened** | 2019-09-26 |
| **Updated** | 2019-09-28 |

## Body

When input the following expression

```python3
In [1]: integrate(S('sigma*2*pi*x*h/(4*pi*epsilon_0*(x**2+h**2)**(3/2))'),(x,0,'r'))                                                                                                                                                         
Out[1]: 
⎧ 0                                                                   
⎪ ⌠                                                                   
⎪ ⎮ ⎧                               _____          _____              
⎪ ⎮ ⎪                              ╱   2          ╱   2               
⎪ ⎮ ⎪       nan         for h = -╲╱  -x   ∨ h = ╲╱  -x                
⎪ ⎮ ⎪                                                                 
⎪-⎮ ⎨      h⋅σ⋅x                                         dx  for r < 0
⎪ ⎮ ⎪─────────────────             otherwise                          
⎪ ⎮ ⎪              3/2                                                
⎪ ⎮ ⎪     ⎛ 2    2⎞                                                   
⎪ ⎮ ⎩2⋅ε₀⋅⎝h  + x ⎠                                                   
⎪ ⌡                                                                   
⎪ r                                                                   
⎨                                                                     
⎪r                                                                    
⎪⌠                                                                    
⎪⎮ ⎧                               _____          _____               
⎪⎮ ⎪                              ╱   2          ╱   2                
⎪⎮ ⎪       nan         for h = -╲╱  -x   ∨ h = ╲╱  -x                 
⎪⎮ ⎪                                                                  
⎪⎮ ⎨      h⋅σ⋅x                                         dx   otherwise
⎪⎮ ⎪─────────────────             otherwise                           
⎪⎮ ⎪              3/2                                                 
⎪⎮ ⎪     ⎛ 2    2⎞                                                    
⎪⎮ ⎩2⋅ε₀⋅⎝h  + x ⎠                                                    
⎪⌡                                                                    
⎩0                     
```

The piecewise function is inside integral.

Is it possible to move piecewise out and simplify integral expression.
