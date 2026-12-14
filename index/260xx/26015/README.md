# 26015: solveset can't solve equation with mixed exponential and trigonometric/hyperbolic functions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#26015](https://github.com/sympy/sympy/issues/26015) |
| **State** | open |
| **Labels** | `solvers.solveset` |
| **Opened** | 2023-12-23 |
| **Updated** | 2024-01-25 |

## Body

```Python
In [6]: eq = exp(z) - 3*sinh(z)

In [7]: solve(eq)
Out[7]: 
⎡log(3)        log(3)⎤
⎢────── + ⅈ⋅π, ──────⎥
⎣  2             2   ⎦

In [8]: solveset(eq)
Out[8]: 
⎧  │         ⎛ z                ⎞⎫
⎨z │ z ∊ ℂ ∧ ⎝ℯ  - 3⋅sinh(z) = 0⎠⎬
⎩  │                             ⎭

In [9]: eq2 = exp(I*z) - 3*sin(z)

In [10]: solve(eq2)
Out[10]: 
⎡                                    ⎛       _________ ⎞⎤
⎢ⅈ⋅(log(13/3) - log(3 + 2⋅ⅈ))        ⎜-√39⋅╲╱ 3 + 2⋅ⅈ  ⎟⎥
⎢────────────────────────────, -ⅈ⋅log⎜─────────────────⎟⎥
⎣             2                      ⎝       13        ⎠⎦

In [11]: solveset(eq2)
Out[11]: 
⎧  │         ⎛ ⅈ⋅z               ⎞⎫
⎨z │ z ∊ ℂ ∧ ⎝ℯ    - 3⋅sin(z) = 0⎠⎬
⎩  │                              ⎭

```

