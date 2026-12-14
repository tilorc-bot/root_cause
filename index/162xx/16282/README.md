# 16282: dsolve 1st_exact gives incorrect answers

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16282](https://github.com/sympy/sympy/issues/16282) |
| **State** | open |
| **Labels** | `solvers.dsolve` |
| **Opened** | 2019-03-16 |
| **Updated** | 2021-01-27 |

## Body

These come from 1st_exact:
```
In [1]: dsolve(Eq(f(x).diff(x),(cos(x+f(x))+cos(x-f(x)))),f(x))                                                                                               
Out[1]: 
⎡             ⎛  ⎛        ⅈ⋅x                -ⅈ⋅x              ⅈ⋅x      -ⅈ⋅x⎞⎞               ⎛  ⎛        ⅈ⋅x                -ⅈ⋅x              ⅈ⋅x      -ⅈ⋅x⎞
⎢             ⎜  ⎜   2⋅ⅈ⋅ℯ       2⋅C₁ + 2⋅ⅈ⋅ℯ          C₁ + ⅈ⋅ℯ    + ⅈ⋅ℯ    ⎟⎟               ⎜  ⎜   2⋅ⅈ⋅ℯ       2⋅C₁ + 2⋅ⅈ⋅ℯ          C₁ + ⅈ⋅ℯ    + ⅈ⋅ℯ    ⎟
⎢             ⎜ⅈ⋅⎝- ℯ         - ℯ                 + 2⋅ℯ                     ⎠⎟               ⎜ⅈ⋅⎝- ℯ         - ℯ                 - 2⋅ℯ                     ⎠
⎢f(x) = -ⅈ⋅log⎜──────────────────────────────────────────────────────────────⎟, f(x) = -ⅈ⋅log⎜──────────────────────────────────────────────────────────────
⎢             ⎜                      ⅈ⋅x                -ⅈ⋅x                 ⎟               ⎜                      ⅈ⋅x                -ⅈ⋅x                 
⎢             ⎜                 2⋅ⅈ⋅ℯ       2⋅C₁ + 2⋅ⅈ⋅ℯ                     ⎟               ⎜                 2⋅ⅈ⋅ℯ       2⋅C₁ + 2⋅ⅈ⋅ℯ                     
⎣             ⎝                ℯ         - ℯ                                 ⎠               ⎝                ℯ         - ℯ                                 

⎞⎤
⎟⎥
⎟⎥
⎟⎥
⎟⎥
⎟⎥
⎠⎦

In [2]: dsolve(Eq(f(x).diff(x),exp(x+f(x))*(cos(x+f(x))+cos(x-f(x)))),f(x))                                                                                   
Out[2]: 
⎡                       ⎛  -ⅈ⋅x⎞               ⎛  ⅈ⋅x⎞⎤
⎣f(x) = π, f(x) = -ⅈ⋅log⎝-ℯ    ⎠, f(x) = -ⅈ⋅log⎝-ℯ   ⎠⎦
```
In the first case the new solution you showed with this patch seems better. In the second the current behaviour gives an explicit form although I don't think it is correct.

Apparently the current solutions are coming from 1st_exact:
```
In [11]: classify_ode(eq)                                                                                                                                     
Out[11]: ('1st_exact', '1st_power_series', 'lie_group', '1st_exact_Integral')
```

_Originally posted by @oscarbenjamin in https://github.com/sympy/sympy/pull/16279#issuecomment-473595093_
