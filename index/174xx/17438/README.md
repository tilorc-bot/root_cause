# 17438: piecewise_fold removes singularity

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17438](https://github.com/sympy/sympy/issues/17438) |
| **State** | open |
| **Labels** | `functions.elementary.piecewise`, `simplify`, `solvers.solve` |
| **Opened** | 2019-08-17 |
| **Updated** | 2019-08-19 |

## Body

Using piecewise_fold can remove singularities from an expression. Consider:
```julia
In [1]: x = Symbol('x', real=True)                                                                                                

In [2]: e = abs(x)/x                                                                                                              

In [3]: e                                                                                                                         
Out[3]: 
│x│
───
 x 

In [4]: e.subs(x, 0)                                                                                                              
Out[4]: nan
```
If we now rewrite that as Piecewise we get a new expression but still have the singularity:
```julia
In [5]: erw = e.rewrite(Piecewise)                                                                                                

In [6]: erw                                                                                                                       
Out[6]: 
⎧x   for x ≥ 0
⎨             
⎩-x  otherwise
──────────────
      x       

In [7]: erw.subs(x, 0)                                                                                                            
Out[7]: nan
```
But when we piecewise_fold that we lose it:
```julia
In [8]: epf = piecewise_fold(erw)                                                                                                 

In [9]: epf                                                                                                                       
Out[9]: 
⎧1   for x ≥ 0
⎨             
⎩-1  otherwise

In [10]: epf.subs(x, 0)                                                                                                           
Out[10]: 1
```
I think that `piecewise_fold` needs some special handling for division to understand division by zero.

This leads to the following bug in solve:
```julia
In [11]: eq = (x**2 - 1 + abs(x)/x)                                                                                               

In [12]: eq                                                                                                                       
Out[12]: 
 2       │x│
x  - 1 + ───
          x 

In [13]: solve(eq, x)                                                                                                             
Out[13]: [0, -√2]

In [14]: eq.subs(x, 0)                                                                                                            
Out[14]: nan

In [15]: checksol(eq, x, 0)                                                                                                       
Out[15]: False
```
