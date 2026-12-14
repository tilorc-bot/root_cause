# 21773: TypeError multiplying Subs expressions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21773](https://github.com/sympy/sympy/issues/21773) |
| **State** | open |
| **Labels** | `core` |
| **Opened** | 2021-07-23 |
| **Updated** | 2021-07-23 |

## Body

From SO:
https://stackoverflow.com/questions/68284309/sympy-why-do-i-get-an-unsupported-operand-error-when-trying-to-solve-a-specifi?noredirect=1#comment121051793_68284309

This should not raise an exception:
```python
>>> Subs(0, y, 1) * Subs(0, z, 1)
Traceback (most recent call last):
  File "/Users/enojb/current/sympy/sympy/sympy/core/cache.py", line 72, in wrapper
    retval = cfunc(*args, **kwargs)
  File "/Users/enojb/current/sympy/sympy/sympy/core/operations.py", line 85, in __new__
    c_part, nc_part, order_symbols = cls.flatten(args)
  File "/Users/enojb/current/sympy/sympy/sympy/core/mul.py", line 691, in flatten
    _mulsort(c_part)
  File "/Users/enojb/current/sympy/sympy/sympy/core/mul.py", line 31, in _mulsort
    args.sort(key=_args_sortkey)
  File "/Users/enojb/current/sympy/sympy/sympy/core/basic.py", line 227, in compare
    c = (l > r) - (l < r)
TypeError: unsupported operand type(s) for -: 'StrictGreaterThan' and 'StrictLessThan'

During handling of the above exception, another exception occurred:

Traceback (most recent call last):
  File "<console>", line 1, in <module>
  File "/Users/enojb/current/sympy/sympy/sympy/core/decorators.py", line 266, in _func
    return func(self, other)
  File "/Users/enojb/current/sympy/sympy/sympy/core/decorators.py", line 136, in binary_op_wrapper
    return func(self, other)
  File "/Users/enojb/current/sympy/sympy/sympy/core/expr.py", line 225, in __mul__
    return Mul(self, other)
  File "/Users/enojb/current/sympy/sympy/sympy/core/cache.py", line 74, in wrapper
    retval = func(*args, **kwargs)
  File "/Users/enojb/current/sympy/sympy/sympy/core/operations.py", line 85, in __new__
    c_part, nc_part, order_symbols = cls.flatten(args)
  File "/Users/enojb/current/sympy/sympy/sympy/core/mul.py", line 691, in flatten
    _mulsort(c_part)
  File "/Users/enojb/current/sympy/sympy/sympy/core/mul.py", line 31, in _mulsort
    args.sort(key=_args_sortkey)
  File "/Users/enojb/current/sympy/sympy/sympy/core/basic.py", line 227, in compare
    c = (l > r) - (l < r)
TypeError: unsupported operand type(s) for -: 'StrictGreaterThan' and 'StrictLessThan'
```
