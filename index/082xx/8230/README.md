# 8230: plot(x**2/E**(-x**3), integrate(x**2/E**(-x**3))) FloatingPointError

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#8230](https://github.com/sympy/sympy/issues/8230) |
| **State** | open |
| **Labels** | `plotting` |
| **Opened** | 2014-10-11 |
| **Updated** | 2020-12-05 |

## Body

```python
p = plot(x**2/E**(-x**3), integrate(x**2/E**(-x**3)), adaptive=False, show=False,nb_of_points=100)
p.show()
```

```
<string>:1: RuntimeWarning: overflow encountered in exp
/System/Library/Frameworks/Python.framework/Versions/2.7/Extras/lib/python/numpy/lib/function_base.py:1881: RuntimeWarning: overflow encountered in <lambda> (vectorized)
  _res = array(self.ufunc(*newargs),copy=False,
---------------------------------------------------------------------------
FloatingPointError                        Traceback (most recent call last)
/Users/admin/workspace/kr/env/lib/python2.7/site-packages/django/core/management/commands/shell.pyc in <module>()
----> 1 p.show()

/Users/admin/workspace/kr/env/src/sympy/sympy/plotting/plot.pyc in show(self)
    183             self._backend.close()
    184         self._backend = self.backend(self)
--> 185         self._backend.show()
    186
    187     def save(self, path):

/Users/admin/workspace/kr/env/src/sympy/sympy/plotting/plot.pyc in show(self)
   1016
   1017     def show(self):
-> 1018         self.process_series()
   1019         #TODO after fixing https://github.com/ipython/ipython/issues/1255
   1020         # you can uncomment the next line and remove the pyplot.show() call

/Users/admin/workspace/kr/env/src/sympy/sympy/plotting/plot.pyc in process_series(self)
    895             # Create the collections
    896             if s.is_2Dline:
--> 897                 collection = self.LineCollection(s.get_segments())
    898                 self.ax.add_collection(collection)
    899             elif s.is_contour:

/Users/admin/workspace/kr/env/src/sympy/sympy/plotting/plot.pyc in get_segments(self)
    452         """
    453         if self.only_integers or not self.adaptive:
--> 454             return super(LineOver1DRangeSeries, self).get_segments()
    455         else:
    456             f = lambdify([self.var], self.expr)

/Users/admin/workspace/kr/env/src/sympy/sympy/plotting/plot.pyc in get_segments(self)
    372     def get_segments(self):
    373         np = import_module('numpy')
--> 374         points = self.get_points()
    375         if self.steps is True:
    376             x = np.array((points[0], points[0])).T.flatten()[1:]

/Users/admin/workspace/kr/env/src/sympy/sympy/plotting/plot.pyc in get_points(self)
    514             list_x = np.linspace(self.start, self.end, num=self.nb_of_points)
    515         f = vectorized_lambdify([self.var], self.expr)
--> 516         list_y = f(list_x)
    517         return (list_x, list_y)
    518

/Users/admin/workspace/kr/env/src/sympy/sympy/plotting/experimental_lambdify.pyc in __call__(self, *args)
    159                     self.vector_func = np.vectorize(
    160                         self.lambda_func, otypes=[np.complex])
--> 161                     results = self.vector_func(*args)
    162                     results = np.ma.masked_where(
    163                             np.abs(results.imag) > 1e-7 * np.abs(results),

/System/Library/Frameworks/Python.framework/Versions/2.7/Extras/lib/python/numpy/lib/function_base.pyc in __call__(self, *args)
   1879         newargs = [array(arg,copy=False,subok=True,dtype=object) for arg in args]
   1880         if self.nout == 1:
-> 1881             _res = array(self.ufunc(*newargs),copy=False,
   1882                          subok=True,dtype=self.otypes[0])
   1883         else:

FloatingPointError: invalid value encountered in <lambda> (vectorized)

In [5]:
```

