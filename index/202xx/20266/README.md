# 20266: Inconsistent behavior in evaluation of the absolute value

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20266](https://github.com/sympy/sympy/issues/20266) |
| **State** | open |
| **Labels** | `functions` |
| **Opened** | 2020-10-15 |
| **Updated** | 2020-11-01 |

## Body

It seems like there's a bug in how the absolute value is evaluated.

```python
>>> x = symbols('x', real=True)
>>> y = symbols('y', real=True)
>>> Abs(x*y)
Abs(x*y)
>>> Abs(x**2*y)
x**2*Abs(y)
>>> Abs(x**3*y**3)
x**2*y**2*Abs(x)*Abs(y)
```
I would expect`Abs(x*y)` to evaluate to `Abs(x)*Abs(y)`.
