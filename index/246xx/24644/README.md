# 24644: Plot implicit 2d with linear equation for 3rd

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#24644](https://github.com/sympy/sympy/issues/24644) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2023-02-01 |
| **Updated** | 2023-02-06 |

## Body

Hello,

first I want to appreciate your work on sympy! Its a great and robust tool and a pleasure to use.

I was wondering if its possible (as of now, i don't think so out of the box) or how hard would be to plot a 3rd dimension in regard to the first two ones linearly where the ranges gotten implicity.
I think this UseCase is different from a generic 3d implicity plotting, thats not implemented yet (and I think harder to do so).

I had a first look in the code where a starting point could be and I found in plotting/plot.py the following for e.g. matplotlib (which I am using): (line 1410ff.)

```
            elif s.is_implicit:
                points = s.get_raster()
                if len(points) == 2:
                    # interval math plotting
                    x, y = _matplotlib_list(points[0])
                    ax.fill(x, y, facecolor=s.line_color, edgecolor='None')
```
Could one simply get the x, y, calc z(x,y)=func(a*x+b*y+c) (e.g.) and somehow plot it with filling in 3D?

Thank you for your answers!

Regards
