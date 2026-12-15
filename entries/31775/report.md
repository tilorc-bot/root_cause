# SymPy #31775 — expression growth in sequential beam propagation

All four failures have one cause. Each matrix acting on a beam expands a complex quotient containing the previous beam's fractions. SymPy then combines the real and imaginary terms separately and stores both unreduced expressions in the new beam. The next matrix expands them again. The two size checks measure the growth after the second lens. Both third-lens checks time out **during multiplication**, before either printing or numerical evaluation.

## Where the growth occurs

At `3de2294ddc`, `sympy/physics/optics/gaussopt.py`, `RayTransferMatrix.__mul__` (lines 135–140) does the following for each beam.

```python
elif isinstance(other, BeamParameter):
    temp = Matrix(self)*Matrix(((other.q,), (1,)))
    q = (temp[0]/temp[1]).expand(complex=True)
    return BeamParameter(other.wavelen,
                         together(re(q)),
                         z_r=together(im(q)))
```

Even with floating-point inputs, `waist2rayleigh` (line 708) returns `w**2*n*pi/wavelen`, retaining symbolic π. `BeamParameter.q` (line 574) reconstructs `self.z + I*self.z_r`. After the first lens both components have the same denominator, approximately `D = 14.2399430402278*pi**2 + 1.0`.

For a thin lens the quotient is `q/(1 - q/f)`. Writing the incoming beam as `q = (X + I*Y)/D` shows that D cancels between the two rows. Instead, line 137 expands the quotient with fractions still in both rows. For the reciprocal, `Pow.as_real_imag` in `sympy/core/power.py` (lines 1156–1157) squares those fractional components.

```python
mag = re_e**2 + im_e**2
re_e, im_e = re_e/mag, -im_e/mag
```

`Expr.expand` in `sympy/core/expr.py` (lines 3685–3695, 3745–3758) also runs the default multinomial and multiplication passes. These distribute powers and products through the nested sums. For sums, `together` in `sympy/polys/rationaltools.py` (line 73) calls `gcd_terms(list(map(_together, Add.make_args(expr))), fraction=fraction)`. It combines structural denominators without guaranteeing polynomial reduction. Distinct denominator expressions can therefore be multiplied together even when they encode redundant factors.

## Measurements on clean master

I replayed lines 136–140 one operation at a time and checked that both returned components matched ordinary lens multiplication structurally. The table gives `count_ops()` for lens two and the printed lengths after `together`.

| Inputs from repro.py | Raw quotient | Expanded quotient | Real part | Stored z | z characters | z_r characters |
|---|---:|---:|---:|---:|---:|---:|
| Reported floats | 33 | 861 | 460 | 1,445 | 11,553 | 9,871 |
| Exact rationals | 33 | 1,131 | 610 | 558 | 3,830 | 564 |

* **Float size.** Applying `together` to each of the six real terms individually gave three distinct denominators of degrees 8, 10 and 10 in π. Their product is the stored degree-28 denominator. The larger degree-10 factor minus twice the smaller gave `-4.54747350886464e-13*pi**6*D`. Rounding makes even these nearly proportional factors distinct.
* **Exact size.** Using `Poly(..., pi)` on the numerator and denominator of `z` gave degrees 18 and 18 with a degree-16 GCD. For `z_r` the degrees were 7 and 8 with a degree-6 GCD. Subtracting the corresponding components from the precomposed pair and applying `cancel` gave zero for each. Thus the growth occurs even without rounding.
* **Expansion control.** Replaying just lens two with `mul=False, multinomial=False` in the complex expansion reduced the expanded quotient to 137 operations in both cases. The resulting `z` lengths were 152 and 108. Both components agreed numerically for floats and exactly by subtraction and cancellation for rationals.
* **Third lens.** The ordinary multiplication alone exceeded 61 seconds. In a separate 20-second run I wrapped `Expr._expand_hint` to count operations between passes. The matrix product and division finished. The quotient started at 5,358 operations, reached 19,952 after complex expansion and 45,211 after multinomial expansion. Samples at 6, 10, 14 and 18 seconds were all in `Mul._eval_expand_mul` under line 137, including `Mul._expandsums` in `sympy/core/mul.py` (line 957), `terms = [Mul(a, b) for a in left for b in right]`. The call never reached the third lens's `together` calls during that trace.
* **Input control.** I kept `ThinLens(3)` unchanged and supplied the beam from `(ThinLens(2)*ThinLens(0.5))*p`. Both input components agreed with the sequential pair to 15 significant digits. Multiplication took 0.19 seconds and gave `z ≈ -0.355208199054`, already 11,907 characters long again. Composing all three matrices uses the beam branch just once. Using a floating-point Rayleigh range removes the symbolic denominators altogether.

I did not run the original third multiplication to completion, establish an asymptotic growth rate, or test older releases or arbitrary optical systems.

## Related issues

I found no other issue with evidence of this cause. I searched issue bodies and comments in the SymPy and mpmath copies for #31775, the optics module, beam and transfer-matrix class names, Gaussian beams, thin lenses and Rayleigh conversion functions. I also searched titles for expansion and matrix performance problems.

* **#31301 O7** reaches the same return statement. I ran `FreeSpace(0)` on the reported beam with `n=Rational(3, 2)`. Its index became 1 while `q` stayed identical and `z` remained one character. The constructor call omits the index. O8 and O9 concern the divergence and radius properties.
* **#19169** concerns the refractive index in the waist formula. **#9707 and #9974** concern the inverted ratio in the radius formula. **#31275 V168** concerns the separate `gaussian_conj` formula and tests.
* **#17830** concerns the sign of a curved surface's radius. **#20149 and #20168** request additional optical elements and lens formulas.
* **#17246** concerns intermediate growth in general matrix operations. Here the matrix product finishes before the costly expansion. **#20956** traces to an enormous integer power, **#3762** to expanding a large complex power, **#3401** to a polynomial product, **#15675** to Boolean expansion and **#26453** to simplifying a trigonometric expression. None shows repeated expansion of a propagated beam.
* **#1226** mentions slow symbolic beam multiplication without a reproducer. It and **#31779**, which addresses this report directly, are pull requests.

Apart from O7, I compared the candidate reports by inspection. I did not run their examples, search discussions or external links, or exhaustively inspect expansion reports without optics terms.
