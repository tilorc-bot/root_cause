# 25088: better abstraction of polygenic functions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25088](https://github.com/sympy/sympy/issues/25088) |
| **State** | open |
| **Labels** | `external` |
| **Opened** | 2023-04-25 |
| **Updated** | 2023-04-26 |

## Body

In the comment [here](https://github.com/sympy/sympy/pull/25085#issuecomment-1520463673) the rational for moving things like special forms of numeric function (like `lcm`) is given. It seems like we should not put these in a specific subdirectory that requires one to know too much about the origin of the function. So instead of `external.gmpy.lcm` would it make sense to have `external.int` for functions that operate in the integer field? Or something like that. Then the best option for a function, given the external libraries available, would be returned when doing `from external.int import lcm`.
