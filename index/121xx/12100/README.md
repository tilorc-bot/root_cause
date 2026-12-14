# 12100: ContourSet not saved

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#12100](https://github.com/sympy/sympy/issues/12100) |
| **State** | open |
| **Labels** | `plotting` |
| **Opened** | 2017-01-25 |
| **Updated** | 2019-03-13 |

## Body

(Discussed workarounds on [Stack Overflow](http://stackoverflow.com/questions/41573111/retrieve-contourset-from-matplotlib).)

When plotting a `ContourSeries` with matplotlib, the `ContourSet` returned by pyplot function `contour()` is discarded:
https://github.com/sympy/sympy/blob/03268800330a27da9e43ebba9eb58c0b00683261/sympy/plotting/plot.py#L912-L913

The `ContourSet` is needed for things such as adding inline labels using `clabel`. Would it be possible to save the `ContourSet` to the `_backend`, similar to how collections are saved for other types of plots?

**EDIT:** After some more digging, I see that some plots store what pyplot returns in a `collection` variable; however I only see where it gets stored in `_backend.ax.collections` for `Line2DBaseSeries` and `Line3DBaseSeries`, but not any others such as `SurfaceBaseSeries` (so I probably wouldn't be able to access `Poly3DCollection` returned by `plot_surface()` either).

