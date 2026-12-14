# 12887: Assumptions are ignored in Quantity()

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#12887](https://github.com/sympy/sympy/issues/12887) |
| **State** | open |
| **Labels** | `assumptions` |
| **Opened** | 2017-07-04 |
| **Updated** | 2019-03-06 |

## Body

Assumptions passed to `Quantity()`, e.g. `real=True` are not passed on to `Symbol()`. I believe this should be done in https://github.com/sympy/sympy/blob/master/sympy/physics/units/quantities.py#L30
