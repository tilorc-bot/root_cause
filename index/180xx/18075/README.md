# 18075: Recursion error when instantiating exp(gamma(I / acoth(csch(a)))) for large a

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#18075](https://github.com/sympy/sympy/issues/18075) |
| **State** | open |
| **Labels** | `core.evalf`, `functions` |
| **Opened** | 2019-12-18 |
| **Updated** | 2022-06-20 |

## Body

After commit 807908fb86cadaac65933d8635e53e140984cad0, simply creating this expression results in a recursion error for any a > 24:

```
>>> from sympy import *
>>> f = lambda a: exp(gamma(I / acoth(csch(a))))
>>> f(24)
exp(gamma(I/acoth(csch(24))))
>>> f(25)
Traceback (most recent call last):
  File "/home/eward/se/sympy/core/assumptions.py", line 262, in getit
    return self._assumptions[fact]
KeyError: 'zero'

During handling of the above exception, another exception occurred:

Traceback (most recent call last):
  File "/home/eward/se/sympy/core/assumptions.py", line 262, in getit
    return self._assumptions[fact]
KeyError: 'extended_real'

During handling of the above exception, another exception occurred:

Traceback (most recent call last):
  File "/home/eward/se/sympy/core/assumptions.py", line 262, in getit
    return self._assumptions[fact]
KeyError: 'finite'

During handling of the above exception, another exception occurred:

Traceback (most recent call last):
  File "/home/eward/se/sympy/core/evalf.py", line 1311, in evalf
    rf = evalf_table[x.func]
KeyError: acoth

During handling of the above exception, another exception occurred:

Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
  File "<stdin>", line 1, in <lambda>
  File "/home/eward/se/sympy/core/cache.py", line 94, in wrapper
    retval = cfunc(*args, **kwargs)
  File "/home/eward/se/sympy/core/function.py", line 473, in __new__
    result = super(Function, cls).__new__(cls, *args, **options)
  File "/home/eward/se/sympy/core/cache.py", line 94, in wrapper
    retval = cfunc(*args, **kwargs)
  File "/home/eward/se/sympy/core/function.py", line 288, in __new__
    evaluated = cls.eval(*args)
  File "/home/eward/se/sympy/functions/elementary/exponential.py", line 322, in eval
    if arg.is_zero:
  File "/home/eward/se/sympy/core/assumptions.py", line 266, in getit
    return _ask(fact, self)
  File "/home/eward/se/sympy/core/assumptions.py", line 321, in _ask
    _ask(pk, obj)
  File "/home/eward/se/sympy/core/assumptions.py", line 309, in _ask
    a = evaluate(obj)
  File "/home/eward/se/sympy/core/expr.py", line 910, in _eval_is_extended_negative
    return self._eval_is_extended_positive_negative(positive=False)
  File "/home/eward/se/sympy/core/expr.py", line 875, in _eval_is_extended_positive_negative
    if self.is_extended_real is False:
  File "/home/eward/se/sympy/core/assumptions.py", line 266, in getit
    return _ask(fact, self)
  File "/home/eward/se/sympy/core/assumptions.py", line 321, in _ask
    _ask(pk, obj)
  File "/home/eward/se/sympy/core/assumptions.py", line 309, in _ask
    a = evaluate(obj)
  File "/home/eward/se/sympy/core/expr.py", line 862, in _eval_is_negative
    finite = self.is_finite
  File "/home/eward/se/sympy/core/assumptions.py", line 266, in getit
    return _ask(fact, self)
  File "/home/eward/se/sympy/core/assumptions.py", line 321, in _ask
    _ask(pk, obj)
  File "/home/eward/se/sympy/core/assumptions.py", line 321, in _ask
    _ask(pk, obj)
  File "/home/eward/se/sympy/core/assumptions.py", line 309, in _ask
    a = evaluate(obj)
  File "/home/eward/se/sympy/functions/special/gamma_functions.py", line 176, in _eval_is_real
    if intlike(x) and x <= 0:
  File "/home/eward/se/sympy/functions/special/gamma_functions.py", line 21, in intlike
    as_int(n, strict=False)
  File "/home/eward/se/sympy/core/compatibility.py", line 420, in as_int
    result = int(n)
  File "/home/eward/se/sympy/core/expr.py", line 294, in __int__
    r = self.round(2)
  File "/home/eward/se/sympy/core/expr.py", line 3642, in round
    return i.round(n) + S.ImaginaryUnit*r.round(n)
  File "/home/eward/se/sympy/core/expr.py", line 3642, in round
    return i.round(n) + S.ImaginaryUnit*r.round(n)
  File "/home/eward/se/sympy/core/expr.py", line 3642, in round
    return i.round(n) + S.ImaginaryUnit*r.round(n)
  [Previous line repeated 918 more times]
  File "/home/eward/se/sympy/core/expr.py", line 3635, in round
    if not pure_complex(x.n(2), or_real=True):
  File "/home/eward/se/sympy/core/evalf.py", line 1445, in evalf
    result = evalf(self, prec + 4, options)
  File "/home/eward/se/sympy/core/evalf.py", line 1312, in evalf
    r = rf(x, prec, options)
  File "/home/eward/se/sympy/core/evalf.py", line 564, in evalf_mul
    arg = evalf(arg, prec, options)
  File "/home/eward/se/sympy/core/evalf.py", line 1312, in evalf
    r = rf(x, prec, options)
  File "/home/eward/se/sympy/core/evalf.py", line 681, in evalf_pow
    re, im, re_acc, im_acc = evalf(base, prec + 5, options)
  File "/home/eward/se/sympy/core/evalf.py", line 1312, in evalf
    r = rf(x, prec, options)
  File "/home/eward/se/sympy/core/evalf.py", line 524, in evalf_add
    terms = [evalf(arg, prec + 10, options) for arg in v.args]
  File "/home/eward/se/sympy/core/evalf.py", line 524, in <listcomp>
    terms = [evalf(arg, prec + 10, options) for arg in v.args]
  File "/home/eward/se/sympy/core/evalf.py", line 1312, in evalf
    r = rf(x, prec, options)
  File "/home/eward/se/sympy/core/evalf.py", line 681, in evalf_pow
    re, im, re_acc, im_acc = evalf(base, prec + 5, options)
  File "/home/eward/se/sympy/core/evalf.py", line 1312, in evalf
    r = rf(x, prec, options)
  File "/home/eward/se/sympy/core/evalf.py", line 255, in evalf_im
    return get_complex_part(expr.args[0], 1, prec, options)
  File "/home/eward/se/sympy/core/evalf.py", line 237, in get_complex_part
    res = evalf(expr, workprec, options)
  File "/home/eward/se/sympy/core/evalf.py", line 1317, in evalf
    xe = x._eval_evalf(prec)
  File "/home/eward/se/sympy/core/function.py", line 603, in _eval_evalf
    return Expr._from_mpmath(v, prec)
  File "/home/eward/se/sympy/core/expr.py", line 415, in _from_mpmath
    im = Float._new(im, prec)*S.ImaginaryUnit
  File "/home/eward/se/sympy/core/decorators.py", line 91, in __sympifyit_wrapper
    return func(a, b)
  File "/home/eward/se/sympy/core/numbers.py", line 1313, in __mul__
    return Number.__mul__(self, other)
  File "/home/eward/se/sympy/core/decorators.py", line 91, in __sympifyit_wrapper
    return func(a, b)
  File "/home/eward/se/sympy/core/numbers.py", line 757, in __mul__
    return AtomicExpr.__mul__(self, other)
  File "/home/eward/se/sympy/core/decorators.py", line 91, in __sympifyit_wrapper
    return func(a, b)
  File "/home/eward/se/sympy/core/decorators.py", line 129, in binary_op_wrapper
    return func(self, other)
  File "/home/eward/se/sympy/core/expr.py", line 196, in __mul__
    return Mul(self, other)
  File "/home/eward/se/sympy/core/cache.py", line 94, in wrapper
    retval = cfunc(*args, **kwargs)
  File "/home/eward/se/sympy/core/numbers.py", line 1395, in __eq__
    if not self:
  File "/home/eward/se/sympy/core/numbers.py", line 1287, in __nonzero__
    return self._mpf_ != fzero
RecursionError: maximum recursion depth exceeded in comparison
```
