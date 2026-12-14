# 17590: Add a dsubs function for performing substitutions in derivatives and differential equations

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17590](https://github.com/sympy/sympy/issues/17590) |
| **State** | open |
| **Labels** | `calculus`, `solvers.dsolve` |
| **Opened** | 2019-09-08 |
| **Updated** | 2021-02-18 |

## Body

See e.g. https://stackoverflow.com/questions/57840957/differential-equation-change-of-variables-with-sympy

There should be a function say `dsubs` that you can call like:
```
eq = dsubs(eq, (f(x), g(y)), (x, exp(y)))
```
to transform a differential equation in terms of `f(x)` into one in terms of `g(y)` where `x=exp(y)`.

Normal subs doesn't work with derivatives:
```julia
In [12]: eq = Derivative(f(x), x) - f(x)                                                                                          

In [13]: eq                                                                                                                       
Out[13]: 
        d       
-f(x) + ──(f(x))
        dx      

In [14]: eq.subs(x, exp(y))                                                                                                       
Out[14]: 
   ⎛ y⎞   ⎛d       ⎞│    
- f⎝ℯ ⎠ + ⎜──(f(x))⎟│   y
          ⎝dx      ⎠│x=ℯ 

In [15]: eq.subs(x, exp(y)).doit()                                                                                                
Out[15]: 
   ⎛ y⎞   ⎛d       ⎞│    
- f⎝ℯ ⎠ + ⎜──(f(x))⎟│   y
          ⎝dx      ⎠│x=ℯ 
```
