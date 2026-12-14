# 16599: problem with classify_ode

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16599](https://github.com/sympy/sympy/issues/16599) |
| **State** | open |
| **Labels** | `solvers.dsolve` |
| **Opened** | 2019-04-08 |
| **Updated** | 2019-04-12 |

## Body

I am trying to implement ODEs  of Bessel and Airys type and i got a problem when whole equation is divided or multiplied with some variable or constant then dsolve is unable to solve  it.
Other problem is ,When multiplication of 2 or more ode passed in dsolve it is not able to solve every time.

e.g

> 
> However if I divide the whole equation by `x` it fails:
> 
> ```julia
> In [46]: eq = f(x).diff(x, 2)/x - f(x)                                                                                                         
> 
> In [47]: eq                                                                                                                                    
> Out[47]: 
>           2      
>          d       
>         ───(f(x))
>           2      
>         dx       
> -f(x) + ─────────
>             x    
> 
> In [48]: dsolve(eq)                                                                                                                            
> ---------------------------------------------------------------------------
> NotImplementedError
> ```





```
But above equation is solvable.




_Originally posted by @RituRajSingh878 in https://github.com/sympy/sympy/pull/16581#issuecomment-480764498_
