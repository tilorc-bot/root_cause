# 22925: Implicit Plot of Erf

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22925](https://github.com/sympy/sympy/issues/22925) |
| **State** | open |
| **Labels** | `plotting` |
| **Opened** | 2022-01-26 |
| **Updated** | 2022-01-29 |

## Body

```
x,y = sympy.symbols("x y")
f = sympy.erf(x+y) - 1
sympy.plot_implicit(f)
```

Results in:

```
...pyvenv38/lib/python3.8/site-packages/sympy/core/sympify.py:449: SymPyDeprecationWarning:

String fallback in sympify has been deprecated since SymPy 1.6. Use
sympify(str(obj)) or sympy.core.sympify.converter or obj._sympy_
instead. See https://github.com/sympy/sympy/issues/18066 for more
info.

  SymPyDeprecationWarning(
...pyvenv38/lib/python3.8/site-packages/sympy/plotting/plot_implicit.py:90: UserWarning: Adaptive meshing could not be applied to the expression. Using uniform meshing.
  warnings.warn("Adaptive meshing could not be applied to the"
---------------------------------------------------------------------------
TypeError                                 Traceback (most recent call last)
...pyvenv38/lib/python3.8/site-packages/sympy/core/cache.py in wrapper(*args, **kwargs)
     71             try:
---> 72                 retval = cfunc(*args, **kwargs)
     73             except TypeError as e:

TypeError: unhashable type: 'numpy.ndarray'

During handling of the above exception, another exception occurred:

TypeError                                 Traceback (most recent call last)
...pyvenv38/lib/python3.8/site-packages/sympy/core/cache.py in wrapper(*args, **kwargs)
     71             try:
---> 72                 retval = cfunc(*args, **kwargs)
     73             except TypeError as e:

TypeError: unhashable type: 'numpy.ndarray'

During handling of the above exception, another exception occurred:

AttributeError                            Traceback (most recent call last)
<ipython-input-919-23ba46fc9906> in <module>
      1 x,y = sympy.symbols("x y")
      2 f = sympy.erf(x+y) - 1
----> 3 sympy.plot_implicit(f)

...pyvenv38/lib/python3.8/site-packages/sympy/plotting/plot_implicit.py in plot_implicit(expr, x_var, y_var, adaptive, depth, points, line_color, show, **kwargs)
    425     p = Plot(series_argument, **kwargs)
    426     if show:
--> 427         p.show()
    428     return p

...pyvenv38/lib/python3.8/site-packages/sympy/plotting/plot.py in show(self)
    235             self._backend.close()
    236         self._backend = self.backend(self)
--> 237         self._backend.show()
    238
    239     def save(self, path):

...pyvenv38/lib/python3.8/site-packages/sympy/plotting/plot.py in show(self)
   1521
   1522     def show(self):
-> 1523         self.process_series()
   1524         #TODO after fixing https://github.com/ipython/ipython/issues/1255
   1525         # you can uncomment the next line and remove the pyplot.show() call

...pyvenv38/lib/python3.8/site-packages/sympy/plotting/plot.py in process_series(self)
   1518             if isinstance(self.parent, PlotGrid):
   1519                 parent = self.parent.args[i]
-> 1520             self._process_series(series, ax, parent)
   1521
   1522     def show(self):

...pyvenv38/lib/python3.8/site-packages/sympy/plotting/plot.py in _process_series(self, series, ax, parent)
   1386                 zlims.append(s._zlim)
   1387             elif s.is_implicit:
-> 1388                 points = s.get_raster()
   1389                 if len(points) == 2:
   1390                     # interval math plotting

...pyvenv38/lib/python3.8/site-packages/sympy/plotting/plot_implicit.py in get_raster(self)
     95             return self._get_raster_interval(func)
     96         else:
---> 97             return self._get_meshes_grid()
     98
     99     def _get_raster_interval(self, func):

...pyvenv38/lib/python3.8/site-packages/sympy/plotting/plot_implicit.py in _get_meshes_grid(self)
    198
    199         func = vectorized_lambdify((self.var_x, self.var_y), expr)
--> 200         z_grid = func(x_grid, y_grid)
    201         z_grid[np.ma.where(z_grid < 0)] = -1
    202         z_grid[np.ma.where(z_grid > 0)] = 1

...pyvenv38/lib/python3.8/site-packages/sympy/plotting/experimental_lambdify.py in __call__(self, *args)
    128         try:
    129             temp_args = (np.array(a, dtype=complex) for a in args)
--> 130             results = self.vector_func(*temp_args)
    131             results = np.ma.masked_where(
    132                 np.abs(results.imag) > 1e-7 * np.abs(results),

...pyvenv38/lib/python3.8/site-packages/sympy/plotting/experimental_lambdify.py in __call__(self, *args, **kwargs)
    270
    271     def __call__(self, *args, **kwargs):
--> 272         return self.lambda_func(*args, **kwargs)
    273
    274

<string> in <lambda>(x0, x1)

...pyvenv38/lib/python3.8/site-packages/sympy/core/cache.py in wrapper(*args, **kwargs)
     74                 if not e.args or not e.args[0].startswith('unhashable type:'):
     75                     raise
---> 76                 retval = func(*args, **kwargs)
     77             return retval
     78

...pyvenv38/lib/python3.8/site-packages/sympy/core/function.py in __new__(cls, *args, **options)
    471
    472         evaluate = options.get('evaluate', global_parameters.evaluate)
--> 473         result = super().__new__(cls, *args, **options)
    474         if evaluate and isinstance(result, cls) and result.args:
    475             pr2 = min(cls._should_evalf(a) for a in result.args)

...pyvenv38/lib/python3.8/site-packages/sympy/core/cache.py in wrapper(*args, **kwargs)
     74                 if not e.args or not e.args[0].startswith('unhashable type:'):
     75                     raise
---> 76                 retval = func(*args, **kwargs)
     77             return retval
     78

...pyvenv38/lib/python3.8/site-packages/sympy/core/function.py in __new__(cls, *args, **options)
    283
    284         if evaluate:
--> 285             evaluated = cls.eval(*args)
    286             if evaluated is not None:
    287                 return evaluated

...pyvenv38/lib/python3.8/site-packages/sympy/functions/special/error_functions.py in eval(cls, arg)
    159
    160         # Try to pull out factors of I
--> 161         t = arg.extract_multiplicatively(S.ImaginaryUnit)
    162         if t is S.Infinity or t is S.NegativeInfinity:
    163             return arg

AttributeError: 'ImmutableDenseNDimArray' object has no attribute 'extract_multiplicatively'
```
Versions:
- Sympy 1.9
- NumPy 1.21.4
- Python 3.8.10
