# 20701: Weird behaviour of sympy.core.numbers.Float in sympy 1.7.1

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20701](https://github.com/sympy/sympy/issues/20701) |
| **State** | open |
| **Labels** | `core.numbers` |
| **Opened** | 2020-12-30 |
| **Updated** | 2021-01-10 |

## Body

I discovered a weird behaviour of sympy's Float class today. I updated to the current version 1.7.1 of sympy and reproduced the issue. I compute an expression that should evaluate to zero (or close to zero considering rounding error). Then I use the result to perform a computation of the form `a + l * b`, where `a` and `b` are vectors and `l` is the evaluated expression of sympy's Float type. Given that `l` is zero (or extremely close to zero), one would expect the result of the expression to be `a`, however a zero vector is produced.

Code:

```python
>>> from sympy import symbols, Float, Matrix
>>> x, y = symbols("x y")
>>> l = 3*x + 3*y - 15
>>> l = l.evalf(subs={x: 7, y: -2})
>>> l, type(l)
(0.e-124, <class 'sympy.core.numbers.Float'>)

>>> a = Matrix([[1], [1]])
>>> b = Matrix([[2], [2]])
>>> a + l * b
Matrix([
[0.e+0],
[0.e+0]])
```
The expression evaluates to a zero vector but should actually evaluate to `a` (or something extremely close). Here's the result of `l*b`:
```python
>>> l * b
Matrix([
[0.e-123],
[0.e-123]])
```
I resolved my problem by using `.subs()` (instead of using `.evalf()`) that produces exactly zero. However I still can't explain the result of the vector addition.
