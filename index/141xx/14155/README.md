# 14155: Hard to find how the hypergeometric function is defined outside the unit disk

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14155](https://github.com/sympy/sympy/issues/14155) |
| **State** | open |
| **Labels** | `functions`, `integrals` |
| **Opened** | 2018-02-11 |
| **Updated** | 2019-02-26 |

## Body

I was looking at `integrate(1/sqrt(1 - x**3), (x, 0, 2))`
```
>>> pprint(integrate(1/sqrt(1 - x**3), (x, 0, 2)))
          ┌─  ⎛1/3, 1/2 │    2⋅ⅈ⋅π⎞
2⋅Γ(1/3)⋅ ├─  ⎜         │ 8⋅ℯ     ⎟
         2╵ 1 ⎝  4/3    │         ⎠
───────────────────────────────────
              3⋅Γ(4/3)             
```
The series cannot be used so I looked at hyper.py
I was unable to determine how the hypergeometric function is defined outside the unit disc, I wasn't even able to determine the domain

