# 23156: sympy.Sum() bug when summing up reciprocal of gamma

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23156](https://github.com/sympy/sympy/issues/23156) |
| **State** | open |
| **Labels** | `concrete` |
| **Opened** | 2022-02-24 |
| **Updated** | 2022-02-27 |

## Body


x=sympy.Symbol("x")
a=sympy.Symbol("a")
sympy.Sum(1/sympy.gamma(x),(x,0,0)).doit()
sympy.Sum(1/sympy.gamma(x),(x,0,a)).doit().subs({a:0})

These two lines give different results. The first one gives 0, while the second one gives e.
The first result is correct. 
