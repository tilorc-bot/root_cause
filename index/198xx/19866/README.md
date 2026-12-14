# 19866: Exponential equation with negative base with rational solution

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19866](https://github.com/sympy/sympy/issues/19866) |
| **State** | open |
| **Labels** | `solvers.solveset` |
| **Opened** | 2020-07-31 |
| **Updated** | 2026-12-11 |

## Body

I see exponential equation solving is not implemented for rationals for negative or complex bases
```python
from sympy import *

x = Symbol('x')

a = (-2*I)**2
b = (-2*I)**3

solveset(a**x - b, x, S.Rationals)
```

But it should be improved to give the solutions satisfying the diophantine problem like below
![image](https://user-images.githubusercontent.com/34944973/89060061-46d65800-d39d-11ea-9f1f-0cc42e0a2ce0.png)

```python
from sympy import *

n1, n2 = symbols('n1 n2', integer=True)

a = (-2*I)**2
b = (-2*I)**3
ratio = simplify(log(abs(a)) / log(abs(b)))
assert ratio.is_Rational
p, q = ratio.p, ratio.q

angle_a = cancel(arg(a) / pi)
angle_b = cancel(arg(b) / pi)
assert angle_a.is_Rational
assert angle_b.is_Rational

eqn = q*(2*n1 + angle_a) - p*(2*n2 + angle_b)
eqn = Poly(eqn, n1, n2)
coeff_n1 = eqn.coeff_monomial(n1)
coeff_n2 = eqn.coeff_monomial(n2)
coeff_const = eqn.coeff_monomial([0, 0])

_, _, gcd = gcdex(coeff_n1, coeff_n2)
assert (coeff_const % gcd) == 0
print(1/ratio)
```
