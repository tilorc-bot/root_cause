# 17262: Recursion error: (2*sin(1)/(exp(-I) + exp(I))).round()

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17262](https://github.com/sympy/sympy/issues/17262) |
| **State** | open |
| **Labels** | `core` |
| **Opened** | 2019-07-25 |
| **Updated** | 2019-07-27 |

## Body

```
>>> e = 2*sin(1)/(exp(-I) + exp(I))
>>> print(e.round())
Traceback (most recent call last):
  File "testing.py", line 272, in <module>
    print(i.round())
  File "/home/e/se2/sympy/core/expr.py", line 3536, in round
    return i.round(n) + S.ImaginaryUnit*r.round(n)
  File "/home/e/se2/sympy/core/expr.py", line 3536, in round
    return i.round(n) + S.ImaginaryUnit*r.round(n)
  File "/home/e/se2/sympy/core/expr.py", line 3536, in round
    return i.round(n) + S.ImaginaryUnit*r.round(n)
  [Previous line repeated 969 more times]
  File "/home/e/se2/sympy/core/expr.py", line 3529, in round
    if not pure_complex(x.n(2), or_real=True):
  File "/home/e/se2/sympy/core/evalf.py", line 1465, in evalf
    return re + im*S.ImaginaryUnit
  File "/home/e/se2/sympy/core/decorators.py", line 91, in __sympifyit_wrapper
    return func(a, b)
  File "/home/e/se2/sympy/core/numbers.py", line 1314, in __mul__
    return Number.__mul__(self, other)
  File "/home/e/se2/sympy/core/decorators.py", line 91, in __sympifyit_wrapper
    return func(a, b)
  File "/home/e/se2/sympy/core/numbers.py", line 758, in __mul__
    return AtomicExpr.__mul__(self, other)
  File "/home/e/se2/sympy/core/decorators.py", line 91, in __sympifyit_wrapper
    return func(a, b)
  File "/home/e/se2/sympy/core/decorators.py", line 129, in binary_op_wrapper
    return func(self, other)
  File "/home/e/se2/sympy/core/expr.py", line 192, in __mul__
    return Mul(self, other)
  File "/home/e/se2/sympy/core/cache.py", line 94, in wrapper
    retval = cfunc(*args, **kwargs)
  File "/home/e/se2/sympy/core/numbers.py", line 1393, in __eq__
    other = _sympify(other)
  File "/home/e/se2/sympy/core/sympify.py", line 422, in _sympify
    return sympify(a, strict=True)
  File "/home/e/se2/sympy/core/sympify.py", line 266, in sympify
    if a in sympy_classes:
  File "/home/e/se2/sympy/core/numbers.py", line 1485, in __hash__
    return super(Float, self).__hash__()
  File "/home/e/se2/sympy/core/numbers.py", line 810, in __hash__
    return super(Number, self).__hash__()
RecursionError: maximum recursion depth exceeded while calling a Python object
```

Can be manifested in various ways:

```
>>> e = -I*pi*(-exp(-I) + exp(I))/(exp(-I) + exp(I))
>>> print(exp(e))
...
```

```
>>> f = sech(pi/cot(1))
>>> print(f.rewrite(exp))
...
```

```
>>> g = x - sech(pi/cot(1))
>>> print(simplify(g))
...
```
