# 5544: Function to automatically generate timing plots

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#5544](https://github.com/sympy/sympy/issues/5544) |
| **State** | open |
| **Labels** | `Enhancement`, `Performance`, `Uncategorised`, `imported` |
| **Opened** | 2011-06-03 |
| **Updated** | 2021-11-19 |

## Body

See https://groups.google.com/d/msg/sympy/W4LbzPiehXU/H5qgB_RI_OwJ .  Quote:

" It would be nice to have a function, call it timings_graph() or something, that acts similar to the timed() function.  You just pass it some lists of source code that you want to plot (or maybe multiple lists for multiple lines), a list of x-axis values, and other information like axes labels, and it would just create a plot like this.  It would be great way to look at asymptotic behavior and to compare multiple implementations.  We could put it in utilities/timeutils.py.  It would be useful to me to compare risch_integrate() and integrate(), for example."

Something like at https://github.com/mattpap/masters-thesis/blob/master/bench/bench.py only more automated.

Original issue for #5544: http://code.google.com/p/sympy/issues/detail?id=2445
Original author: https://code.google.com/u/asmeurer@gmail.com/
Original owner: https://code.google.com/u/asmeurer@gmail.com/

