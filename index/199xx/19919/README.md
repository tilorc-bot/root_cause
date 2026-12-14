# 19919: Inconsistent handling of builtin floats w.r.t. arithmetic (subtraction, ...)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19919](https://github.com/sympy/sympy/issues/19919) |
| **State** | open |
| **Labels** | `Wrong Result`, `core.evalf`, `core.numbers` |
| **Opened** | 2020-08-07 |
| **Updated** | 2021-07-02 |

## Body

When mixing a builtin float and a `Rational` in subtraction we have the following results:
```python
>>> 0.1 - Rational(1,10)
0
>>> Rational(1,10) - 0.1
0
>>> type(_)
<class 'sympy.core.numbers.Zero'>
```
This looks like an exact result. But the exact result is:
```python
>>> Rational(0.1) - Rational(1,10)
1/180143985094819840
```
With multiplication one gets a different result type when mixing a builtin float and a `Rational`:
```python
>>> Rational(10) * 0.1
1.00000000000000
>>> type(_)
<class 'sympy.core.numbers.Float'>
```
This looks ok to me. Shouldn't have the substraction of a builtin float and a `Rational` also have the result type `<class 'sympy.core.numbers.Float'>`?
