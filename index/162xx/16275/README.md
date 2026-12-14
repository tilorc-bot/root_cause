# 16275: allow the "integral-variable" as a string in sympy.integrate

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16275](https://github.com/sympy/sympy/issues/16275) |
| **State** | open |
| **Labels** | `integrals` |
| **Opened** | 2019-03-16 |
| **Updated** | 2019-03-16 |

## Body

Here is the issue:

Good
```python
>>> sympy.integrate('x+c',sympy.Symbol('x'))
c*x + x**2/2
```
Bad
```python
>>> sympy.integrate('x+c','x')
Traceback (most recent call last):
  File "<input>", line 1, in <module>
    sympy.integrate('x+c','x')
  File "/usr/lib/python3.7/site-packages/sympy/integrals/integrals.py", line 146
1, in integrate
    integral = Integral(*args, **kwargs)
  File "/usr/lib/python3.7/site-packages/sympy/integrals/integrals.py", line 80,
 in __new__
    obj = AddWithLimits.__new__(cls, function, *symbols, **assumptions)
  File "/usr/lib/python3.7/site-packages/sympy/concrete/expr_with_limits.py", li
ne 382, in __new__
    pre = _common_new(cls, function, *symbols, **assumptions)
  File "/usr/lib/python3.7/site-packages/sympy/concrete/expr_with_limits.py", li
ne 39, in _common_new
    limits, orientation = _process_limits(*symbols)
  File "/usr/lib/python3.7/site-packages/sympy/concrete/expr_with_limits.py", li
ne 124, in _process_limits
    raise ValueError('Invalid limits given: %s' % str(symbols))
ValueError: Invalid limits given: ('x',)
```

Hope it can allow integral-variable argument as string beside sympy.Symbol

Thanks!!!

