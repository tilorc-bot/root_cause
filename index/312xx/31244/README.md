# 31244: EllipticCurve truncates rational discriminants and misclassifies nonsingular curves

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#31244](https://github.com/sympy/sympy/issues/31244) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-11-22 |
| **Updated** | 2026-11-22 |

## Body

```python
>>> from sympy import Rational
>>> from sympy.ntheory.elliptic_curve import EllipticCurve
>>> E = EllipticCurve(Rational(1, 8), 0)
>>> E.discriminant, E.is_singular
(0, True)
```

The expected result is `(-1/8, False)`. The curve $y^2=x^3+x/8$ has discriminant $-64(1/8)^3=-1/8$.

`discriminant` converts the exact value to `int`, so `is_singular` tests the truncated zero. [Source](https://github.com/sympy/sympy/blob/bcf9f79d0fa0435b853d98e405810234d3fff2ee/sympy/ntheory/elliptic_curve.py#L211-L218)

Reproduced on SymPy 1.14.0 and `master` at `bcf9f79`.
