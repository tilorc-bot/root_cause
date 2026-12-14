# 18695: AttributeError when plotting expressions containing EulerGamma

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#18695](https://github.com/sympy/sympy/issues/18695) |
| **State** | open |
| **Labels** | `plotting` |
| **Opened** | 2020-02-20 |
| **Updated** | 2020-02-23 |

## Body

In sympy 1.5.1, `plot` fails for expressions that contain an `EulerGamma`:

```
Python 3.8.1 (default, Jan 22 2020, 06:38:00) 
[GCC 9.2.0] on linux
Type "help", "copyright", "credits" or "license" for more information.
>>> from sympy import *
>>> x = symbols("x")
>>> plot(EulerGamma, (x, 0, 1))
/usr/lib/python3.8/site-packages/sympy/plotting/experimental_lambdify.py:233: UserWarning: The evaluation of the expression is problematic. We are trying a failback method that may still work. Please report this as a bug.
  warnings.warn('The evaluation of the expression is'
Traceback (most recent call last):
  File "/usr/lib/python3.8/site-packages/sympy/plotting/experimental_lambdify.py", line 195, in __call__
    result = complex(self.lambda_func(args))
  File "/usr/lib/python3.8/site-packages/sympy/plotting/experimental_lambdify.py", line 315, in __call__
    return self.lambda_func(*args, **kwargs)
  File "<string>", line 1, in <lambda>
AttributeError: module 'cmath' has no attribute 'eulerGamma'

During handling of the above exception, another exception occurred:

Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
  File "/usr/lib/python3.8/site-packages/sympy/plotting/plot.py", line 1558, in plot
    plots.show()
  File "/usr/lib/python3.8/site-packages/sympy/plotting/plot.py", line 191, in show
    self._backend.show()
  File "/usr/lib/python3.8/site-packages/sympy/plotting/plot.py", line 1248, in show
    self.process_series()
  File "/usr/lib/python3.8/site-packages/sympy/plotting/plot.py", line 1245, in process_series
    self._process_series(series, ax, parent)
  File "/usr/lib/python3.8/site-packages/sympy/plotting/plot.py", line 1074, in _process_series
    collection = self.LineCollection(s.get_segments())
  File "/usr/lib/python3.8/site-packages/sympy/plotting/plot.py", line 663, in get_segments
    f_start = f(self.start)
  File "/usr/lib/python3.8/site-packages/sympy/plotting/experimental_lambdify.py", line 236, in __call__
    if abs(result.imag) > 1e-7 * abs(result):
AttributeError: type object 'EulerGamma' has no attribute 'imag'
```
