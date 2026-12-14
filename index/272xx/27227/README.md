# 27227: should pass `s.rendering_kw` here

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#27227](https://github.com/sympy/sympy/issues/27227) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2024-11-06 |
| **Updated** | 2026-10-07 |

## Body

The call to `matplotlib.axes.Axes.plot` should be passed the series `rendering_kw` , e.g.,

```
          rendering_kw = s.rendering_kw
           if s.is_2Dline:
                if s.is_parametric:
                    x, y, param = s.get_data()
                else:
                    x, y = s.get_data()
                if (isinstance(s.line_color, (int, float)) or
                        callable(s.line_color)):
                    segments = self.get_segments(x, y)
                    collection = self.LineCollection(segments,**rendering_kw)
                    collection.set_array(s.get_color_array())
                    ax.add_collection(collection)
                else:
                    lbl = _str_or_latex(s.label)
                    line, = ax.plot(x, y, label=lbl, color=s.line_color,**rendering_kw)
```

in `sympy.plotting.backends.matplotlibbackend.MatplotlibBackend._process_series` .

This will allows users to modify the plotting style of SymPy plots to their hearts content 😄 

Yours,
_Christian_ 
