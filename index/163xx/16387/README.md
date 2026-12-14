# 16387: dsolve unable to solve differential equation

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16387](https://github.com/sympy/sympy/issues/16387) |
| **State** | open |
| **Labels** | `solvers.dsolve` |
| **Opened** | 2019-03-22 |
| **Updated** | 2019-08-06 |

## Body

```

In [17]: str(eq)                                                                      
Out[17]: 'Eq(x**7*Derivative(f(x), x) + 5*x**3*f(x)**2 - (2*x**2 + 2)*f(x)**3, 0)'

In [13]: eq                                                                     
Out[13]: 
 7 d             3  2      ⎛   2    ⎞  3       
x ⋅──(f(x)) + 5⋅x ⋅f (x) - ⎝2⋅x  + 2⎠⋅f (x) = 0
   dx                                          

In [14]: classify_ode(eq)                                                       
Out[14]: ('lie_group',)
```
ode is classified as 'lie_group' but dsolve is not able to solve. It is going into a infinte loop in the line-https://github.com/sympy/sympy/blob/d3c1050bae5b6caeeacd03efbe25d3a57ff371a3/sympy/solvers/ode.py#L5826

from there I find that this partial differential equation is hanging-
```
In [15]: rpde                                                         
Out[15]: 
   7 ∂                                                 
  x ⋅──(f(x, y))   ⎛           2  3      3⎞            
     ∂x            ⎜ 3  2   2⋅x ⋅y    2⋅y ⎟ ∂          
- ────────────── + ⎜x ⋅y  - ─────── - ────⎟⋅──(f(x, y)) 
        5          ⎝           5       5  ⎠ ∂y         

In [16]: classify_pde(rpde)                                                     
Out[16]: ('1st_linear_variable_coeff',)
In [8]: pdsolve(rpde)
stuck


```
 I don't know much about pde so if you can help.

