# 8756: Warning while running plot_implicit and plot tests

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#8756](https://github.com/sympy/sympy/issues/8756) |
| **State** | open |
| **Labels** | `Testing`, `plotting` |
| **Opened** | 2015-01-07 |
| **Updated** | 2019-03-22 |

## Body

I'm getting the following warning while running the test for plot_implicit:

"sympy/plotting/tests/test_plot_implicit.py[1] /home/aries/Software/anaconda/lib/python2.7/site-packages/matplotlib/pyplot.py:423: RuntimeWarning: More than 20 figures have been opened. Figures created through the pyplot interface (matplotlib.pyplot.figure) are retained until explicitly closed and may consume too much memory. (To control this warning, see the rcParam figure.max_num_figures).
max_open_warning, RuntimeWarning)"

The reason seems to be that cleanup is called only at the end of each function so more than 20 images are getting saved at a time. Though the error can be fixed by modifying the matplotlibrc file, it would be nice if we don't exceed 20 as this seems to be the default.

Of course, the same is true for test_plot

