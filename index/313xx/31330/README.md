# 31330: `exp(p(x)).diff(x, n)`, where `n` is `1, 2, 3...100...`

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#31330](https://github.com/sympy/sympy/issues/31330) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-11-25 |
| **Updated** | 2026-11-25 |

## Body

Copied from this [comment](https://github.com/sympy/sympy/pull/31071#discussion_r4692248814).

---

This is a general approach to `exp(p(x)).diff(x,n)`:
```python
from math import comb
from sympy import Poly, exp, S

def exp_poly_diff(f, x, n):
    F = Poly(f, x)
    m = min(n, F.degree())

    if n == 0:
        return exp(f)
    if m < 1:
        return S.Zero

    derivatives = [F.diff((x, j)) for j in range(1, m + 1)]
    P = [F.one]

    for k in range(1, n + 1):
        q = F.zero
        for j in range(1, min(m, k) + 1):
            q += comb(k - 1, j - 1)*derivatives[j - 1]*P[k - j]
        P.append(q)

    return P[-1].as_expr()*exp(f)


>>> T=time();ok=exp_poly_diff(x**2 + 1,x, 100);time()-T
0.0629425048828125
```
