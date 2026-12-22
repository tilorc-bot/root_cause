# Why point orders and the torsion list disagree with the group law

On SymPy `3de2294ddc`, ten calls to `EllipticCurvePoint.order()` give wrong answers. One of those answers also puts two infinite-order points in `EllipticCurve.torsion_points()`. All the checks of individual multiples pass.

I traced the executed lines and local variables in `order()` with `sys.settrace`, compared the intermediate points with scalar multiplication, and repeated the calls with one condition at a time bypassed in memory. All line numbers below refer to `sympy/ntheory/elliptic_curve.py` on that commit. Check names below omit the final ` order` for point orders.

## A matching y-coordinate gives a false order of three

`EllipticCurvePoint.order()`, lines 378–385, handles small orders before distinguishing the fields.

```python
if self.z == 0:
    return 1
if self.y == 0:  # P = -P
    return 2
p = self * 2
if p.y == -self.y:  # 2P = -P
    return 3
i = 2
```

For an affine point, order three means `2P = -P`. Line 383 ignores the x-coordinate. It also assumes the inverse has ordinate `-y`, although the two roots of the Weierstrass equation at fixed x sum to `-a1*x - a3`. These four traces all return at line 384. The last column shows the result when I disabled only line 383's branch.

| Check | 2P | −P | With branch disabled |
|---|---|---|---|
| `1a QQ (1,1)` | (−2, −1) | (1, −1) | oo |
| `1a inverse` | (−2, 1) | (1, 1) | oo |
| `1b F5 (1,2)` | (3, 3) | (1, 3) | 7 |
| `nonzero a1 (2,-1)` | (0, 1) | (2, −7) | 6 |

In the first three rows the tangent is horizontal, so its third intersection has abscissa `-2*x`. In the last row even the inverse ordinate differs from the one tested. In all four cases I found `3P != O` by checking its z-coordinate.

### How both extra points enter the list

For `1a QQ torsion points`, I logged calls from `EllipticCurve.torsion_points()` at lines 176–178.

```python
p = self(xx, j)
if p.order() != oo:
    l.extend([p, -p])
```

At `j = 1` the equation factors as `(x-1)^2*(x+2) = 0`. The calls were `(-2, 1) → oo` and `(1, 1) → 3`. The latter admits both signs with a single test. Overriding only that answer to `oo` gave `[O]` with candidate generation unchanged. Independently, counting points including O at the good primes 17 and 19 gave 23 and 25. Rational torsion injects into both groups, so only O survives.

## The order-two test fails in both directions

The inverse formula gives `P = -P` exactly when `2*y + a1*x + a3 = 0`. For `2a QQ (0,0)`, this expression is 1. Line 381 nevertheless returns 2 before any doubling. I got `2P = (1,-1)` and `3P = (1,0) = -2P`. Bypassing just the `self.y == 0` branch gave 5.

Conversely, three self-inverse points have nonzero y. In each trace line 382 produced O, represented by `(0,1,0)` at line 298. The method tests the input's z-coordinate at line 378 but never tests the double's before proceeding.

- For `2b QQ (0,-1)`, the 1 in O's coordinates equals `-self.y`. Line 384 returns 3. Disabling that branch alone changed 3 to 4, confirming that the order-two case was still missed.
- For `2b QQ (0,-2)` and `nonzero a1 (-1,2)`, line 383 is false. The loop below starts at `2P = O`. It adds P before testing z, sees `3P = P`, then returns 4 at the second encounter with O.

## A fractional multiple ends the rational search

The rational loop in `EllipticCurvePoint.order()`, lines 393–400, is

```python
while p.x.numerator == p.x and p.y.numerator == p.y:
    p = self + p
    i += 1
    if i > 12:
        return oo
    if p.z == 0:
        return i
return oo
```

The guard requires both coordinates to be integers. The Nagell–Lutz integrality result for integral short Weierstrass equations does not extend to these two models.

- `3 fractional QQ` has coefficient `a6 = 1/64`. At `2P = (0,1/8)`, the y comparison fails.
- `integral general with fractional triple` has `a1 = 5, a3 = 1`. The double `(0,-1)` passes, then `3P = (-1/4,1/8)` fails the x comparison.

Both traces go directly from line 393 to 400, well before the bound at line 396. Letting the loop continue regardless of integrality, with its bound intact, gave 6 in both cases. Direct multiplication also gave nonidentity doubles and triples and `6P = O`. The passing `3 fractional double` reaches line 384 with a genuine order of three before the loop runs.

I checked the supplied examples and nearby controls, without exhaustively testing other models, projective scalings, field characteristics or arithmetic backends.

## Related issues

I found no other report showing the same code failing for the same reason. I searched issue titles, bodies and comments in both local trackers for the curve and point class names, `torsion_points`, point orders, Weierstrass, Nagell–Lutz and references to #31160. I did not search discussions or external trackers, or systematically review pull requests. Reports without these terms may have escaped the search.

- **#31296 N3 and #31417** concern which points reach the filter. I logged **zero** calls to `order()` during N3's enumeration and all three examples in #31417, on master and 1.14.0. Lines 167–169 append rational roots at y = 0 directly via `l.append(self(xx, 0))`. No inverse is appended there. This explains why even N3's curve, identical to 2a, gives a different failure. The extra y = 0 points in #31417 also bypass the order test.
- **#31417's separate `(0,-2).order()` observation** reproduces on 1.14.0. There `2P = -P = (0,0)`, but `P + (-P)` returns `(0,0)` repeatedly until the bound gives `oo`. Substituting only master's inverse condition in `__add__` on 1.14.0 gave O for the sum and 3 for the order, while the list still lacked `(0,-2)`. Master likewise gives 3.
- **#31296 N1 and N2** concern affine counting and solving for points. I reproduced N1's curve counts 19, 8 and 8 while the point orders 2, 9 and 9 agreed with the first multiples reaching O. N2's `points_x(0)` returned solution dictionaries involving z before any order calculation.
- **#28529 and #28545** concern the inverse test in `__add__`. Their sums gave O on master, including both operand orders in characteristic two. **#28546** concerns negating O. I got the canonical `(0,1,0)` on master.
- **#31244** concerns truncation in `discriminant`. I reproduced the conversion of `-1/8` to zero. Making the property raise on access left case 3's `oo` unchanged.
- **#23815 and #24517** concern checking curve membership modulo a prime. The F5 example here constructs the point and computes its multiples successfully. **#26791** concerns mixed finite-field and SymPy integer comparisons. Line 383 compares two elements of the same field in case 1b, and their ordinates really are equal.
