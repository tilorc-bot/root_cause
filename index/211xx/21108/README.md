# 21108: Equations having redundant non zero variables are not simplified

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21108](https://github.com/sympy/sympy/issues/21108) |
| **State** | open |
| **Labels** | `simplify` |
| **Opened** | 2021-03-17 |
| **Updated** | 2024-06-10 |

## Body

`import sympy as sp
sp.var('a b c',nonzero=True)
eq = sp.Eq(a*b-a*c,0)
print(eq)
print(eq.simplify())`

output : 
Eq(a*b - a*c, 0)
Eq(a*(b - c), 0)
