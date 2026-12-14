# 21385: solve returning nan with Piecewise

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21385](https://github.com/sympy/sympy/issues/21385) |
| **State** | open |
| **Labels** | `functions.elementary.piecewise`, `solvers.solve` |
| **Opened** | 2021-04-26 |
| **Updated** | 2021-07-26 |

## Body

```python
from sympy import *

x, a, C1 = symbols('x, a, C1')
f = Function('f')

eq = Eq(Piecewise(((x*exp((a - 1)*log(x)) - exp(a*log(x)))*f(x), (a > -oo) &
    (a < oo) & Ne(a, 0)), ((-a*log(x) + x*exp((a - 1)*log(x)))*f(x), True)) +
    Piecewise((a*f(x)*exp(a*log(x))/(a + 2) + x**2*exp(a*log(x))/(a + 2) +
    2*f(x)*exp(a*log(x))/( a + 2), Ne(a, -2)), (log(x) + f(x)/x**2, True)), C1)

pprint(solve(eq, f(x)))
```
We get:
```python
In [2]: eq
Out[2]: 
                                                                      ⎛⎧        a⋅log(x)    2  a⋅log(x)           a⋅log(x)            ⎞     
                                                                      ⎜⎪a⋅f(x)⋅ℯ           x ⋅ℯ           2⋅f(x)⋅ℯ                    ⎟     
⎛⎧⎛   (a - 1)⋅log(x)    a⋅log(x)⎞                                 ⎞   ⎜⎪──────────────── + ──────────── + ────────────────  for a ≠ -2⎟     
⎜⎪⎝x⋅ℯ               - ℯ        ⎠⋅f(x)  for a > -∞ ∧ a < ∞ ∧ a ≠ 0⎟   ⎜⎪     a + 2            a + 2            a + 2                  ⎟     
⎜⎨                                                                ⎟ + ⎜⎨                                                              ⎟ = C₁
⎜⎪⎛               (a - 1)⋅log(x)⎞                                 ⎟   ⎜⎪                           f(x)                               ⎟     
⎝⎩⎝-a⋅log(x) + x⋅ℯ              ⎠⋅f(x)          otherwise         ⎠   ⎜⎪                  log(x) + ────                     otherwise ⎟     
                                                                      ⎜⎪                             2                                ⎟     
                                                                      ⎝⎩                            x                                 ⎠     

In [3]: solve(eq, f(x))
Out[3]: 
⎡                                    ⎧                            2  a⋅log(x)                          ⎧⎛               2  a⋅log(x)⎞  -a⋅log(x)                                                            ⎤
⎢     ⎧ 2                            ⎪            -C₁⋅a - 2⋅C₁ + x ⋅ℯ                                  ⎪⎝C₁⋅a + 2⋅C₁ - x ⋅ℯ        ⎠⋅ℯ                                                                     ⎥
⎢     ⎪x ⋅(C₁ - log(x))  for a = -2  ⎪────────────────────────────────────────────────────  for a = 0  ⎪───────────────────────────────────────  for (a ≥ -∞ ∧ a < -2) ∨ (a > -2 ∧ a < 0) ∨ (a > 0 ∧ a < ∞)⎥
⎢nan, ⎨                            , ⎨ 2               a⋅log(x)                   a⋅log(x)           , ⎨                 a + 2                                                                             ⎥
⎢     ⎪      nan         otherwise   ⎪a ⋅log(x) - 2⋅a⋅ℯ         + 2⋅a⋅log(x) - 4⋅ℯ                     ⎪                                                                                                   ⎥
⎢     ⎩                              ⎪                                                                 ⎪                  nan                                            otherwise                         ⎥
⎣                                    ⎩                        nan                           otherwise  ⎩                                                                                                   ⎦
```

It seems those `nan`` shouldn't be there since all possible cases are covered in the first "row".

_Originally posted by @oscarbenjamin in https://github.com/sympy/sympy/pull/21124#discussion_r618720278_
