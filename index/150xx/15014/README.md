# 15014: Better Piecewise printer for NumPy 

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#15014](https://github.com/sympy/sympy/issues/15014) |
| **State** | open |
| **Labels** | `printing` |
| **Opened** | 2018-08-02 |
| **Updated** | 2021-10-14 |

## Body

Currently the NumPy printer prints Piecewise like this

```py
>>> from sympy.printing.pycode import NumPyPrinter
>>> NumPyPrinter().doprint(Piecewise((x, x > 1), (x - 1, x < 1)))
'numpy.select([numpy.greater(x, 1),numpy.less(x, 1)], [x,x - 1], default=numpy.nan)'
```

However this has many issues

- It's inefficient. Every term is evaluated. Ideally only the first term that has a true condition would be evaluated. 
- If one of the terms leads to a fault in NumPy it will raise a warning, or even an exception. For example:
  * https://github.com/sympy/sympy/issues/11306 (a Piecewise with 1/x leads to zero division error on int(0) even if it isn't supposed to be evaluated there)
  * https://github.com/sympy/sympy/issues/14789 (a Piecewise like `f = Piecewise((log(-x), x < 0), (log(x), True))` with log gives warnings on negative values, again, even though it shouldn't be evaluated there)

https://github.com/sympy/sympy/issues/11306 in particular let to a whole rabbit hole where we made `lambdify` automatically wrap the input in `array`, which lead to serious performance regressions. It was ultimately removed. https://github.com/sympy/sympy/issues/14671

Note that it's done this way because it vectorizes over numpy arrays:

```py
>>> import numpy as np
>>> lambdify(x, Piecewise((x, x > 1), (x - 1, x < 1)))(np.array([0, 2]))
array([-1.,  2.])
```

Otherwise we could just use a ternary expression. 

In https://github.com/sympy/sympy/issues/14671 a better way is suggested. Now that lambdify/NumPyPrinter can generate code that is multiple lines (https://github.com/sympy/sympy/pull/14713), we can do something like (for `Piecewise((1/x, y < -1), (x, y <= 1), (1/x, True))`)

```py
>>> x, y = (np.array([0, 1]), np.array([0, -2]))
>>> b = np.broadcast(x, y)
>>> out = np.empty(b.shape)
>>> cond1 = y < -1
>>> cond2 = y <= 1
>>> mask1 = cond1
>>> mask2 = cond2 & ~mask1
>>> # Additional masks would be like
>>> # mask3 = cond3 & ~mask2
>>> out[mask1] = 1/x[mask1]
>>> out[mask2] = x[mask2]
>>> out
array([ 0.,  1.])
```

The main issue that's come up is, does `np.broadcast` give the right output shape for the array? What if some variables are unused? This is also somewhat related to https://github.com/sympy/sympy/issues/5642

CC @caley 
