# 8266: Sum((-1)**(n+1)/log(n+1), (n, 1, oo)).n() and very long calculation time and SYMPY_USE_CACHE

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#8266](https://github.com/sympy/sympy/issues/8266) |
| **State** | open |
| **Labels** | `concrete`, `series` |
| **Opened** | 2014-10-17 |
| **Updated** | 2019-03-24 |

## Body

SYMPY_USE_CACHE=yes

and

```
Sum((-1)**(n+1)/log(n+1), (n, 1, oo)).n()
```

In master very long calculation time.

VS

SYMPY_USE_CACHE=no

and

```
Sum((-1)**(n+1)/log(n+1), (n, 1, oo)).n()
```

result with use_cache='no':

``` python
return (-self).is_positive
  File "sympy/sympy/core/assumptions.py", line 221, in getit
    return _ask(fact, self)
  File "sympy/sympy/core/assumptions.py", line 276, in _ask
    _ask(pk, obj)
  File "sympy/sympy/core/assumptions.py", line 276, in _ask
    _ask(pk, obj)
  File "sympy/sympy/core/assumptions.py", line 264, in _ask
    a = evaluate(obj)
  File "sympy/sympy/core/mul.py", line 1140, in _eval_is_negative
    return (-self).is_positive
  File "sympy/sympy/core/assumptions.py", line 221, in getit
    return _ask(fact, self)
  File "sympy/sympy/core/assumptions.py", line 276, in _ask
    _ask(pk, obj)
  File "sympy/sympy/core/assumptions.py", line 264, in _ask
    a = evaluate(obj)
  File "sympy/sympy/core/mul.py", line 1140, in _eval_is_negative
    return (-self).is_positive
  File "sympy/sympy/core/assumptions.py", line 221, in getit
    return _ask(fact, self)
  File "sympy/sympy/core/assumptions.py", line 276, in _ask
    _ask(pk, obj)
  File "sympy/sympy/core/assumptions.py", line 276, in _ask
    _ask(pk, obj)
  File "sympy/sympy/core/assumptions.py", line 276, in _ask
    _ask(pk, obj)
  File "sympy/sympy/core/assumptions.py", line 276, in _ask
    _ask(pk, obj)
  File "sympy/sympy/core/assumptions.py", line 264, in _ask
    a = evaluate(obj)
  File "sympy/sympy/core/mul.py", line 1167, in _eval_is_even
    is_integer = self.is_integer
  File "sympy/sympy/core/assumptions.py", line 221, in getit
    return _ask(fact, self)
  File "sympy/sympy/core/assumptions.py", line 264, in _ask
    a = evaluate(obj)
  File "sympy/sympy/core/mul.py", line 998, in _eval_is_integer
    is_rational = self.is_rational
  File "sympy/sympy/core/assumptions.py", line 221, in getit
    return _ask(fact, self)
  File "sympy/sympy/core/assumptions.py", line 276, in _ask
    _ask(pk, obj)
  File "sympy/sympy/core/assumptions.py", line 276, in _ask
    _ask(pk, obj)
  File "sympy/sympy/core/assumptions.py", line 276, in _ask
    _ask(pk, obj)
  File "sympy/sympy/core/assumptions.py", line 276, in _ask
    _ask(pk, obj)
  File "sympy/sympy/core/assumptions.py", line 276, in _ask
    _ask(pk, obj)
  File "sympy/sympy/core/assumptions.py", line 264, in _ask
    a = evaluate(obj)
  File "sympy/sympy/core/mul.py", line 1140, in _eval_is_negative
    return (-self).is_positive
  File "sympy/sympy/core/expr.py", line 99, in __neg__
    return Mul(S.NegativeOne, self)
  File "sympy/sympy/core/operations.py", line 41, in __new__
    c_part, nc_part, order_symbols = cls.flatten(args)
  File "sympy/sympy/core/mul.py", line 284, in flatten
    neg1e += S.Half
  File "sympy/sympy/core/numbers.py", line 1647, in __add__
    return Rational.__add__(self, other)
  File "sympy/sympy/core/decorators.py", line 77, in __sympifyit_wrapper
    return func(a, b)
  File "sympy/sympy/core/numbers.py", line 1205, in __add__
    return Rational(self.p*other.q + self.q*other.p, self.q*other.q)
  File "sympy/sympy/core/numbers.py", line 1096, in __new__
    p = Rational(p)
  File "sympy/sympy/core/numbers.py", line 1084, in __new__
    if isinstance(p, fractions.Fraction):
  File "/Users/admin/workspace/kr/env/lib/python2.7/abc.py", line 132, in __instancecheck__
    if subclass is not None and subclass in cls._abc_cache:
  File "/Users/admin/workspace/kr/env/lib/python2.7/_weakrefset.py", line 70, in __contains__
    wr = ref(item)
```

