# 16520: Adding basic calculus functions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16520](https://github.com/sympy/sympy/issues/16520) |
| **State** | open |
| **Labels** | `calculus` |
| **Opened** | 2019-03-31 |
| **Updated** | 2019-10-04 |

## Body

See https://github.com/sympy/sympy/pull/16473
A few functions were introduced in this PR. The work here will be to include more functions which are quite basic yet useful in calculus.
The work can be listed as:
* [ ] Implement a function, maybe `stationary_values` which returns a list of stationary points and corresponding values.
* [ ] Implement a function, `critical_points`( and maybe `critical_values` as well) which returns set of critical points.
* [ ] Implement a function, `argmin` which returns argmin of an expression in the given domain.
* [ ] Implement a function, `argmax` which returns argmax of an expression in the given domain.
* [ ] Implement a function, `inflection_points` which returns the inflection points of an expression in the given domain.
* [ ] Similarly adding `inflection_values` for list of points and corresponding function values.
