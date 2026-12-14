# 17058: integrate((atan(4*x)-atan(2*x))/x, (x, 0, oo)) is returned unevaluated

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17058](https://github.com/sympy/sympy/issues/17058) |
| **State** | open |
| **Labels** | `integrals` |
| **Opened** | 2019-06-20 |
| **Updated** | 2019-06-20 |

## Body

From #14078:

`integrate((atan(4*x)-atan(2*x))/x, (x, 0, oo))` is returned unevaluated, its value is `pi*log(2)/2`
