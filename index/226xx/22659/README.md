# 22659: Evaluating an integral from Bernoulli DE Solver adds a wrong result

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22659](https://github.com/sympy/sympy/issues/22659) |
| **State** | open |
| **Labels** | `integrals` |
| **Opened** | 2021-12-13 |
| **Updated** | 2021-12-14 |

## Body

Found in #22462 
The following integral is obtained by the Bernoulli Solver for the equation. Evalulating the integral gives adds a wrong result for `A=1`. There should be no solution for A=-1.
```python
In [1]: from sympy import *                                                     

In [2]: A,x = symbols('A x')                                                    

In [3]: f  = Function('f')                                                      

In [4]: de = A*(f(x)+f(x).diff(x))-f(x)-f(x).diff(x)-2                          

In [5]: expr = dsolve(de, hint='Bernoulli_Integral')                            

In [6]: pprint(expr)                                                            
       ⎛     ⌠             ⎞         
       ⎜     ⎮    ⌠        ⎟         
       ⎜     ⎮    ⎮ 1 dx   ⎟   ⌠     
       ⎜     ⎮    ⌡        ⎟  -⎮ 1 dx
       ⎜     ⎮ 2⋅ℯ         ⎟   ⌡     
f(x) = ⎜C₁ + ⎮ ───────── dx⎟⋅ℯ       
       ⎜     ⎮   A - 1     ⎟         
       ⎝     ⌡             ⎠         

In [7]: pprint(expr.doit())                                                     
       ⎛     ⎛⎧    x               ⎞⎞    
       ⎜     ⎜⎪ 2⋅ℯ                ⎟⎟    
       ⎜     ⎜⎪─────  for A - 1 ≠ 0⎟⎟    
       ⎜     ⎜⎪A - 1               ⎟⎟  -x
f(x) = ⎜C₁ + ⎜⎨                    ⎟⎟⋅ℯ  
       ⎜     ⎜⎪ 2⋅x                ⎟⎟    
       ⎜     ⎜⎪─────    otherwise  ⎟⎟    
       ⎜     ⎜⎪A - 1               ⎟⎟    
       ⎝     ⎝⎩                    ⎠⎠ 
```
