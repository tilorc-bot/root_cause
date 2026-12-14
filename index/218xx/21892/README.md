# 21892: is_real None instead of False

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21892](https://github.com/sympy/sympy/issues/21892) |
| **State** | open |
| **Labels** | `assumptions` |
| **Opened** | 2021-08-18 |
| **Updated** | 2021-08-19 |

## Body

`(-2**(4/5)/8 + 2**(4/5)*sqrt(5)/8 + 2**(3/10)*sqrt(-5 + sqrt(5))/8 + 2**(3/10)*sqrt(5)*sqrt(-5 + sqrt(5))/8).is_real` return None, but it is not real.
