# 21153: simplify issue

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21153](https://github.com/sympy/sympy/issues/21153) |
| **State** | open |
| **Labels** | `simplify` |
| **Opened** | 2021-03-23 |
| **Updated** | 2021-06-04 |

## Body

`simplify` simplifies `60*(9/10)**t*log(9/10)` to `log((9/10)**(60*10**(-t)*3**(2*t)))`. I doubt that it is 'simpler'.
Is there any way to avoid such behavior?
