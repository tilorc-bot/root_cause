# 7828: Summation does not reduce piecewise function

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#7828](https://github.com/sympy/sympy/issues/7828) |
| **State** | open |
| **Labels** | `assumptions`, `concrete` |
| **Opened** | 2014-08-05 |
| **Updated** | 2018-09-01 |

## Body

When I compute
`summation(integrate(sin(n*x), x), (n, 1, N))`
SymPy returns
`Sum(Piecewise((0, n == 0), (-cos(n*x)/n, True)), (n, 1, N))`
but the summation already says that `n` is greater than 0.

