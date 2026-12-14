# 20508: chop=True fails

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20508](https://github.com/sympy/sympy/issues/20508) |
| **State** | open |
| **Labels** | `core.evalf` |
| **Opened** | 2020-11-29 |
| **Updated** | 2021-03-24 |

## Body

`expr = 1 - 2599402315578607351874130677842269755310839873959414220727158735539507017942892236476143063300198923013*exp(-72)/210009101445313243150422734555602162243374823147868865611347198486328125`

`expr.evalf(chop=True)` return `1`, while `expr.evalf()` returns `0.334063701698914`
