# 23007: Nonlinsolve hangs or takes too much time

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23007](https://github.com/sympy/sympy/issues/23007) |
| **State** | open |
| **Labels** | `Performance`, `solvers.nonlinsolve` |
| **Opened** | 2022-02-03 |
| **Updated** | 2022-02-04 |

## Body

`nonlinsolve([sin(2*pi/7) - y - (-x + cos(2*pi/7))**2/(4*z - 4*y), sin(3*pi/7) - y -(-x - cos(3*pi/7))**2/(4*z - 4*y), -sin(pi/7) - y - (-x - cos(pi/7))**2/(4*z - 4*y)], x,y,z)`
