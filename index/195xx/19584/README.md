# 19584: is_constant incorrectly reports False

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19584](https://github.com/sympy/sympy/issues/19584) |
| **State** | open |
| **Labels** | `polys` |
| **Opened** | 2020-06-18 |
| **Updated** | 2020-06-18 |

## Body

From #19576,
```python
>>> expr = (9*x + sqrt(3))/(3*sqrt(3)*x + 1)
>>> expr.is_constant
False
```
but 
```python
s = solve(minpoly(expr), x)
v = set([expr.subs(x, i) for i in s])
if len(v) == 1:
    print (v.pop().is_constant)
else:
    print (False)
```
gives True. Using the `extension=True` option to `cancel` also reduces this to a constant:
```python
>>> cancel(expr,extension=True)
sqrt(3)
```
I'm not sure if there would be cases where the expression could be constant but the `extension=True` would fail.

I suspect that the false conclusion comes after evaluating `expr._random()` and comparing this float to the value obtained when using an integer for `x`.
