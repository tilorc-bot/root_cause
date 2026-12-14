# 10234: Error while importing Plot in autowrap_ufuncify.py 

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#10234](https://github.com/sympy/sympy/issues/10234) |
| **State** | open |
| **Labels** | `plotting` |
| **Opened** | 2015-12-11 |
| **Updated** | 2019-03-20 |

## Body

I get the following error:

```
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
ImportError: cannot import name Plot
```

It seems Plot is absent from the sympy.plotting.**init**.py as pointed out by @leosartaj on gitter.
I added `from sympy.plotting.plot import Plot` into the file autowrap_ufuncify.py in sympy/examples/advanced
There's a problem here.I get the following error.

```
Traceback (most recent call last):
File "autowrap_ufuncify.py", line 83, in <module>
main()
File "autowrap_ufuncify.py", line 80, in main
plot1.show()
File "/usr/local/lib/python2.7/dist-packages/sympy-0.7.7.dev0-py2.7.egg/sympy/plotting/plot.py";, line 185, in show
self._backend.show()
File "/usr/local/lib/python2.7/dist-packages/sympy-0.7.7.dev0-py2.7.egg/sympy/plotting/plot.py";, line 1018, in show
self.process_series()
File "/usr/local/lib/python2.7/dist-packages/sympy-0.7.7.dev0-py2.7.egg/sympy/plotting/plot.py";, line 980, in process_series
self.ax.set_xlim(min(starts), max(ends))
ValueError: min() arg is an empty sequence
```

`parent._series` in the method `process_series` of class `MatplotlibBackend` remains empty here.
IMHO the technique used to plot in the example autowrap_ufuncify.py bears a resemblance to http://docs.sympy.org/dev/modules/plotting.html#using-the-interactive-interface
This plotting module uses pyglet. But installing it does not solve the problem I face while importing Plot from sympy.
Furthermore, I added the line `from sympy.plotting.pygletplot import PygletPlot as Plot` to get some luck. I got none.
I get the following key error:

```
Traceback (most recent call last):
File "tryplot.py", line 87, in <module>
main()
File "tryplot.py", line 79, in main
plot1[n] = g(x), [200]
File "/usr/local/lib/python2.7/dist-packages/sympy-0.7.7.dev0-py2.7.egg/sympy/plotting/pygletplot/plot.py";, line 319, in setitem
f = PlotMode(args, *kwargs)
File "/usr/local/lib/python2.7/dist-packages/sympy-0.7.7.dev0-py2.7.egg/sympy/plotting/pygletplot/plotmode.py", line 78, in _new
subcls = PlotMode._get_mode(mode_arg, i, d)
File "/usr/local/lib/python2.7/dist-packages/sympy-0.7.7.dev0-py2.7.egg/sympy/plotting/pygletplot/plot_mode.py", line 156, in _get_mode
return PlotMode._get_default_mode(i, d)
File "/usr/local/lib/python2.7/dist-packages/sympy-0.7.7.dev0-py2.7.egg/sympy/plotting/pygletplot/plot_mode.py", line 170, in _get_default_mode
return PlotMode._mode_default_map[d][i]
KeyError: 1
```

I get a similar KeyError when I try to run sympy/examples/advanced/pyglet_plotting.py

