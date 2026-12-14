# 9005: Bug in experimental_lambdify

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#9005](https://github.com/sympy/sympy/issues/9005) |
| **State** | open |
| **Labels** | `plotting` |
| **Opened** | 2015-02-16 |
| **Updated** | 2016-01-14 |

## Body

```
>>> from sympy import *
>>> x = Symbol('x')
>>> plot(exp(x/.026) - 1, (x, -1, 20))
sympy/plotting/experimental_lambdify.py:229: UserWarning: The evaluation of the expression is problematic. We are trying a failback method that may still work. Please report this as a bug.
  warnings.warn('The evaluation of the expression is'
sympy/plotting/plot.py:1094: RuntimeWarning: invalid value encountered in double_scalars
  cos_theta = dot_product / (vector_a_norm * vector_b_norm)
sympy/plotting/plot.py:1090: RuntimeWarning: invalid value encountered in subtract
  vector_b = z - y
sympy/plotting/plot.py:1089: RuntimeWarning: invalid value encountered in subtract
  vector_a = x - y
sympy/plotting/plot.py:996: RuntimeWarning: overflow encountered in double_scalars
  pos_bottom = ('data', 0) if yl*yh <= 0 else 'center'
<sympy.plotting.plot.Plot object at 0x7f2808738fd0>
```

Note that the plot that I got seemed correct.

