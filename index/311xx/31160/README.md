# 31160: ntheory: EllipticCurvePoint.order() returns wrong orders and corrupts EllipticCurve.torsion_points()

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#31160](https://github.com/sympy/sympy/issues/31160) |
| **State** | open |
| **Labels** | `Wrong Result`, `ntheory` |
| **Opened** | 2026-11-17 |
| **Updated** | 2026-11-20 |

## Body

### Problem Description

`EllipticCurvePoint.order()` in `sympy/ntheory/elliptic_curve.py` (lines 373-400) contains multiple mathematical bugs that cause it to silently return wrong point orders over both `QQ` and finite fields `FF(p)`, and consequently corrupt `EllipticCurve.torsion_points()`.

```python
    def order(self):
        if self.z == 0:
            return 1
        if self.y == 0:  # P = -P
            return 2
        p = self * 2
        if p.y == -self.y:  # 2P = -P
            return 3
        i = 2
        if self._domain != QQ:
            while int(p.x) == p.x and int(p.y) == p.y:
                p = self + p
                i += 1
                if p.z == 0:
                    return i
            return oo
        while p.x.numerator == p.x and p.y.numerator == p.y:
            p = self + p
            i += 1
            if i > 12:
                return oo
            if p.z == 0:
                return i
        return oo
```

#### Root Causes

1. **Order-3 shortcut ignores `x`-coordinate and general Weierstrass negation (line 383):**
   `if p.y == -self.y: return 3` checks only the `y`-coordinate without verifying `p.x == self.x` (and assumes `-P = (x, -y)`, ignoring `a1` and `a3`).
   Even on an integral short Weierstrass curve `y**2 = x**3 + a4*x + a6`, any point with horizontal tangent (`3*x**2 + a4 == 0`, `x != 0`) satisfies `2*P = (-2*x, -y)`, so `(2*P).y == -P.y` while `(2*P).x != P.x`. Such points—including infinite-order points over `QQ`—are falsely reported as having order `3`. Because `EllipticCurve.torsion_points()` filters candidates using `p.order() != oo`, this also causes `torsion_points()` to include non-torsion points.

2. **Order-2 shortcut assumes `y == 0` and misses `p.z == 0` after `p = self * 2` (lines 380-383):**
   On a general Weierstrass curve `y**2 + a1*x*y + a3*y = x**3 + a2*x**2 + a4*x + a6`, `-P = (x, -y - a1*x - a3)`, so `2*P = O` holds iff `2*y + a1*x + a3 == 0`, not `y == 0`.
   - **False positive:** Points with `y == 0` on general Weierstrass curves falsely return `2` even when `2*P != O`.
   - **False negative:** Genuine order-2 points with `y != 0` produce `p = self * 2 == O = (0, 1, 0)` without checking `p.z == 0`. Execution falls through to `if p.y == -self.y` (comparing `1 == -self.y`), returning `3` when `self.y == -1`, or entering the loop with `p = O` (`i = 2`) and returning `4` after `O + P = P`, `P + P = O`.

3. **Integrality guard over `QQ` rejects valid fractional torsion points (line 393):**
   `while p.x.numerator == p.x and p.y.numerator == p.y:` aborts and returns `oo` whenever a multiple has non-integer coordinates. Nagell-Lutz integrality only applies to integral short Weierstrass equations; torsion points on curves with rational coefficients (or general Weierstrass models) can have fractional coordinates, yet Mazur's theorem guarantees their order over `QQ` is always at most `12`.

---

### Minimal Reproducible Examples

```python
from sympy import Rational
from sympy.ntheory.elliptic_curve import EllipticCurve

# 1a. Integral short Weierstrass curve over QQ: infinite-order point returns 3
#     and corrupts torsion_points()
E = EllipticCurve(-3, 3)  # y**2 = x**3 - 3*x + 3
P = E(1, 1)
print(2*P)              # (-2, -1)
print(3*P)              # (13/9, -35/27)  != O
print(P.order())        # Actual: 3       | Expected: oo
print(E.torsion_points())  # Actual: [O, (1, 1), (1, -1)] | Expected: [O]

# 1b. Short Weierstrass curve over FF(5): order-7 point returns 3
E_fp = EllipticCurve(2, 1, modulus=5)
P_fp = E_fp(1, 2)
print(2*P_fp, 3*P_fp, 7*P_fp)  # (-2, -2) (0, 1) O
print(P_fp.order())            # Actual: 3 | Expected: 7

# 2a. General Weierstrass curve over QQ: y == 0 false positive
E_gen = EllipticCurve(0, 0, a1=0, a2=-1, a3=1)  # y**2 + y = x**3 - x**2 (Cremona 11a3)
P_gen = E_gen(0, 0)
print(2*P_gen, 5*P_gen)  # (1, -1) O
print(P_gen.order())     # Actual: 2 | Expected: 5

# 2b. General Weierstrass curve over QQ: order-2 points with y != 0 return 3 or 4
E2a = EllipticCurve(1, -1, a3=2)
P2a = E2a(0, -1)
print(2*P2a, P2a.order())  # O, Actual: 3 | Expected: 2

E2b = EllipticCurve(1, -4, a3=4)
P2b = E2b(0, -2)
print(2*P2b, P2b.order())  # O, Actual: 4 | Expected: 2

# 3. Rational-coefficient curve over QQ: order-6 torsion point returns oo
E_rat = EllipticCurve(0, Rational(1, 64))
P_rat = E_rat(Rational(1, 2), Rational(3, 8))
print(6*P_rat, P_rat.order())  # O, Actual: oo | Expected: 6
```

---

### Expected Behavior & Suggested Fix

`EllipticCurvePoint.order()` should return the smallest positive integer `n` such that `n*P == O` (or `oo` over `QQ` when no such `n <= 12` exists by Mazur's theorem), without relying on short-Weierstrass-only coordinate shortcuts or integrality assumptions:

```python
    def order(self):
        """
        Return point order n where nP = 0.
        """
        if self.z == 0:
            return 1
        p = self
        i = 1
        if self._domain == QQ:
            while i < 12:
                p = p + self
                i += 1
                if p.z == 0:
                    return i
            return oo
        while True:
            p = p + self
            i += 1
            if p.z == 0:
                return i
```

This handles all short and general Weierstrass curves over both `QQ` (up to Mazur's bound of 12, regardless of rational denominators) and finite fields `FF(p)` cleanly in at most 11 point additions over `QQ`.

---

### Scope and Mathematical Assumptions

This issue primarily concerns the correctness of `EllipticCurvePoint.order()` for valid, nonsingular Weierstrass curves over `QQ` and finite fields.

The implementation should determine point order from the group law itself rather than relying on coordinate shortcuts that are valid only for restricted Weierstrass models.

For curves over `QQ`, Mazur's torsion theorem provides an upper bound of 12 on the order of any rational torsion point. Therefore, checking successive multiples up to this bound is sufficient to determine whether a rational point has finite order.

For finite fields, the point order is finite because the rational points form a finite group, provided the curve is nonsingular.

The related `EllipticCurve.torsion_points()` method uses a separate Nagell–Lutz-based candidate-generation strategy. Correcting `EllipticCurvePoint.order()` fixes incorrect classification of candidate points, but does not necessarily make candidate generation complete for arbitrary rational Weierstrass models. That broader enumeration question should remain distinct from the immediate point-order correction.

### Additional Regression Coverage

The regression tests should cover:

- The point at infinity, which has order 1.
- Points of order 2 on both short and general Weierstrass models.
- Points of order 3 and higher.
- Infinite-order points over `QQ`.
- Fractional-coordinate torsion points over `QQ`.
- Finite-field points whose order is greater than 3.

For each finite-order test point `P`, verify both the reported order and the group-law identity `n*P == O`. Where practical, also verify that `(n - 1)*P != O` to ensure the returned order is the smallest positive integer.

---

### Environment Details

- **SymPy version:** `1.15.0rc2.post6.dev0` (master commit `8149780666`)
- **Python version:** 3.11.9
- **Platform:** Windows 64-bit

