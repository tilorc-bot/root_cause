# 8109: plot's ylim does not accept substitution results

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#8109](https://github.com/sympy/sympy/issues/8109) |
| **State** | open |
| **Labels** | `plotting` |
| **Opened** | 2014-09-26 |
| **Updated** | 2019-03-24 |

## Body

I have tried the following:

``` python
>>> from sympy import *
>>> x = Symbol('x')
>>> f = x ** 2
>>> plot(f, (x, -4, 4), ylim=(0, f.subs(x, 4)))
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
  File "sympy/plotting/plot.py", line 1280, in plot
    plots.show()
  File "sympy/plotting/plot.py", line 185, in show
    self._backend.show()
  File "sympy/plotting/plot.py", line 1018, in show
    self.process_series()
  File "sympy/plotting/plot.py", line 982, in process_series
    self.ax.set_ylim(parent.ylim)
  File "/usr/local/lib/python2.7/dist-packages/matplotlib/axes.py", line 2762, in set_ylim
    bottom, top = mtransforms.nonsingular(bottom, top, increasing=False)
  File "/usr/local/lib/python2.7/dist-packages/matplotlib/transforms.py", line 2602, in nonsingular
    if (not np.isfinite(vmin)) or (not np.isfinite(vmax)):
TypeError: ufunc 'isfinite' not supported for the input types, and the inputs could not be safely coerced to any supported types according to the casting rule ''safe''
```

Trying to fix the problem by replacing the line with

``` python
>>> plot(f, (x, -4, 4), ylim=(0, f.subs(x, 4).evalf()))
```

did not help. I believe that the reason is that the `evalf` method returns a `sympy.core.numbers.Float` class, which, for some reason, cannot be coerced "safely" into a float by `matplotlib`. This is weird, as `float(...)` does the job. Perhaps `SymPy` should coerce values before passing them to `matplotlib`?

