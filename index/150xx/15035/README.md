# 15035: integrate unnecessarily returns i in the solution

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#15035](https://github.com/sympy/sympy/issues/15035) |
| **State** | open |
| **Labels** | `integrals` |
| **Opened** | 2018-08-05 |
| **Updated** | 2019-02-01 |

## Body

`integrate` is returning `i` in the solution, even though it can be solved without it.
```
>>> var('I1 E1 x1')
(I1, E1, x1)
>>> den = E1*I1*(-x1 + 8)/4
>>> num = 80*SingularityFunction(x1, 0, 0) - 20*SingularityFunction(x1, 0, 1) + 20*SingularityFunction(x1, 4, 1)
>>> pprint(num/den)
  ⎛       0          1              1⎞
4⋅⎝80⋅<x₁>  - 20⋅<x₁>  + 20⋅<x₁ - 4> ⎠
──────────────────────────────────────
           E₁⋅I₁⋅(-x₁ + 8)      
>>> integrate(num/den, x1)
4*(80*(log(x1 - 8) - log(4) - I*pi)*SingularityFunction(x1, 4, 0) - 80*(log(x1 - 8) - log(8) - I*pi)*SingularityFunction(x1, 0, 0) + 20*(x1 + 8*log(x1 - 8) - 8*log(8) - 8*I*pi)*SingularityFunction(x1, 0, 0) - 20*(x1 + 8*log(x1 - 8) - 8*log(4) - 4 - 8*I*pi)*SingularityFunction(x1, 4, 0))/(E1*I1)   
>>> pprint(simplify(integrate(num/den, x1)))
   ⎛       0              0                     0                         0   
80⋅⎝x₁⋅<x₁>  - x₁⋅<x₁ - 4>  + 4⋅log(x₁ - 8)⋅<x₁>  - 4⋅log(x₁ - 8)⋅<x₁ - 4>  - 
──────────────────────────────────────────────────────────────────────────────


              0             0             0                    0              
12⋅log(2)⋅<x₁>  - 4⋅ⅈ⋅π⋅<x₁>  + 4⋅<x₁ - 4>  + 8⋅log(2)⋅<x₁ - 4>  + 4⋅ⅈ⋅π⋅<x₁ -
──────────────────────────────────────────────────────────────────────────────
E₁⋅I₁                                                                         

   0⎞
 4> ⎠
─────
```
