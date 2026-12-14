# 5455: Plot should plot polygons

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#5455](https://github.com/sympy/sympy/issues/5455) |
| **State** | open |
| **Labels** | `Bug`, `imported`, `plotting` |
| **Opened** | 2011-05-09 |
| **Updated** | 2024-05-12 |

## Body

```
All geometry objects but Polygon are plotted.

Here is a way to plot a polygon with a Curve containing a Piecewise function:

  # plot polygon and piecewise together
  t = Symbol('t')
  axes_options = 'visible=true; colored=true; label_ticks=true; label_axes=true; overlay=true; stride=1.0'
  p = Plot(width=600, height=500, ortho=False, invert_mouse_zoom=False, axes=axes_options, antialiasing=True)
  g=Polygon((0,0),(1,0),(1,1),(2,3))
  for s in g.sides:
    p.append(*(s, [0], [1]))
  p.append(*(Curve((t, Piecewise((2*t, t<.5), (1,True))), (t, 0,1)), [0], [1]))
  p.show()

The first plot that pops up is the instantiation; the second one is the plot with the data. 

I'm leaving this as an issue and a hint about the direction to go. I don't have time to pursue how to implement this now.
```

Original issue for #5455: http://code.google.com/p/sympy/issues/detail?id=2356
Original author: https://code.google.com/u/117933771799683895267/
Original owner: https://code.google.com/u/117933771799683895267/

