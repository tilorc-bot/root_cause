# 7214: Move old assumptions from Basic to Expr

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#7214](https://github.com/sympy/sympy/issues/7214) |
| **State** | open |
| **Labels** | `assumptions`, `imported` |
| **Opened** | 2013-11-29 |
| **Updated** | 2019-04-15 |

## Body

Old assumptions are built on Basic but generally only used on Exprs.  This imbues all Basics with magical properties like `is_zero` and `is_positive`, even if those objects are Sets or Matrices for which these properties do not have meaning.

What needs to happen for Basic to no longer inherit from with_metaclass(ManagedProperties)?  Is there anything that would fundamentally break as a result of this decision?
