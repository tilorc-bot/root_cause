# 18319: Sum of floats

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#18319](https://github.com/sympy/sympy/issues/18319) |
| **State** | open |
| **Labels** | `Could Close`, `floats` |
| **Opened** | 2020-01-13 |
| **Updated** | 2020-01-17 |

## Body

I have 5 expressions. After running `evalf(precision=15)` oh each expression I got the following list: `a=[0.25, 0.444444444444444, 0.4, 0.363636363636364, 0.166666666666667]`.
`sum(a)` gives 1.62318497474747 instead of 1.624747474747475

How to fix it?
