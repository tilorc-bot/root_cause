# 15677: Continuousness of B splines

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#15677](https://github.com/sympy/sympy/issues/15677) |
| **State** | open |
| **Labels** | `functions`, `functions.elementary.piecewise` |
| **Opened** | 2018-12-20 |
| **Updated** | 2019-04-03 |

## Body

The piecewise objects that are returned when creating B splines, should be either right-continuous (preferred, see Carl de Boor's book or papers) or left-continuous.

Currently, the boundaries of an interval are also part of the adjacent intervals.
See e.g. [here](https://docs.sympy.org/latest/modules/functions/special.html#sympy.functions.special.bsplines.bspline_basis)
