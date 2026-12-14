# 24870: Sympy plotter, bug on plotting ratio of complex polynomials?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#24870](https://github.com/sympy/sympy/issues/24870) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2023-03-07 |
| **Updated** | 2023-03-07 |

## Body

I have this snippet:

```
from sympy import *
from sympy.plotting import plot_implicit

x, y = symbols('x y', real=True)

alpha = sqrt(2) / 2
expr = 1 + ((1-alpha) * x + y*I) / (1 - alpha * (x + y*I))**2

expr = Eq(abs(expr), 1)
p1 = plot_implicit(expr)
```

Which crashes with this error:

```python
Traceback (most recent call last):
  File "/home/makogan/Documents/University/Math521/A3/A5.py", line 49, in <module>
    p1 = plot_implicit(expr)
  File "/home/makogan/.local/lib/python3.10/site-packages/sympy/plotting/plot_implicit.py", line 430, in plot_implicit
    p.show()
  File "/home/makogan/.local/lib/python3.10/site-packages/sympy/plotting/plot.py", line 240, in show
    self._backend.show()
  File "/home/makogan/.local/lib/python3.10/site-packages/sympy/plotting/plot.py", line 1533, in show
    self.process_series()
  File "/home/makogan/.local/lib/python3.10/site-packages/sympy/plotting/plot.py", line 1530, in process_series
    self._process_series(series, ax, parent)
  File "/home/makogan/.local/lib/python3.10/site-packages/sympy/plotting/plot.py", line 1398, in _process_series
    points = s.get_raster()
  File "/home/makogan/.local/lib/python3.10/site-packages/sympy/plotting/plot_implicit.py", line 87, in get_raster
    func(xinterval, yinterval)
  File "/home/makogan/.local/lib/python3.10/site-packages/sympy/plotting/experimental_lambdify.py", line 272, in __call__
    return self.lambda_func(*args, **kwargs)
  File "<string>", line 1, in <lambda>
TypeError: unsupported operand type(s) for *: 'interval' and 'complex'
```
Someone in [stack overflow ](https://stackoverflow.com/questions/75657133/sympy-yields-typeerror-unsupported-operand-types-for-interval-and-comp?noredirect=1#comment133474423_75657133) said this is a bug apparently, so I am posting here.


