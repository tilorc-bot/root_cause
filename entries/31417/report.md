On general Weierstrass curves, `torsion_points()` accepts every rational point at `y = 0` and searches only positive ordinates for other inverse pairs. Separately, `order()` treats every affine point at `y = 0` as having order two.

For fixed `x`, the two roots of the curve equation in `y` sum to
`-a1*x - a3`. Thus `-P = (x, -y - a1*x - a3)`, as implemented in
`EllipticCurvePoint.__neg__` in `sympy/ntheory/elliptic_curve.py` (line 358).
An affine point is self-inverse exactly when `2*y + a1*x + a3 = 0`.
When the linear term in `y` is present, the inverse of a zero-ordinate
point can be distinct, and both members of an inverse pair can have
negative ordinates. On the three reported curves, completing the square
gives `w² = f(x)` with `w = y + (a1*x + a3)/2` and `f` an integral monic
cubic. Negation changes the sign of `w`. The Nagell–Lutz divisibility
condition on nonzero `w` need not hold for the original `y`.

## Four wrong torsion lists

In the same file at `3de2294ddc`, `EllipticCurve.torsion_points` (lines 166–179)
applies the Nagell–Lutz search directly to the input ordinate.

```python
l = [EllipticCurvePoint.point_at_infinity(self)]
for xx in solve(self._poly.subs({self.y: 0, self.z: 1})):
    if xx.is_rational:
        l.append(self(xx, 0))
for i in divisors(self.discriminant, generator=True):
    j = int(i**.5)
    if j**2 == i:
        for xx in solve(self._poly.subs({self.y: j, self.z: 1})):
            if not xx.is_rational:
                continue
            p = self(xx, j)
            if p.order() != oo:
                l.extend([p, -p])
return l
```

I wrapped the module's `solve` and `EllipticCurvePoint.order` to log the
ordinates tried, rational roots returned and points tested on master.
Every positive ordinate in the table gave **no rational roots**, so all
four lists involved **zero calls to `order()`**. I independently checked the
roots by enumerating integers through the Cauchy bound in both directions.
Each fixed-ordinate equation is monic in `x` with integer coefficients.

| Failing check | Discriminant | Rational x at y = 0 | Positive y tried |
|---|---:|---|---|
| example 1: torsion points | −368 | 0 | 1, 2, 4 |
| example 1: torsion after shifting w by 2 | −368 | none | 1, 2, 4 |
| example 2: torsion points | 4112 | −1, 3 | 1, 2, 4 |
| example 3: torsion points | −256 | −1, 0, 1 | 1, 2, 4, 8, 16 |

- In example 1 the first loop appends `(0, 0)` alone. Only the second loop adds inverses. Although `(-2)²` divides 368, the loop tries +2 and misses `(0, -2)`. Writing `w = y + 2` for the shifted check puts the same two order-three points at `y = -1` and `y = -3`. Neither is visited, and 9 does not divide 368.
- In examples 2 and 3 the first loop admits every root unconditionally. Both roots in example 2 and the roots 0 and 1 in example 3 give infinite-order points. Only `(-1, 0)` in example 3 doubles to infinity.

As a control I ran the completed-square models in `repro.py`.
Their discriminants stayed the same. The first
now reached `(0, 1)` in the second loop and added both signs. The second
returned only `O`, and the third returned `O` and `(-1, 0)`. All three
lists passed. These models include nonzero `a2` in examples 1 and 3.

## Five wrong point orders

`EllipticCurvePoint.order` in the same file (lines 378–382) returns before doubling.

```python
if self.z == 0:
    return 1
if self.y == 0:  # P = -P
    return 2
p = self * 2
```

I traced the return line with `sys.settrace`. Each failing `order of` check
returned 2 at line 381. Independently I added each point repeatedly until
reaching `O` or exhausting 12 multiples, Mazur's upper bound on the order
of a rational torsion point.

| Example | Points checked | First multiple equal to O |
|---|---|---|
| 1 | `(0, 0)` | 3, with double `(0, -2)` |
| 2 | `(-1, 0)`, `(3, 0)` | none for either |
| 3 | `(0, 0)`, `(1, 0)` | none for either |

Disabling just the line 380 branch in memory changed these five answers
to 3 and four infinities. It also changed the genuine order-two point
in example 3 from 2 to 4. Substituting the repeated-addition measurement
for `order()` left all four failing lists unchanged.

## Related issues

I searched SymPy and mpmath issue titles, bodies and comments for forms of
`EllipticCurve`, `torsion_points`, Weierstrass models, Nagell–Lutz, point
order, PARI function names and references to #31160 and #31417.

**#31296, N3 is a duplicate of the omission in example 1.** On
`EllipticCurve(0, 0, a2=-1, a3=1)` the same trace showed roots 0 and 1 at
`y = 0`, none at the only positive ordinate 1, and no order calls. The
result was `[O, (0, 0), (1, 0)]`. Both omitted inverses `(0, -1)` and
`(1, -1)` reached `O` at their fifth multiple. The same loop drops
the inverses of zero-ordinate points in both reports.

**#31160, example 2a shares the point-order cause.** On that same curve
`E(0, 0).order()` returned 2 at line 381, while doubling gave `(1, -1)`
and the first return to `O` was at 5. Bypassing the branch gave 5.
This overlaps the supporting order checks here. #31160 explicitly
leaves candidate generation outside its scope. The reported enumeration
failure survives accurate orders, so I kept the two reports distinct.
I also traced #31160's other examples. Cases 1a and 1b returned at the
order-three test on line 384. In 1a the spurious pair disappeared with
the repeated-addition measurement. Case 2b missed infinity after doubling
nonzero ordinates, and case 3 exited on nonintegral coordinates. None
explains the nine failures here.

I excluded the following from the causes on master.

- **#28529 and #28545** concern inverse addition. I reproduced both on 1.14.0 and got `O` in both operand orders on master. This explains the historical part of #31417. For `P = (0, -2)` in example 1, both versions gave `2*P = (0, 0) = -P`. In 1.14.0, `P + (-P)` returned `(0, 0)` again, so repeated addition stalled and `order()` gave `oo`. Commit `1d66a54977` changed the equal-x test in `__add__` from `if (y1 + y2) == 0:` to `if (y1 + y2 + a1 * x1 + a3) == 0:`. Master gives `3*P = O` and order 3.
- **#28546** concerns negating infinity. The missing inverses here are affine, and direct negation succeeded.
- **#31244** concerns truncation of fractional discriminants. The exact internal discriminants equalled the public integers in all four traces.
- **#31296 N1 and N2** concern finite-field curve cardinality and `points_x` respectively. Neither method participates in these calls. **#23815 and #24517** concern modular point membership and **#26791** concerns finite-field comparisons. These checks use rational arithmetic.

I did not search pull requests or discussions, rerun unrelated tracker
examples, or test completeness for arbitrary rational models. The traces
cover the stated curves and controls, with no external PARI comparison.
