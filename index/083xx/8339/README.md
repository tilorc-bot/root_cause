# 8339: x**2 >= -2 plot_implicit IndexError with x real=True

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#8339](https://github.com/sympy/sympy/issues/8339) |
| **State** | open |
| **Labels** | `plotting` |
| **Opened** | 2014-10-27 |
| **Updated** | 2019-03-24 |

## Body

``` python
In [1]: from sympy import *

In [2]: x = Symbol('x')

In [3]: plot_implicit(Ge(x**2, -2))
Out[3]: <sympy.plotting.plot.Plot at 0x107010f10>
```

But

``` python
In [4]: x = Symbol('x', real=True)

In [5]: plot_implicit(Ge(x**2, -2))
---------------------------------------------------------------------------
IndexError                                Traceback (most recent call last)
python2.7/site-packages/django/core/management/commands/shell.pyc in <module>()
----> 1 plot_implicit(Ge(x**2, -2))

sympy/plotting/plot_implicit.pyc in plot_implicit(expr, x_var, y_var, **kwargs)
    334     if len(xyvar) == 0:
    335         xyvar = list(_sort_gens(free_symbols))
--> 336     var_start_end_x = _range_tuple(xyvar[0])
    337     x = var_start_end_x[0]
    338     if len(xyvar) != 2:

IndexError: list index out of range
```

