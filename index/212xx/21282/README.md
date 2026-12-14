# 21282: Improving the keywords for choosing the number of discretization points in the plot functions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21282](https://github.com/sympy/sympy/issues/21282) |
| **State** | open |
| **Labels** | `plotting` |
| **Opened** | 2021-04-09 |
| **Updated** | 2021-04-11 |

## Body

Almost all plot functions expose keyword arguments for setting the number of discretization points:
* `plot()` and `plot_parametric()` -> `nb_of_points`
* `plot3d()` -> `nb_of_points_x` and `nb_of_points_y`
* `plot3d_parametric_surface()` -> `nb_of_points_u` and `nb_of_points_v`
* `plot3d_parametric_line()` -> `nb_of_points`

As a user, I think that:
1. they are too long to type: time is valuable.
2. no reason to use a distinction between `x, y, u, v` coordinates. Just use `n1` and `n2`. `n1` should also be used for `plot()` and `plot_parametric()`, so that it is easier to remember.

Should be easy to fix while maintaining back-compatibility. 
