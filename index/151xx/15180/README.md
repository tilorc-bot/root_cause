# 15180: collect() fails in trivial situation

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#15180](https://github.com/sympy/sympy/issues/15180) |
| **State** | open |
| **Labels** | `core`, `simplify` |
| **Opened** | 2018-09-01 |
| **Updated** | 2020-12-25 |

## Body

Dear All,

My system: Mac OS High Sierra, Python 3.7, SymPy 1.2
collect() fails in trivial situation: TypeError: Mix of Matrix and Scalar symbols

```
import sympy as sy
a = sy.MatrixSymbol("a", 10, 10)
b = sy.MatrixSymbol("b", 10, 10)
sy.collect(a + a, a)       # ok
sy.collect(a + b, a)       # error ???
```

```
Traceback (most recent call last):

  File "<ipython-input-10-d413642b2529>", line 1, in <module>
    sy.collect(a + b, a)

  File "/usr/local/lib/python3.7/site-packages/sympy/simplify/radsimp.py", line 395, in collect
    disliked += product

  File "/usr/local/lib/python3.7/site-packages/sympy/core/numbers.py", line 2088, in __add__
    return Rational.__add__(self, other)

  File "/usr/local/lib/python3.7/site-packages/sympy/core/decorators.py", line 91, in __sympifyit_wrapper
    return func(a, b)

  File "/usr/local/lib/python3.7/site-packages/sympy/core/numbers.py", line 1594, in __add__
    return Number.__add__(self, other)

  File "/usr/local/lib/python3.7/site-packages/sympy/core/decorators.py", line 91, in __sympifyit_wrapper
    return func(a, b)

  File "/usr/local/lib/python3.7/site-packages/sympy/core/numbers.py", line 654, in __add__
    return AtomicExpr.__add__(self, other)

  File "/usr/local/lib/python3.7/site-packages/sympy/core/decorators.py", line 91, in __sympifyit_wrapper
    return func(a, b)

  File "/usr/local/lib/python3.7/site-packages/sympy/core/decorators.py", line 131, in binary_op_wrapper
    return f(self)

  File "/usr/local/lib/python3.7/site-packages/sympy/matrices/expressions/matexpr.py", line 24, in __sympifyit_wrapper
    return func(a, b)

  File "/usr/local/lib/python3.7/site-packages/sympy/core/decorators.py", line 132, in binary_op_wrapper
    return func(self, other)

  File "/usr/local/lib/python3.7/site-packages/sympy/matrices/expressions/matexpr.py", line 95, in __radd__
    return MatAdd(other, self).doit()

  File "/usr/local/lib/python3.7/site-packages/sympy/matrices/expressions/matadd.py", line 36, in __new__
    validate(*args)

  File "/usr/local/lib/python3.7/site-packages/sympy/matrices/expressions/matadd.py", line 67, in validate
    raise TypeError("Mix of Matrix and Scalar symbols")

**TypeError: Mix of Matrix and Scalar symbols**
```
