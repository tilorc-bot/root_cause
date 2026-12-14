# 19373: Piecewise and Boolean cause TypeError

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19373](https://github.com/sympy/sympy/issues/19373) |
| **State** | open |
| **Labels** | `functions.elementary.piecewise` |
| **Opened** | 2020-05-19 |
| **Updated** | 2020-05-21 |

## Body

I have two environments, plus I've tried Sympy Live. The old environment has Sympy 1.0.1 installed, and the following code produces the expected result:
```
>>> import sympy
>>> expr = 'Piecewise((True, Eq(a, b)), (c >= d, True))'
>>> s = sympy.sympify(expr)
>>> a = sympy.And(s,True)
>>> print(s)
Piecewise((True, Eq(a, b)), (c >= d, True))
```

However, on Sympy 1.4 and on Sympy Live (version 1.5.1), it instead throws an exception:
```
Traceback (most recent call last):
  File "<string>", line 4, in <module>
  File "/base/data/home/apps/s~sympy-live-hrd/66.426491309333028408/sympy/sympy/core/operations.py", line 418, in __new__
    _args = frozenset(cls._new_args_filter(args))
  File "/base/data/home/apps/s~sympy-live-hrd/66.426491309333028408/sympy/sympy/logic/boolalg.py", line 669, in _new_args_filter
    args = BooleanFunction.binary_check_and_simplify(*args)
  File "/base/data/home/apps/s~sympy-live-hrd/66.426491309333028408/sympy/sympy/logic/boolalg.py", line 456, in binary_check_and_simplify
    args = [as_Boolean(i) for i in args]
  File "/base/data/home/apps/s~sympy-live-hrd/66.426491309333028408/sympy/sympy/logic/boolalg.py", line 54, in as_Boolean
    raise TypeError('expecting bool or Boolean, not `%s`.' % e)
TypeError: expecting bool or Boolean, not `Piecewise((True, Eq(a, b)), (c >= d, True))`.

```
