# 28033: Incorrect result when calculating a definite integral as the limit of a Rieman sum

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#28033](https://github.com/sympy/sympy/issues/28033) |
| **State** | open |
| **Labels** | `functions.elementary.piecewise`, `limits` |
| **Opened** | 2025-05-04 |
| **Updated** | 2025-05-04 |

## Body

Hello,
I attempted to use sympy to get the definite integral of `exp(x)` from 1 to 3, not by using the `integrate` function directly but by getting the limit of the Rieman sum that the integral is equivalent to, that is
`limit(2/n*summation(exp(1+(2*i)/n),(i,1,n)),n,'oo')`
however the result is `2*E` instead of `exp(3)-E` as would be expected.
