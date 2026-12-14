# 24032: Strange behavior with Sum and Derivative 

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#24032](https://github.com/sympy/sympy/issues/24032) |
| **State** | open |
| **Labels** | `concrete`, `matrices`, `matrices.expressions` |
| **Opened** | 2022-09-08 |
| **Updated** | 2022-09-22 |

## Body

I'm having trouble understanding this behavior: 

```python
from sympy import *
F = IndexedBase("F")
i, k, P = symbols("i, k, P")
s = Sum(Derivative(F[i], P), (i, 0, k-1))
print(s)
# out: Sum(Derivative(F[i], P), (i, 0, k - 1))

m = Matrix([1, P, -2 * P, P**2])
v = s.subs({k: len(m), F: m})
print(v)
# out:
# Sum(Derivative(Matrix([
# [   1],
# [   P],
# [-2*P],
# [P**2]])[i], P), (i, 0, 3))
```

Now, I would like to evaluate `v`. The following produces the wrong result:

```python
print(v.doit())
# out: 0
```

The following produces the correct result:

```python
print(v.doit(deep=False))
# out: Derivative(1, P) + Derivative(-2*P, P) + Derivative(P, P) + Derivative(P**2, P)

print(v.doit(deep=False).doit())
# 2*P - 1
```

Why is `v.doit()` producing the wrong result?
