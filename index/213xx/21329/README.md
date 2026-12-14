# 21329: Deprecation - Line2DBaseSeries.get_segments

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21329](https://github.com/sympy/sympy/issues/21329) |
| **State** | open |
| **Labels** | `Deprecation Removal`, `plotting` |
| **Opened** | 2021-04-15 |
| **Updated** | 2021-08-24 |

## Body

The `get_segments` method implemented in the `Line2DBaseSeries` is used to convert two list of coordinates, `x` and `y`, into a list of segments used by Matplotlib's `LineCollection` to plot a line. Looking at the entire code base, `get_segments` is only called by `MatplotlibBackend` class. 

Since the list of segments is only required by Matplotlib (for example, Bokeh, Plotly, Mayavi, K3D only require lists of coordinates), it make sense to move that function inside `MatplotlibBackend` class. This will be achieved with PR #21256 .
