# 18603: AttributeError: 'dict' object has no attribute 'is_Integer' from equals

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#18603](https://github.com/sympy/sympy/issues/18603) |
| **State** | open |
| **Labels** | `solvers.solve` |
| **Opened** | 2020-02-07 |
| **Updated** | 2020-02-07 |

## Body

```
>>> print(expr)
-M**2/(3*(-M**3)**(1/3)*(-1/2 - sqrt(3)*I/2)) + M/3 - (-M**3)**(1/3)*(-1/2 - sqrt(3)*I/2)/3
>>> expr.equals(0)
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
  File "./sympy/core/expr.py", line 765, in equals
    constant = diff.is_constant(simplify=False, failing_number=True)
  File "./sympy/core/expr.py", line 691, in is_constant
    if b is not None and b is not S.NaN and b.equals(a) is False:
  File "./sympy/core/expr.py", line 817, in equals
    if all(si.is_Integer for si in sol):
  File "./sympy/core/expr.py", line 817, in <genexpr>
    if all(si.is_Integer for si in sol):
AttributeError: 'dict' object has no attribute 'is_Integer'
```
