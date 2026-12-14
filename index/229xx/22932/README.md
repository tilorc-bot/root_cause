# 22932: Nonlinsolve takes much time or hangs

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22932](https://github.com/sympy/sympy/issues/22932) |
| **State** | open |
| **Labels** | `polys` |
| **Opened** | 2022-01-26 |
| **Updated** | 2022-01-27 |

## Body

`nonlinsolve([x**2*y**2 - 150*x**2*y - (2*x**2*y - 225*x**2 + 6750000)**2/360000, x**2*(y - 88)**2 - 5625*x**2 - (2*x**2*y - 225*x**2 + 10125000)**2/360000], x, y)` takes time, but not much.
`nonlinsolve([x**2*y**2 - 150*x**2*y - (2*x**2*y - 225*x**2 + 6750000)**2/360000, x**2*(y - 88)**2 - 5625*x**2 - (2*x**2*y - 225*x**2 + 10125000)**2/360000], y, x)` - I didn't wait for the end of the calculations.
