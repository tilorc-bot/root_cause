# 19481: Indicator function

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19481](https://github.com/sympy/sympy/issues/19481) |
| **State** | open |
| **Labels** | `sets` |
| **Opened** | 2020-06-03 |
| **Updated** | 2026-01-28 |

## Body

Since SymPy tries to keep numeric expression and set types distinct, it would be useful to have an indicator function object to represent 1_A(x) = {1 if x is in A, 0 if x is not in A (see https://en.wikipedia.org/wiki/Indicator_function).

It would also be useful to have a similar concept for booleans, as a shorthand for `Piecewise((1, boolean), (0, True))`. I don't know if we should reuse the same function or if there is a better name for this for booleans. 
