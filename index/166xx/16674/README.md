# 16674: Need for tests for the beam plot functions (Discussion)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16674](https://github.com/sympy/sympy/issues/16674) |
| **State** | open |
| **Labels** | `Testing`, `physics.continuum_mechanics`, `plotting` |
| **Opened** | 2019-04-17 |
| **Updated** | 2020-04-10 |

## Body

I think that there is a need for tests to be added for the plot functions in the beam module.
The functions:
 `plot_shear_force()`
`plot_bending_moment()`
`plot_slope()`
`plot_deflection()`
`plot_loading_results()` have no tests in the test file.

Some tests similar to the tests of the [`plot.py`](https://github.com/sympy/sympy/blob/master/sympy/plotting/tests/test_plot.py) file can be added, which would just check whether the plot figure opens or not. Although this would not be able to check the correctness of the plot, but still this can be used as an initial check to the working of the plot functions

I am not sure about the need of such tests, so I guess some discussions can be done over this.

ping @moorepants @jashan498 
