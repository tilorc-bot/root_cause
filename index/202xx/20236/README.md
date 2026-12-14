# 20236: Make a simplify function that uses ratsimpmodprime

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20236](https://github.com/sympy/sympy/issues/20236) |
| **State** | open |
| **Labels** | `simplify` |
| **Opened** | 2020-10-09 |
| **Updated** | 2020-12-18 |

## Body

The `ratsimpmodprime` function is very useful but is not easy to use. We could make a more user friendly wrapper that would find algebraic elements, identify their minimal polynomials and then use ratsimpmodprime for simplification.

Something like:
```
In [90]: d = diff ( (S(1)/2) *  ( sqrt (x**2+x+1) - x )   - (S(4)/2) * ln ( ( sqrt (x**2+x+1) - x )  +1) + (S(1)/2) * ln (2* ( sqrt (x**2+x+1) 
    ...: - x )  -1) + (S(3)/4) * (1/(2* ( sqrt (x**2+x+1) - x )  -1)) )                                                                        

In [91]: d                                                                                                                                     
Out[91]: 
                          ⎛    2⋅(x + 1/2)      ⎞         ⎛    x + 1/2        ⎞            2⋅(x + 1/2)                 
                        3⋅⎜- ─────────────── + 2⎟       2⋅⎜─────────────── - 1⎟          ─────────────── - 2           
                          ⎜     ____________    ⎟         ⎜   ____________    ⎟             ____________               
                          ⎜    ╱  2             ⎟         ⎜  ╱  2             ⎟            ╱  2                        
     x + 1/2              ⎝  ╲╱  x  + x + 1     ⎠         ⎝╲╱  x  + x + 1     ⎠          ╲╱  x  + x + 1               1
───────────────── + ───────────────────────────────── - ──────────────────────── + ──────────────────────────────── - ─
     ____________                                   2           ____________         ⎛            ____________    ⎞   2
    ╱  2              ⎛            ____________    ⎞           ╱  2                  ⎜           ╱  2             ⎟    
2⋅╲╱  x  + x + 1      ⎜           ╱  2             ⎟    -x + ╲╱  x  + x + 1  + 1   2⋅⎝-2⋅x + 2⋅╲╱  x  + x + 1  - 1⎠    
                    4⋅⎝-2⋅x + 2⋅╲╱  x  + x + 1  - 1⎠                                                                   

In [92]: f = sqrt(x**2 + x + 1)                                                                                                                

In [93]: f                                                                                                                                     
Out[93]: 
   ____________
  ╱  2         
╲╱  x  + x + 1 

In [94]: d.subs(f, y)                                                                                                                          
Out[94]: 
      2⋅(x + 1/2)      ⎛     x + 1/2⎞     ⎛    2⋅(x + 1/2)⎞              
 -2 + ───────────    2⋅⎜-1 + ───────⎟   3⋅⎜2 - ───────────⎟              
           y           ⎝        y   ⎠     ⎝         y     ⎠   1   x + 1/2
────────────────── - ──────────────── + ─────────────────── - ─ + ───────
2⋅(-2⋅x + 2⋅y - 1)      -x + y + 1                        2   2     2⋅y  
                                        4⋅(-2⋅x + 2⋅y - 1)               

In [95]: ratsimpmodprime(d.subs(f, y), [minpoly(f, y)]).subs(y, f)                                                                             
Out[95]: 
   ____________    
  ╱  2             
╲╱  x  + x + 1  - 1
───────────────────
         x    
```
This came up in a SO question:
https://stackoverflow.com/questions/64286579/sympy-differentiate-a-somewhat-twisted-function/64287390#64287390
