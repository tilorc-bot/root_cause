# 19191: Should expand pull constants out of integrals

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19191](https://github.com/sympy/sympy/issues/19191) |
| **State** | open |
| **Labels** | `core`, `simplify` |
| **Opened** | 2020-04-25 |
| **Updated** | 2026-10-22 |

## Body

Inspired by https://github.com/sympy/sympy/pull/19185#issuecomment-619359268

This expression can be simplified using `expand` and `factor_terms`:
```julia
In [2]: b = Symbol('b')                                                                                                           

In [3]: expr = (b*g(t) + f(t))*Integral(g(t), t) - f(t)*Integral(g(t), t) + g(t)*Integral(-(b*g(t) + f(t)), t) + g(t)*Integral(f(t), t)        

In [4]: expr                                                                                                                                   
Out[4]: 
                ⌠                ⌠                ⌠                            ⌠        
(b⋅g(t) + f(t))⋅⎮ g(t) dt - f(t)⋅⎮ g(t) dt + g(t)⋅⎮ (-b⋅g(t) - f(t)) dt + g(t)⋅⎮ f(t) dt
                ⌡                ⌡                ⌡                            ⌡        

In [5]: expand(expr)                                                                                                                           
Out[5]: 
       ⌠                ⌠                   ⌠                 ⌠        
b⋅g(t)⋅⎮ g(t) dt + g(t)⋅⎮ -b⋅g(t) dt + g(t)⋅⎮ -f(t) dt + g(t)⋅⎮ f(t) dt
       ⌡                ⌡                   ⌡                 ⌡        

In [6]: factor_terms(expand(expr))                                                                                                             
Out[6]: 0
```
That's fine but I wonder if it makes sense for pulling the constants out of an Integral to be something that happens automatically as part of `expand`. It would seem to be in keeping with the general idea of expand that it converts everything to a canonicalised Add of Muls.
