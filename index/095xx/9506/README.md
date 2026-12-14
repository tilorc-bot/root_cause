# 9506: The documentation for the mechanics linearizer needs to warn users about using Python floats for the op_point.

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#9506](https://github.com/sympy/sympy/issues/9506) |
| **State** | open |
| **Labels** | `physics.mechanics` |
| **Opened** | 2015-06-11 |
| **Updated** | 2015-06-11 |

## Body

If you pass in a dictionary of floats for the operating point in the linearizer you'll likely get udots left in your linear matrices that do not cancel out due to the floating point error. This needs to be a warning to the user that you should only substitute in SymPy types.

