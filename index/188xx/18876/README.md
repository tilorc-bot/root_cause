# 18876: subs of a FiniteSet should yield a new FiniteSet

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#18876](https://github.com/sympy/sympy/issues/18876) |
| **State** | open |
| **Labels** | `sets` |
| **Opened** | 2020-03-15 |
| **Updated** | 2021-09-12 |

## Body

```
f=2*x**3-3*x**2-6*x+10
sp=solveset(diff(f))
f.subs(x,sp)
```
Desired behaviour: `Finiteset(-3*(1/2 - sqrt(5)/2)**2 + 2*(1/2 - sqrt(5)/2)**3 + 3*sqrt(5) + 7
-3*(1/2 + sqrt(5)/2)**2 - 3*sqrt(5) + 7 + 2*(1/2 + sqrt(5)/2)**3)`

Actual behaviour: unhelpful traceback culminating in:
```
AttributeError: 'FiniteSet' object has no attribute 'as_coeff_Mul'
```

