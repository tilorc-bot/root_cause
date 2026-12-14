# 13961: nonlinsolve returns duplicate solution

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#13961](https://github.com/sympy/sympy/issues/13961) |
| **State** | open |
| **Labels** | `Could Close`, `Easy to Fix`, `solvers.solveset` |
| **Opened** | 2018-01-19 |
| **Updated** | 2026-12-09 |

## Body

```python
In [20]: V = (ax, bx, cx, gx, jx, lx, mx, nx, q) = symbols('ax bx cx gx jx lx mx nx q')

In [21]: S = (ax*q - lx*q - mx, ax - gx*q - lx, bx*q**2 + cx*q - jx*q - nx, q*(-ax*q + lx*q + mx), q*(-ax + gx*q + lx))

In [22]: nonlinsolve(S, *V)
---------------------------------------------------------------------------
AttributeError                            Traceback (most recent call last)
<ipython-input-22-a271339e68bf> in <module>()
~/src/sympy/sympy/core/mul.py in flatten(cls, seq)
    343                     # try to combine last terms: a  * a   ->  a
    344                     o1 = nc_part.pop()
--> 345                     b1, e1 = o1.as_base_exp()
    346                     b2, e2 = o.as_base_exp()
    347                     new_exp = e1 + e2

AttributeError: 'EmptySet' object has no attribute 'as_base_exp'
```
