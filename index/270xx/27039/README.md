# 27039: Unstable integration

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#27039](https://github.com/sympy/sympy/issues/27039) |
| **State** | open |
| **Labels** | `domainmatrix`, `floats`, `integrals.heurisch`, `solvers.linsolve` |
| **Opened** | 2024-09-06 |
| **Updated** | 2024-09-06 |

## Body

While trying to solve a rather innocent-looking integral, the integrate function serves up different results on consecutive runs.

`
from sympy import *
init_printing()
print(__version__)         #1.12

x = symbols("x")
f = sqrt(1 + (0.3*x + 2.7)**2)

print(integrate(f, (x, 1, 4)))
`

Running that code yields different results for the value of the integral on consecutive runs. The correct result seems to be 10.77 but I sometimes get 1.7e+15 or -2.3e-19. I would prefer an error or a warning that something went wrong.
