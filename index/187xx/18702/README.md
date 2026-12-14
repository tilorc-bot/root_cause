# 18702: solveset with quartic equation is slow and gives complicated results

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#18702](https://github.com/sympy/sympy/issues/18702) |
| **State** | open |
| **Labels** | `solvers.solveset` |
| **Opened** | 2020-02-21 |
| **Updated** | 2020-02-22 |

## Body

On sympy live:
```
>>> solveset(x**4 -6*x**3 - 13*x**2 + 12*x - 4, x)
Error: Operation timed out.
```
On sympy locally:
```
>>> solveset(x**4 -6*x**3 - 13*x**2 + 12*x - 4, x)
...
...
```
Takes a long time to evaluate and produces long unexpected result.
Approximated roots of the equation(from wolframalpha):
`{-2.2914, 7.5250, 0.38318 + 0.29181*I, 0.38318 - 0.29181*I}`
