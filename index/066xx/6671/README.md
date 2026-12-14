# 6671: 3D plotting problem

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6671](https://github.com/sympy/sympy/issues/6671) |
| **State** | open |
| **Labels** | `Bug`, `imported`, `plotting` |
| **Opened** | 2012-12-21 |
| **Updated** | 2015-04-17 |

## Body

```
I have strange problem, trying simplest plots:

Python 2.7.3 (default, Nov 17 2012, 23:55:24) 
[GCC 4.5.4] on linux2
Type "copyright", "credits" or "license()" for more information.
DreamPie 1.1.1
>>> from sympy import __version__ as v, symbols, Plot, cos, sin
... print "Sympy version is: ", v
... x, y = symbols('x y')
... Plot(sin(x*10)*cos(y*5) - x*y)
Sympy version is:  0.7.1
Traceback (most recent call last):
  File "<pyshell#0>", line 4, in <module>
    Plot(sin(x*10)*cos(y*5) - x*y)
  File "/usr/lib64/python2.7/site-packages/sympy/plotting/__init__.py", line 130, in Plot
    import plot
  File "/usr/lib64/python2.7/site-packages/sympy/plotting/plot.py", line 16, in <module>
    import plot_modes
  File "/usr/lib64/python2.7/site-packages/sympy/plotting/plot_modes.py", line 1, in <module>
    from plot_curve import PlotCurve
  File "/usr/lib64/python2.7/site-packages/sympy/plotting/plot_curve.py", line 2, in <module>
    from plot_mode_base import PlotModeBase
  File "/usr/lib64/python2.7/site-packages/sympy/plotting/plot_mode_base.py", line 4, in <module>
    from color_scheme import ColorScheme
  File "/usr/lib64/python2.7/site-packages/sympy/plotting/color_scheme.py", line 290, in <module>
    default_color_schemes['zfade'] = ColorScheme( z, (0.4,0.4,0.97), (0.97,0.4,0.4), (None, None, z) )
  File "/usr/lib64/python2.7/site-packages/sympy/plotting/color_scheme.py", line 58, in __init__
    self.f, self.gradient = self._interpret_args(args, kwargs)
  File "/usr/lib64/python2.7/site-packages/sympy/plotting/color_scheme.py", line 81, in _interpret_args
    except: raise f_error
ValueError: Could not interpret arguments z as functions of z.

I am unsure if it is sympy defect or my system problem, but as I see, problem does not depending on other modules.
```

Original issue for #6671: http://code.google.com/p/sympy/issues/detail?id=3572
Original author: https://code.google.com/u/105296241120364423494/

