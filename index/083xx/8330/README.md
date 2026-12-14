# 8330: Evaluating Sum(binomial(k, n), (n, 0, oo)) raises TypeError

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#8330](https://github.com/sympy/sympy/issues/8330) |
| **State** | open |
| **Labels** | `concrete`, `core.evalf` |
| **Opened** | 2014-10-27 |
| **Updated** | 2019-03-24 |

## Body

This is probably related to #8329. I've tried this:

``` python
In [3]: n = Symbol('n', integer=True, positive=True)

In [4]: k = Symbol('k', integer=True, positive=True)

In [5]: Sum(binomial(k, n), (n, 0, oo)).evalf()
```

and the following was raised

``` pytb
Traceback (most recent call last):
  File "<ipython-input-5-46d6ab81e73d>", line 1, in <module>
    Sum(binomial(k, n), (n, 0, oo)).evalf()
  File "sympy/core/evalf.py", line 1326, in evalf
    result = evalf(self, prec + 4, options)
  File "sympy/core/evalf.py", line 1220, in evalf
    r = rf(x, prec, options)
  File "sympy/core/evalf.py", line 1121, in evalf_sum
    v = hypsum(func, n, int(a), prec2)
  File "sympy/core/evalf.py", line 1074, in hypsum
    raise ValueError("Sum diverges like n^%i" % (-p))
TypeError: %d format: a number is required, not Add
```

Then I realized that I run from `n=0`, but I've defined `n` to be positive. So I started over, and this is what happened:

``` python
In [3]: n = Symbol('n', integer=True, nonnegative=True)

In [4]: k = Symbol('k', integer=True, nonnegative=True)

In [5]: Sum(binomial(k, n), (n, 0, oo)).evalf()
```

which raised

``` pytb
Traceback (most recent call last):
  File "<ipython-input-5-46d6ab81e73d>", line 1, in <module>
    Sum(binomial(k, n), (n, 0, oo)).evalf()
  File "sympy/core/evalf.py", line 1326, in evalf
    result = evalf(self, prec + 4, options)
  File "sympy/core/evalf.py", line 1220, in evalf
    r = rf(x, prec, options)
  File "sympy/core/evalf.py", line 1121, in evalf_sum
    v = hypsum(func, n, int(a), prec2)
  File "sympy/core/evalf.py", line 1073, in hypsum
    if p < 1 or (p == 1 and not alt):
  File "sympy/core/relational.py", line 108, in __nonzero__
    raise TypeError("symbolic boolean expression has no truth value.")
TypeError: symbolic boolean expression has no truth value.
```

