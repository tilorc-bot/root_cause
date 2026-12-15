# Why general Weierstrass models give incorrect torsion lists

On SymPy `3de2294ddc`, all four failing enumerations finish without calling
`order()`. The other five failures come from a separate shortcut in
`order()`. Both methods assume properties of the short Weierstrass equation
that need not hold in the input coordinates. The curve names follow
the issue's table. In coefficient order `(a1, a2, a3, a4, a6)` the first
is `(-2, 0, 2, 4, 0)`, the second `(-2, -1, 0, -5, -3)` and the third
`(2, 0, 2, -1, 0)`.

For fixed affine $x$, the two roots in $y$ sum to $-a_1x-a_3$.
Thus $-P=(x,-y-a_1x-a_3)$, and a finite point has order two exactly when
$2y+a_1x+a_3=0$. In particular, a point with $y=0$ can have a distinct
inverse and can even have infinite order.

## Four failures in EllipticCurve.torsion_points

In `sympy/ntheory/elliptic_curve.py`, lines 167–178 read

```python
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
```

I traced the append, solve loop, order test and extension with
`sys.settrace` on the clean checkout. I also checked each sampled cubic
with `Poly.ground_roots()`. None of the positive ordinates below gave a
rational root. The only affine points returned were the ones appended
at line 169.

| Failing check | Discriminant | Positive ordinates tried | x values appended at y = 0 |
|---|---:|---|---|
| `first curve torsion` | −368 | 1, 2, 4 | 0 |
| `second curve torsion` | 4112 | 1, 2, 4 | −1, 3 |
| `third curve torsion` | −256 | 1, 2, 4, 8, 16 | −1, 0, 1 |
| `first torsion with Y = y + 5` | −368 | 1, 2, 4 | none |

* **Missing inverse on the first curve.** Line 169 appends just
  `(0, 0)`. Its inverse `(0, -2)` cannot be reached by trying positive
  ordinates. Although 4 divides 368, the solve at **+2** finds no rational
  point. Supplying **−2** to the same solve gives $x=0$. Translating to
  $Y=y+1$ lets the loop find `(0, 1)` and line 178 includes its inverse.
* **Extra points on the second and third curves.** Line 169 accepts every
  rational root without testing finite order. All four extra points
  listed below enter here. Only `(-1, 0)` on the third curve is self-inverse.
* **Missing pair after translation by 5.** The square-divisor restriction
  from Nagell–Lutz on an integral short model does not carry over to the
  translated ordinate. The two points now have positive ordinates 3 and
  5, but neither 9 nor 25 divides 368. Supplying each ordinate to the same
  solve gave $x=0$. Both points returned order 3 directly.

Replacing `order()` temporarily with a search for the first multiple
$nP=O$ for $1\le n\le12$ left all four lists unchanged.

## Five failures in EllipticCurvePoint.order

In the same file, lines 378–382 read

```python
if self.z == 0:
    return 1
if self.y == 0:  # P = -P
    return 2
p = self * 2
```

All five calls returned at line 381. I computed the doubles separately
and reran the calls with just the `self.y == 0` branch disabled in memory.

| Failing check | Double on master | Order with branch disabled |
|---|---|---|
| `first curve order of (0, 0)` | (0, −2) | 3 |
| `second curve order of (-1, 0)` | (3, 6) | oo |
| `second curve order of (3, 0)` | (67/9, 722/27) | oo |
| `third curve order of (0, 0)` | (−3/4, −7/8) | oo |
| `third curve order of (1, 0)` | (−3/4, 3/8) | oo |

Every double is finite, ruling out order 2. As a control, doubling
`(-1, 0)` on the third curve gave O. Independently, counting points over
the good primes 3 and 11 gave group sizes (3, 12), (4, 9) and (6, 10)
in curve order. Rational torsion injects at each prime, so the gcds
3, 1 and 2 leave no room for further torsion beyond the first curve's
inverse pair, the third curve's self-inverse point and the identities.

## Related issues

* **#31296, N3.** I traced `EllipticCurve(0, 0, a2=-1, a3=1)`.
  Line 169 appended `(0, 0)` and `(1, 0)`. The only positive ordinate
  tried was 1, with no rational root. The result stayed
  `[O, (0, 0), (1, 0)]` with the multiple search. Solving at −1 gave
  both missing inverses, and multiplying each by 5 gave O. As on the
  first curve, line 169 omits the inverses of points with y = 0. N1
  concerns finite-field cardinality and N2 concerns the free projective variable in `points_x()`.
* **#31160, example 2a.** On that same curve, `E(0, 0).order()` returned
  2 at line 381 despite $2P=(1,-1)$ and $5P=O$. Disabling that branch
  gave 5. I also traced the other examples. 1a and 1b returned at the
  order-three shortcut (lines 383–384). In 2b the double was already O and the
  two calls returned at lines 384 and 399. Example 3 exited at line 400
  after a fractional double. These are different failures.

I counted only causes of failing checks on master. **#28529 and #28545**
share an older addition error with the report's now-passing order check.
For $P=(0,-2)$ on the first curve, I got $2P=(0,0)$ on both versions.
In 1.14.0, `EllipticCurvePoint.__add__` tested `if (y1 + y2) == 0:`
at line 325. Adding $P+2P$ gave `(0, 0)` again and `order()` reached
its iteration limit. Commit `1d66a54977` changed that test to
`if (y1 + y2 + a1 * x1 + a3) == 0:` (master line 326). I got O and
order 3 on master. I also reproduced the incorrect inverse sum in
#28529 and both unequal sums in #28545 on 1.14.0. All three sums gave O
on master.

I excluded **#28546** (negating O), **#23815** and **#24517** (modular
point membership), and **#26791** (finite-field comparisons). **#31244**
truncates a fractional discriminant. I reproduced its conversion of
−1/8 to 0, but all four discriminants above are exact integers.

I searched SymPy and mpmath issue and PR text including comments for
elliptic curve names, torsion points and subgroups, Weierstrass models,
Nagell–Lutz, point orders and references to #31160 and #31417.
Other hits concerned primality or factoring (#4888, #19683, #27509)
and Sage or test logs (#14766, #23529, #24662, #25477). I did not search
discussions or external trackers, rerun those incidental hits, or test
all rational models, large discriminants or every possible torsion order.
