# 17765: Deprecate methods wrongly associated to Quantity instead of UnitSystem

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17765](https://github.com/sympy/sympy/issues/17765) |
| **State** | open |
| **Labels** | `physics.units` |
| **Opened** | 2019-10-20 |
| **Updated** | 2019-10-22 |

## Body

Some methods in the units module are implemented in the Quantity class while they should be implemented in the UnitSystem class.

Some methods have been already deprecated, see:
https://github.com/sympy/sympy/issues/17765
