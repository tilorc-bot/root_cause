# 22051: Nonlinsolve incorrect result

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22051](https://github.com/sympy/sympy/issues/22051) |
| **State** | open |
| **Labels** | `solvers`, `solvers.nonlinsolve` |
| **Opened** | 2021-09-08 |
| **Updated** | 2021-09-13 |

## Body

`nonlinsolve([(x*y*(lamda + 30000*mu) + 6*ln(2*y))/x, lamda*x + 30000*mu*x + 6*ln(x)/y, x*y - 10, 30000*x*y - 1550], *[x, y, lamda, mu])` returns `FiniteSet((2*y, y, -30000*mu - 3*log(2*y)/y**2, mu))`, but should be `EmptySet`.
