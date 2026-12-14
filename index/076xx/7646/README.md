# 7646: sympy.plotting.plot fails due to unplotted piece of piecewise function

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#7646](https://github.com/sympy/sympy/issues/7646) |
| **State** | open |
| **Labels** | `functions.elementary.piecewise`, `plotting` |
| **Opened** | 2014-06-27 |
| **Updated** | 2019-04-07 |

## Body

i have a piecewise function that includes (x-1)**1.4 when x is greater than (but not equal to) 1. i can use the piecewise function to get values without issue, but when i use plot() to plot the function, it returns an error indicating that negative numbers cannot be raised to fractional powers.

the plot function should not be evaluating this portion of the function for any x less than 1, so this should not be an issue.

