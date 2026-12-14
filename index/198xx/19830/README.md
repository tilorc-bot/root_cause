# 19830: Abs(z)**2 should be simplified to `z*conjugate(z)`

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19830](https://github.com/sympy/sympy/issues/19830) |
| **State** | open |
| **Labels** | `simplify` |
| **Opened** | 2020-07-24 |
| **Updated** | 2020-07-29 |

## Body

This affects simplification in #19827:
```python
>>> from sympy import *
>>> z = symbols('z', real=False)
>>> az2 = Abs(z)**2
>>> zzc = z*conjugate(z)

# sympy doesn't know these are equal
>>> Eq(z*conjugate(z), Abs(z)**2).simplify()
Eq(z*conjugate(z), Abs(z)**2)

# but works it out if defined componentwise
>>> x, y = symbols('x y', real=True)
>>> q = x + y*I
>>> Eq(q*conjugate(q), Abs(q)**2).simplify()
True

# which means trig identities apply to the latter but not the former:
>>> (Abs(sin(q))**2 + Abs(cos(q))**2).simplify()
cosh(2*y)  # great
>>> (Abs(sin(z))**2 + Abs(cos(z))**2).simplify()
Abs(sin(z))**2 + Abs(cos(z))**2  # fail

# manually converting `Abs(z)**2` to `z*conjugate(z)` lets the trig simplification jump in:
>>> (sin(z)*conjugate(sin(z)) + cos(z)*conjugate(cos(z))).simplify()
cos(z - conjugate(z))
```




