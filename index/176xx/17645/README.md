# 17645: Derivative of assoc_laguerre incorrect for symbolic order

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17645](https://github.com/sympy/sympy/issues/17645) |
| **State** | open |
| **Labels** | `functions` |
| **Opened** | 2019-09-24 |
| **Updated** | 2019-09-24 |

## Body

This comes from stackoverflow:
https://stackoverflow.com/questions/58074313/how-to-obtain-second-derivative-of-generalized-laguerre-polynomials-with-sympy

The associated Laguerre polynomial will have a zero derivative if differentiated enough times:
```julia
In [27]: assoc_laguerre(1, 1, x)                                                                                                               
Out[27]: 2 - x

In [28]: assoc_laguerre(1, 1, x).diff(x, 2)                                                                                                    
Out[28]: 0
```
This isn't reflected when the order is symbolic though:
```julia
In [29]: assoc_laguerre(n, 1, x)                                                                                                               
Out[29]: assoc_laguerre(n, 1, x)

In [30]: assoc_laguerre(n, 1, x).diff(x, 2)                                                                                                    
Out[30]: assoc_laguerre(n - 2, 3, x)

In [31]: assoc_laguerre(n, 1, x).diff(x, 2).subs(n, 1)                                                                                         
---------------------------------------------------------------------------
ValueError 

In [32]: assoc_laguerre(n, 1, x).subs(n, 1).diff(x, 2)                                                                                         
Out[32]: 0
```
The error comes from:
```julia
In [33]: assoc_laguerre(-1, 3, x)                                                                                                              
---------------------------------------------------------------------------
ValueError: The index n must be nonnegative integer (got -1)
```
I don't know whether it makes sense to define this as a Laguerre function or if the derivative should just be returned as a Piecewise like:
```julia
In [35]: Piecewise((assoc_laguerre(n - 2, 3, x), n >= 2), (0, True))                                                                           
Out[35]: 
⎧assoc_laguerre(n - 2, 3, x)  for n ≥ 2
⎨                                      
⎩             0               otherwise
```
