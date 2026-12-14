# 23688: Limits of RootSums are not implemented

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23688](https://github.com/sympy/sympy/issues/23688) |
| **State** | open |
| **Labels** | `integrals`, `polys`, `series` |
| **Opened** | 2022-06-26 |
| **Updated** | 2022-06-26 |

## Body

It isn't possible to take limits involving rootsums although clearly it can be well defined in some cases:
```python
In [81]: r = RootSum(x**2 + 1, Lambda(x, x*log(x + y)))

In [90]: r
Out[90]: 
       ⎛ 2                      ⎞
RootSum⎝x  + 1, x ↦ x⋅log(x + y)⎠

In [82]: r.doit()
Out[82]: -ⅈ⋅log(y - ⅈ) + ⅈ⋅log(y + ⅈ)

In [83]: r.doit().limit(y, oo)
Out[83]: 0

In [84]: r.limit(y, oo)
---------------------------------------------------------------------------
NotImplementedError: 
The _eval_nseries method should be added to <class
'sympy.polys.rootoftools.RootSum'> to give terms up to O(x**n) at x=0
from the positive direction so it is available when nseries calls it. 
```
I believe this is the cause of failing to compute this definite inrtegral:
```python
In [91]: phi, w = symbols('phi, w')

In [92]: i = 4 * sin(2*phi) / ( (w - 1/w)**2 + 4*sin(phi)**2 )

In [93]: i
Out[93]: 
     4⋅sin(2⋅φ)     
────────────────────
       2            
⎛    1⎞         2   
⎜w - ─⎟  + 4⋅sin (φ)
⎝    w⎠             

In [94]: i.integrate(w)
Out[94]: 
                  ⎛ 4 ⎛        8              6              4   ⎞    2 ⎛       6             4    
4⋅sin(2⋅φ)⋅RootSum⎝t ⋅⎝4096⋅sin (φ) - 8192⋅sin (φ) + 4096⋅sin (φ)⎠ + t ⋅⎝256⋅sin (φ) - 384⋅sin (φ) 

         2   ⎞               ⎛       3    4           3    2             2             ⎞⎞
+ 128⋅sin (φ)⎠ + 1, t ↦ t⋅log⎝- 256⋅t ⋅sin (φ) + 256⋅t ⋅sin (φ) - 8⋅t⋅sin (φ) + 4⋅t + w⎠⎠

In [95]: i.integrate((w, -oo, oo))
Out[95]: 
           ∞                                 
           ⌠                                 
           ⎮                2                
           ⎮               w                 
4⋅sin(2⋅φ)⋅⎮  ──────────────────────────── dw
           ⎮   4      2    2         2       
           ⎮  w  + 4⋅w ⋅sin (φ) - 2⋅w  + 1   
           ⌡                                 
           -∞  
```
I'm not sure how exactly a limit of a RootSum expression could be computed though...
