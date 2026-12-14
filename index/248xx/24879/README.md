# 24879: Integral and limit fail with hyper: 'TupleArg' object has no attribute 'as_leading_term'

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#24879](https://github.com/sympy/sympy/issues/24879) |
| **State** | open |
| **Labels** | `limits` |
| **Opened** | 2023-03-08 |
| **Updated** | 2024-01-10 |

## Body

This fails:
```python
In [10]: integrate(1/sqrt(1+x**3),(x,-1,oo))
...
AttributeError: 'TupleArg' object has no attribute 'as_leading_term'
> /home/oscar/current/sympy/sympy.git/sympy/core/function.py(796)<listcomp>()
    794         """
    795         from sympy.series.order import Order
--> 796         args = [a.as_leading_term(x, logx=logx) for a in self.args]
    797         o = Order(1, x)
    798         if any(x in a.free_symbols and o.contains(a) for a in args):
```
This comes from trying to compute the limit of the antiderivative:
```python
In [11]: integrate(1/sqrt(1+x**3), x)
Out[11]: 
          ┌─  ⎛1/3, 1/2 │  3  ⅈ⋅π⎞
x⋅Γ(1/3)⋅ ├─  ⎜         │ x ⋅ℯ   ⎟
         2╵ 1 ⎝  4/3    │        ⎠
──────────────────────────────────
             3⋅Γ(4/3)             

In [12]: integrate(1/sqrt(1+x**3), x).limit(x, oo)
...
AttributeError: 'TupleArg' object has no attribute 'as_leading_term'
```
A simple example shows the basic problem:
```python
In [13]: h = hyper((x, y), (z,), 1/t)

In [14]: h
Out[14]: 
 ┌─  ⎛x, y │ 1⎞
 ├─  ⎜     │ ─⎟
2╵ 1 ⎝ z   │ t⎠

In [15]: h.as_leading_term(t)
...
AttributeError: 'TupleArg' object has no attribute 'as_leading_term'
```
The problem is that the main `.as_leading_term` method assumes that it can be applied to any args but the args themselves might not be Expr.
