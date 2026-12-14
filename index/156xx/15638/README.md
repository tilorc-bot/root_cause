# 15638: Issue with floor division with SetExpr

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#15638](https://github.com/sympy/sympy/issues/15638) |
| **State** | open |
| **Labels** | `sets` |
| **Opened** | 2018-12-14 |
| **Updated** | 2018-12-20 |

## Body

```py
>>> from sympy.sets.setexpr import SetExpr
>>> SetExpr(Interval(0, 2))//2
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
  File "./sympy/core/decorators.py", line 91, in __sympifyit_wrapper
    return func(a, b)
  File "./sympy/core/decorators.py", line 132, in binary_op_wrapper
    return func(self, other)
  File "./sympy/core/expr.py", line 212, in __floordiv__
    return floor(self / other)
  File "./sympy/core/function.py", line 449, in __new__
    result = super(Function, cls).__new__(cls, *args, **options)
  File "./sympy/core/function.py", line 270, in __new__
    evaluated = cls.eval(*args)
  File "./sympy/functions/elementary/integers.py", line 25, in eval
    if arg.is_imaginary or (S.ImaginaryUnit*arg).is_real:
  File "./sympy/core/decorators.py", line 91, in __sympifyit_wrapper
    return func(a, b)
  File "./sympy/core/decorators.py", line 131, in binary_op_wrapper
    return f(self)
  File "./sympy/core/decorators.py", line 91, in __sympifyit_wrapper
    return func(a, b)
  File "./sympy/core/decorators.py", line 132, in binary_op_wrapper
    return func(self, other)
  File "./sympy/sets/setexpr.py", line 51, in __rmul__
    return _setexpr_apply_operation(set_mul, other, self)
  File "./sympy/sets/setexpr.py", line 99, in _setexpr_apply_operation
    out = op(x, y)
  File "./sympy/sets/sets.py", line 2004, in set_mul
    return _apply_operation(_set_mul, x, y, commutative=True)
  File "./sympy/sets/sets.py", line 1989, in _apply_operation
    out = ImageSet(Lambda(d, op(x, d)), y).doit()
  File "./sympy/sets/fancysets.py", line 342, in doit
    return SetExpr(base_set)._eval_func(f).set
  File "./sympy/sets/setexpr.py", line 88, in _eval_func
    res = set_function(func, self.set)
  File "./sympy/sets/sets.py", line 2016, in set_function
    return _set_function(f, x)
  File "./sympy/multipledispatch/dispatcher.py", line 198, in __call__
    return func(*args, **kwargs)
  File "./sympy/sets/handlers/functions.py", line 86, in _set_function
    start, end = Min(*extr), Max(*extr)
  File "./sympy/functions/elementary/miscellaneous.py", line 350, in __new__
    args = frozenset(cls._new_args_filter(args))
  File "./sympy/functions/elementary/miscellaneous.py", line 523, in _new_args_filter
    raise ValueError("The argument '%s' is not comparable." % arg)
ValueError: The argument 'I' is not comparable.
```

I'm not sure where the imaginary number comes from. 
