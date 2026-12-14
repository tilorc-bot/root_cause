# 31417: ntheory: EllipticCurve.torsion_points() misses torsion points on general Weierstrass curves (candidate generation)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#31417](https://github.com/sympy/sympy/issues/31417) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-11-29 |
| **Updated** | 2026-11-29 |

## Body


#### Summary

On curves in general Weierstrass form (`a1`, `a2` or `a3` nonzero), `torsion_points()` can
**miss true torsion points**, independently of the wrong orders reported in #31160 (fix in
progress in #31176). The candidates are generated with Nagell–Lutz for the short form
`y^2 = x^3 + a x + b` (`y = 0`, or `y^2` dividing the discriminant), which does not apply to a
general model. #31296 mentions this limitation and notes that no separate issue tracks it; this
is that issue.

#### Reproducer (SymPy 1.14.0)

```python
from sympy.ntheory.elliptic_curve import EllipticCurve

# y^2 - 2xy + 2y = x^3 + 4x, i.e. [a1, a2, a3, a4, a6] = [-2, 0, 2, 4, 0]
E = EllipticCurve(4, 0, a1=-2, a2=0, a3=2)
print(E.torsion_points())        # [O, (0, 0)]

P = E(0, -2)                     # on the curve: 4 + 0 - 4 = 0
print(P.order())                 # oo
```

The torsion subgroup is cyclic of order 3, `{O, (0, 0), (0, -2)}`:

- `-(x, y) = (x, -y - a1*x - a3)`, so `-(0, 0) = (0, -2)`; the two points are inverses, and a
  subgroup containing `(0, 0)` must contain `(0, -2)`.
- PARI/GP agrees: `E = ellinit([-2, 0, 2, 4, 0]); elltors(E)` gives `[3, [3], [[0, 0]]]`, and
  `ellorder(E, [0, -2])` gives `3`.

(The order of `P` is also wrong here, `oo` instead of 3; that part is #31160. Even with
correct orders, `(0, -2)` is never a candidate, because candidate generation assumes the short
form.)

#### Expected

`[O, (0, 0), (0, -2)]` (or the same points in SymPy's order).

#### Suggested fix

Generate candidates on an integral short Weierstrass model and map them back: with
`b2 = a1^2 + 4 a2`, `b4 = a1 a3 + 2 a4`, `b6 = a3^2 + 4 a6`, the change of variables
`X = 36 x + 3 b2`, `Y = 108 (2 y + a1 x + a3)` gives `Y^2 = X^3 - 27 c4 X - 54 c6`, to which
Nagell–Lutz applies; torsion points correspond one to one. Alternatively, test candidates
by their order with the corrected group law of #31176.

#### More examples

| `[a1, a2, a3, a4, a6]` | `torsion_points()` (1.14.0) | Correct (PARI `elltors`) |
| --- | --- | --- |
| `[-2, 0, 2, 4, 0]` | `O, (0, 0)` | `O, (0, 0), (0, -2)` |
| `[-2, -1, 0, -5, -3]` | `O, (-1, 0), (3, 0)` | `O` (#31160: the two have infinite order) |
| `[2, 0, 2, -1, 0]` | `O, (-1, 0), (0, 0), (1, 0)` | `O, (-1, 0)` |

Found while comparing with PARI/GP for ER2 (a Python-superset language for mathematics).

