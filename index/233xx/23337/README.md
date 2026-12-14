# 23337: Spurious I*pi in improper definite integral

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23337](https://github.com/sympy/sympy/issues/23337) |
| **State** | open |
| **Labels** | `integrals`, `integrals.definite` |
| **Opened** | 2022-04-08 |
| **Updated** | 2022-04-10 |

## Body

The problem here is the `I*pi` in this integral:
```python
In [57]: integrate(f, (x, 1, 3))
Out[57]: -∞ - ⅈ⋅π
``` 
The antiderivative has a log term that gives an `I*pi` for `x<3`:
```python
In [50]: f = 1/(x-3)

In [51]: F = integrate(f, x)

In [52]: F
Out[52]: log(x - 3)

In [53]: F.subs(x, 1)
Out[53]: log(2) + ⅈ⋅π
```
If this antiderivative is used to compute an integral where both limits are less than 3 then the term cancels:
```python
In [54]: integrate(f, (x, 1, 2))
Out[54]: -log(2)

In [55]: F.subs(x, 2) - F.subs(x, 1)
Out[55]: -log(2)
```
If the upper limit is 3 though then `F(3)` is computed as something like `limit(F(b), b, 3, '-')`:
```python
In [56]: F.limit(x, 3, '-')
Out[56]: -∞
```
Since limit removes the `I*pi` it doesn't cancel in the definite integral:
```python
In [57]: integrate(f, (x, 1, 3))
Out[57]: -∞ - ⅈ⋅π
``` 
Probably the fundamental theorem of calculus should be applied here as `limit(F(b) - F(1), b, 3, '-')` so that the `I*pi` cancels before taking the limit:
```python
In [58]: b = symbols('b')

In [59]: (F.subs(x, b) - F.subs(x, 1))
Out[59]: log(b - 3) - log(2) - ⅈ⋅π

In [60]: (F.subs(x, b) - F.subs(x, 1)).limit(b, 3, '-')
Out[60]: -∞
```
