# 16730: trigsimp not works with atanh

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16730](https://github.com/sympy/sympy/issues/16730) |
| **State** | open |
| **Labels** | `simplify` |
| **Opened** | 2019-04-26 |
| **Updated** | 2019-04-28 |

## Body

I have two expressions:
`expr1 = log(3 / 2)`
and 
`expr2 = 2 * atanh(2) - 2 * atanh(3)`
I tried
`simplify(trigsimp(expr1 - expr2))`
`simplify(exptrigsimp(expr1 - expr2))`
`>>> 0.405465108108164 + 2*atanh(3) - 2*atanh(2)`
and too much other simplification functions with props. How can I get 0 in this case?
