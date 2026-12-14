# 4033: Lambdify with Matrix and python math

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#4033](https://github.com/sympy/sympy/issues/4033) |
| **State** | open |
| **Labels** | `Bug`, `Needs Decision`, `imported`, `matrices`, `utilities.lambdify` |
| **Opened** | 2008-07-13 |
| **Updated** | 2026-10-25 |

## Body

bc.. Hello,
I think we should fix this:

In [1]: M = Matrix([[1,2,3],[x,y**2,z**3],[4,5,6]])

In [2]: lmat = lambdify((x,y,z),M,'math')
## In [3]: lmat(1,2,3)

NameError: global name 'Matrix' is not defined

lamat should return a list as this:

Out [3]: [[1,2,3],[1,4,27],[4,5,6]]

p. Original issue for "#4033":https://github.com/sympy/sympy/issues/4033: "http://code.google.com/p/sympy/issues/detail?id=934":http://code.google.com/p/sympy/issues/detail?id=934

p. Original author: "https://code.google.com/u/goriccardo@gmail.com/":https://code.google.com/u/goriccardo@gmail.com/

