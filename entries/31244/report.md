# Integer conversion loses the fractional part of the curve discriminant

All seven failures have one cause. `EllipticCurve.discriminant` converts the exact rational discriminant to an integer, truncating toward zero. This changes every nonintegral value. It also makes `is_singular` return a false positive precisely when the discriminant is nonzero and has magnitude less than one.

## Where the value changes

In `sympy/ntheory/elliptic_curve.py` at `3de2294ddc`, `EllipticCurve.__init__` selects `QQ` for modulus zero and computes the discriminant in the coefficient domain (lines 37–41 and 50).

```python
if modulus == 0:
    domain = QQ
else:
    domain = FF(modulus)
a1, a2, a3, a4, a6 = map(domain.convert, (a1, a2, a3, a4, a6))
```

```python
self._discrim = -b2**2 * b8 - 8 * b4**3 - 27 * b6**2 + 9 * b2 * b4 * b6
```

For the reported curve, `b2 = b6 = 0` and `b4 = 1/4`. The sole surviving term is `-8*(1/4)**3 = -1/8`. The getter `EllipticCurve.discriminant` (line 211) turns this into zero.

```python
return int(self._discrim)
```

`EllipticCurve.is_singular` (line 218) tests that public value, so its comparison succeeds even though the stored value is nonzero.

```python
return self.discriminant == 0
```

## Experiments on master

For each of the eight curves in `repro.py`, I compared `E._discrim` with 16 times the polynomial discriminant of `f = x**3 + a*x + b` in the same field. They agreed throughout. I also computed `f.gcd(f.diff())` using `Poly`. Only the double-root control had a nonconstant gcd, `x - 1/2`. Thus none of the four cubics below has a repeated root.

| Check prefix | Stored discriminant | Both `int(E._discrim)` and `E.discriminant` | `E.is_singular` | Failed checks |
| --- | ---: | ---: | --- | --- |
| reported | −1/8 | 0 | True | discriminant, is_singular |
| opposite sign | 1/8 | 0 | True | discriminant, is_singular |
| fractional constant | −3/4 | 0 | True | discriminant, is_singular |
| below minus one | −64/27 | −2 | False | discriminant |

In the last row, −2 remains nonzero, so the singularity test still passes. The controls returned −1, 0 and −64 over `QQ` and 1 modulo 5. Only the curve with discriminant zero was classified as singular.

I then reran the unchanged script with a temporary probe bound to the name `int` in the `elliptic_curve` module only. The probe recorded its argument and the usual integer conversion, then returned the argument unchanged. It saw each stored discriminant twice, once per property check. All 16 checks passed, compared with nine on the uninstrumented run. This isolates the conversion without changing the constructor or the singularity test.

I tested the installed rational arithmetic backend and the fields in the script. I did not test other backends, exhaust general Weierstrass models or run the full SymPy suite.

## Related issues

I found no other issue with evidence of the same cause. I searched SymPy and mpmath issue titles, bodies and comments for variants of `EllipticCurve`, `elliptic_curve`, `Weierstrass`, `torsion_points`, `discriminant`, `_discrim`, `is_singular` and references to 31244. PR #31247 addresses this report and is excluded from the issue list.

For the closest matches I wrapped the original discriminant getter to log each read and its stored and returned values on master.

- **#31160** has a particularly close example. On `EllipticCurve(0, Rational(1, 64))` the stored −27/256 does become 0 when queried separately. But `P.order()` for `P = (1/2, 3/8)` returned `oo` without reading the property. Doubling gave `(0, 1/8)`, which fails the integral-coordinate test at line 393. The torsion example on `EllipticCurve(-3, 3)` read −2160 unchanged.
- In **#31296 N1–N3**, the curve order modulo 19 and `points_x(0)` examples made no reads. The N3 torsion example read −11 unchanged and still omitted the points with `y = -1`. To test the broader claim about rational models, I also tried `E = EllipticCurve(0, Rational(1, 4))`. Its discriminant was exactly −27. Tripling `E(0, Rational(1, 2))` gave the identity, yet `E.torsion_points()` listed only the identity. The integer candidate search misses fractional ordinates independently of truncation.
- For **#31417** I ran `torsion_points()` on all three models in table order. The getter preserved −368, 4112 and −256 respectively. The reported lists still appeared. These are errors in selecting torsion points on general models.
- **#23815 and #24517** concern finite-field point membership. Constructing the point modulo 17 and testing membership of the enumerated points modulo 47 made no reads. **#28529, #28545 and #28546** concern adding inverse points, adding in characteristic two and negating the identity, respectively. Those operations also made no reads.

I excluded **#26791** by inspection because it concerns finite-field comparisons and mixed arithmetic. **#4654, #9920, #19884 and #30517** concern polynomial discriminants or polynomial roots. **#19873** discusses function singularities, and **mpmath #612** requests the Weierstrass elliptic function. These use different APIs.

I did not search discussions, external links or unmirrored review comments. I did not rerun historical versions for the related issues or test every example in the umbrella reports.
