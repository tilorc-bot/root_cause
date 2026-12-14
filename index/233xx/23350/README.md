# 23350: Incorrect nonlinsolve

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23350](https://github.com/sympy/sympy/issues/23350) |
| **State** | open |
| **Labels** | `solvers.nonlinsolve` |
| **Opened** | 2022-04-11 |
| **Updated** | 2022-04-14 |

## Body

`nonlinsolve([(2-h)**2/a**2+(8-k)**2/b**2-1,(4-h)**2/a**2+(11-k)**2/b**2-1,(8-h)**2/a**2+(14-k)**2/b**2-1,(16-h)**2/a**2+(17-k)**2/b**2-1],a,b,h,k)` returns `{(a, b, h, 11/2), (-2*sqrt(b**2), b, 27, 11/2)}`

But wolframalpha gives 4 solutions: https://www.wolframalpha.com/input?i=%282-h%29%5E2%2Fa%5E2%2B%288-k%29%5E2%2Fb%5E2%3D1%2C%284-h%29%5E2%2Fa%5E2%2B%2811-k%29%5E2%2Fb%5E2%3D1%2C%288-h%29%5E2%2Fa%5E2%2B%2814-k%29%5E2%2Fb%5E2%3D1%2C%2816-h%29%5E2%2Fa%5E2%2B%2817-k%29%5E2%2Fb%5E2%3D1
