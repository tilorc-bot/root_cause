# 8329: Evaluating Sum(sin(n*x), (n, 0, oo)) raises TypeError

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#8329](https://github.com/sympy/sympy/issues/8329) |
| **State** | open |
| **Labels** | `concrete`, `core.evalf` |
| **Opened** | 2014-10-27 |
| **Updated** | 2019-08-05 |

## Body

``` python
In [3]: n = Symbol('n', integer=True, positive=True)

In [4]: x = Symbol('x', real=True)

In [5]: Sum(sin(n*x), (n, 0, oo)).evalf()
```

raises

``` pytb
Traceback (most recent call last):
  File "<ipython-input-5-5d12967eda19>", line 1, in <module>
    Sum(sin(n*x), (n, 0, oo)).evalf()
  File "sympy/core/evalf.py", line 1326, in evalf
    result = evalf(self, prec + 4, options)
  File "sympy/core/evalf.py", line 1220, in evalf
    r = rf(x, prec, options)
  File "sympy/core/evalf.py", line 1132, in evalf_sum
    eval_integral=False)
  File "sympy/concrete/summations.py", line 303, in euler_maclaurin
    if abs(term.evalf(3)) < eps:
  File "sympy/core/relational.py", line 108, in __nonzero__
    raise TypeError("symbolic boolean expression has no truth value.")
TypeError: symbolic boolean expression has no truth value.
```

A similar error is raised by:

``` python
Sum(x**n, (n, 0, oo)).evalf()
```

The traceback:

``` pytb
Traceback (most recent call last):
  File "<ipython-input-13-704a610e02f4>", line 1, in <module>
    Sum(x**n, (n, 0, oo)).evalf()
  File "sympy/core/evalf.py", line 1326, in evalf
    result = evalf(self, prec + 4, options)
  File "sympy/core/evalf.py", line 1220, in evalf
    r = rf(x, prec, options)
  File "sympy/core/evalf.py", line 1121, in evalf_sum
    v = hypsum(func, n, int(a), prec2)
  File "sympy/core/evalf.py", line 1058, in hypsum
    if h > 0 or (h == 0 and abs(g) > 1):
  File "sympy/core/relational.py", line 108, in __nonzero__
    raise TypeError("symbolic boolean expression has no truth value.")
TypeError: symbolic boolean expression has no truth value.
```

