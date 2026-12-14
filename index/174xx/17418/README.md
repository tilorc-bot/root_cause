# 17418: Issues with solve and conditionally existent solutions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17418](https://github.com/sympy/sympy/issues/17418) |
| **State** | open |
| **Labels** | `Wrong Result`, `solvers`, `solvers.solve` |
| **Opened** | 2019-08-14 |
| **Updated** | 2020-05-07 |

## Body

I've tracked this down to a bug in solve:
```julia
In [4]: eq = sqrt(z-x)+sqrt(y-x)                                                                                                  

In [5]: solve(eq, z)                                                                                                              
Out[5]: [y]

In [6]: eq.subs(z, y)                                                                                                             
Out[6]: 
    ________
2⋅╲╱ -x + y 
```
I don't think we should fix that here. Can you open a new issue for that?

_Originally posted by @oscarbenjamin in https://github.com/sympy/sympy/pull/17338#issuecomment-521361118_
