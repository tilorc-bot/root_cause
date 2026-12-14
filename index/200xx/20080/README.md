# 20080: simplifications on combined (in)equalities

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20080](https://github.com/sympy/sympy/issues/20080) |
| **State** | open |
| **Labels** | `simplify` |
| **Opened** | 2020-09-14 |
| **Updated** | 2020-09-27 |

## Body

`simplify` can do a few simplifications on combined (in)equalities over the reals:
```python
>>> from sympy import *
>>> x = Symbol('x', real=True)
>>> simplify((x <= 4) & ((x**2 - 4*x <= 0) & (Eq(x, 1) | Eq(x, -8)) | (x**2 - 4*x >= 0) & (Eq(x, 1) | Eq(x, -8))))
(x <= 4) & (Eq(x, -8) | Eq(x, 1)) & ((x**2 - 4*x >= 0) | (x**2 - 4*x <= 0))
```
But it gets stuck quickly. The above expression could be further simplified to `Eq(x, -8) | Eq(x, 1)`.

Systematically trying simple combinations of (in)equalities, it seems expressions with `Or` can be better simplified than expressions with `And`; and many obvious simplifications are not done (see the expressions with `# would expect ...`):
```python
>>> Or(x > 0, x <= 0)
True
>>> And(x > 0, x <= 0)
False
>>> Or(x >= 0, x <= 0)
(x >= 0) | (x <= 0)
>>> simplify((x >= 0) | (x <= 0))
True
>>> simplify((x >= 0) | (x <= 1)) # would expect 'True'
(x >= 0) | (x <= 1)
>>> simplify((x > 0) & (x < 0)) # would expect 'False'
(x > 0) & (x < 0)
>>> simplify((x <= 0) | (x <= 1))
x <= 1
>>> simplify((x <= 0) & (x <= 1)) # would expect 'x <= 0'
(x <= 0) & (x <= 1)
>>> simplify((x >= 0) & (x <= 0)) # would expect 'Eq(x, 0)'
(x >= 0) & (x <= 0)
>>> simplify(x**2 >= 0)
True
>>> simplify(x**2 < 0)
False
>>> simplify(x**2 <= 0) # would expect 'Eq(x, 0)'
x**2 <= 0
>>> simplify(x**2 + 2*x + 1 >= 0) # would expect 'True'
x**2 + 2*x >= -1
>>> simplify(factor(x**2 + 2*x + 1) >= 0)
True
>>> simplify(x**2 - x >= 0) # would expect '(x <= 0) | (x >= 1)'
x**2 - x >= 0
>>> 0 <= x <= 1 # would expect '(x >= 0) & (x <= 1)'
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
  File "C:\Python36\lib\site-packages\sympy\core\relational.py", line 384, in __nonzero__
    raise TypeError("cannot determine truth value of Relational")
TypeError: cannot determine truth value of Relational
>>> Eq(x, 0) | (x > 0)
Eq(x, 0) | (x > 0)
>>> simplify(Eq(x, 0) | (x > 0))
x >= 0
```
