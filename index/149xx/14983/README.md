# 14983: Incorrect Eq reduction that leads to wrong expression

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14983](https://github.com/sympy/sympy/issues/14983) |
| **State** | open |
| **Labels** | `logic` |
| **Opened** | 2018-07-27 |
| **Updated** | 2019-04-23 |

## Body

It seems like the boolean And/Or function do not work properly with functions (like ITE) with a equality test.  For instance:

```python
>>> import sympy
>>> sympy.sympify('Or(x, ITE(a, b, c) == 1)')
x
>>> sympy.sympify('Or(x, ITE(a, b, c) == 1, y)')
x | y
>>> sympy.sympify('Or(x, Eq(ITE(a, b, c), 1), y)')
x | y
```
It seems like it would drop the function call, which would result in a serious logical error.

The behavior is somewhat erratic imho:

```python
>>> sympy.sympify('Or(x, Eq(func(a), 1), y)')
x | y | Eq(func(a), 1)
>>> sympy.sympify('Or(x, Eq(func(a, b, c), 1), y)')
x | y | Eq(func(a, b, c), 1)
>>> sympy.sympify('Or(x, Eq(where(a, b, c), 1), y)')
x | y | Eq(where(a, b, c), 1)
>>> sympy.sympify('Or(x, Eq(where(a, b, c), true), y)')
x | y
```
(NOte that the last case is necessary sometimes when b and c are actually boolean column and (where/ITE) and the new boolean checking would make just having where(a, b, c) (without the Eq() failed) due to type checking.

I'm upgrading from the 0.7.* series and this behavior used to work fine.  I'm using sympy 1.2 on Python 2.7/Linux.

