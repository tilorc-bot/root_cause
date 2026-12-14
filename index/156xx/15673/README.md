# 15673: Wrong results. (Limit, Integral, sphere(Space polar coordinates))

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#15673](https://github.com/sympy/sympy/issues/15673) |
| **State** | open |
| **Labels** | `Wrong Result`, `functions.elementary.piecewise`, `limits`, `series` |
| **Opened** | 2018-12-20 |
| **Updated** | 2019-04-03 |

## Body

```python
p = symbols('p')
alpha = symbols('α', positive=True)
pprint(Limit(4 * pi * p ** (-alpha) * (p ** 3 - p ** alpha) / (alpha - 3), p, 0))
```
```
     ⎛     -α ⎛ 3    α⎞⎞
     ⎜4⋅π⋅p  ⋅⎝p  - p ⎠⎟
 lim ⎜─────────────────⎟
p─→0⁺⎝      α - 3      ⎠
```
```python
pprint(Limit(4 * pi * p ** (-alpha) * (p ** 3 - p ** alpha) / (alpha - 3), p, 0).doit())
```
```
-4⋅π 
─────
α - 3
```

but correct results are:
```
-4⋅π 
─────  (0 < α < 3)
α - 3


oo  (α > 3)
```

[My Step-by-Step Solution](https://www.mkamimura.com/2018/12/python_0.html)
