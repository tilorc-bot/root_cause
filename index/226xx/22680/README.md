# 22680: Strange autoevaluation

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22680](https://github.com/sympy/sympy/issues/22680) |
| **State** | open |
| **Labels** | `functions` |
| **Opened** | 2021-12-16 |
| **Updated** | 2021-12-16 |

## Body

`x=Symbol('x', real=True)`
`expr = log( abs (x*exp( sqrt (x)+272)))`
expr is completely rewritten as `log(exp(cos(atan2(0, x)/2)*sqrt(Abs(x)) + 272)*Abs(x))`.

Why is that and how to avoid it?

