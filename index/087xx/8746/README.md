# 8746: summation over poles of rational functions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#8746](https://github.com/sympy/sympy/issues/8746) |
| **State** | open |
| **Labels** | `Bug`, `concrete` |
| **Opened** | 2015-01-05 |
| **Updated** | 2015-01-23 |

## Body

summation( 1 / (k \* (k + 1)), (k, -3, n) )  returns -(n + 4)/(3*(n + 1)) whereas it should return nothing as Wolframalpha and Maxima.

