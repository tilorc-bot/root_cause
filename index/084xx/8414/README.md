# 8414: Sum((x/n)**n, (n, 1, oo)).subs(x, 0).evalf() fails with TypeError (hypsum)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#8414](https://github.com/sympy/sympy/issues/8414) |
| **State** | open |
| **Labels** | `concrete`, `core.evalf` |
| **Opened** | 2014-11-09 |
| **Updated** | 2015-01-01 |

## Body

The result of that sum is clearly 0, as `.doit()` shows:

``` python
In [3]: x = Symbol('x', real=True)

In [4]: n = Symbol('n', integer=True, nonnegative=True)

In [5]: Sum((x/n)**n, (n, 1, oo)).subs(x, 0).doit()
Out[5]: 0
```

but

``` python
In [6]: Sum((x/n)**n, (n, 1, oo)).subs(x, 0).evalf()
```

raises

``` pytb
Traceback (most recent call last):
  File "<ipython-input-6-23af7b090a50>", line 1, in <module>
    Sum((x/n)**n, (n, 1, oo)).subs(x, 0).evalf()
  File "sympy/core/evalf.py", line 1322, in evalf
    result = evalf(self, prec + 4, options)
  File "sympy/core/evalf.py", line 1216, in evalf
    r = rf(x, prec, options)
  File "sympy/core/evalf.py", line 1117, in evalf_sum
    v = hypsum(func, n, int(a), prec2)
  File "sympy/core/evalf.py", line 1074, in hypsum
    raise ValueError("Sum diverges like n^%i" % (-p))
TypeError: bad operand type for unary -: 'NoneType'
```

And a general question: why the `.evalf` method does not call the `.doit` method before anything else? Is this is because of optimization considerations?

