# 21330: Deprecation - check_arguments

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21330](https://github.com/sympy/sympy/issues/21330) |
| **State** | open |
| **Labels** | `Deprecation Removal` |
| **Opened** | 2021-04-15 |
| **Updated** | 2021-04-17 |

## Body

The `check_arguments` function (defined in `sympy.plotting.plot`) returns a list of tuples of the form `(expr, range)`. The function is called by every plot functions (`plot`, `plot_parametric`, `plot3d_parametric_line`, `plot3d`, `plot3d_parametric_surface`, `plot_contour`) in order to create the correct arguments for the Series classes.

Also:
* the naming convention for `check_arguments` is such that it could be used by any user in their library code.
* however, the function is undocumented (except for its docstring).
* looking at the code base, the function is only used inside the `sympy.plotting.plot` module.

In order to improve the custom labeling of the plotting module (issue #21300 ), the `check_arguments` function should be modified to return tuples of the form `(expr, range, label)`. This would break back-compatibility.

To solve this issue, a new `_check_argument` function has been introduced in PR #21302 . The naming convention is such that it should be considered _private_ in a pythonic sense. The old `check_arguments` has been marked for deprecation.



