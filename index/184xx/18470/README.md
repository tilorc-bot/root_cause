# 18470: nan**0 returns 1 instead of nan

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#18470](https://github.com/sympy/sympy/issues/18470) |
| **State** | open |
| **Labels** | `core` |
| **Opened** | 2020-01-26 |
| **Updated** | 2020-01-29 |

## Body

`((2*x + exp(5/x))**(x/2)).subs(x,0)` should be `NaN`, not `1`. The bug, possibly, comes from incorrect assumption, that everything raised to zero power is `1`. `NaN` raised to zero power is `NaN`.
