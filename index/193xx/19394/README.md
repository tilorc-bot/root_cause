# 19394: parse_expr: TypeError as_coeff_Mul() missing 1 required positional argument: 'self'

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19394](https://github.com/sympy/sympy/issues/19394) |
| **State** | open |
| **Labels** | `parsing` |
| **Opened** | 2020-05-22 |
| **Updated** | 2020-08-12 |

## Body

`parse_expr` raises this error when trying to parse a simple expression:

```
~\Anaconda3\lib\site-packages\sympy\core\mul.py in flatten(cls, seq)
    198             assert not a is S.One
    199             if not a.is_zero and a.is_Rational:
--> 200                 r, b = b.as_coeff_Mul()
    201                 if b.is_Add:
    202                     if r is not S.One:  # 2-arg hack

TypeError: as_coeff_Mul() missing 1 required positional argument: 'self'
```

## Recreation of Error
I encountered this when trying to define a system of differential equations, though it doesn't have much to do with the nature of the equations. Simpy should be able to handle these sorts of expressions quite simply. 

```python
from sympy.parsing.sympy_parser import parse_expr

dSdt = "-1 * beta * s * i"
dIdt = "beta * s * i - nu * i"
dRdt = "nu * i"

parse_expr(dSdt)
```
