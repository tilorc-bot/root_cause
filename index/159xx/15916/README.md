# 15916: Dsolve shouldn't return series solutions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#15916](https://github.com/sympy/sympy/issues/15916) |
| **State** | open |
| **Labels** | `solvers.dsolve` |
| **Opened** | 2019-02-04 |
| **Updated** | 2019-03-06 |

## Body

For most ODE inputs `dsolve` returns an exact solution or raises NotImpementedError. Occasionally though it returns a series solution e.g.:
```julia
In [32]: dsolve(f(x).diff(x) + sin(x*f(x)**2))                                                                                                 
Out[32]: 
              2  2     3  4 ⎛  3    ⎞        
            C₁ ⋅x    C₁ ⋅x ⋅⎝C₁  + 6⎠    ⎛ 6⎞
f(x) = C₁ - ────── + ──────────────── + O⎝x ⎠
              2             24               
```
Speaking just for myself I never want this solution when calling `dsolve`. It takes a long time to compute these solutions and there isn't any way of knowing in advance that this will happen.

I think it would be better if obtaining power series solutions was handled by a separate API.
