SymPy's `_meijergexpand` drops the radius restrictions on two Slater expansions and selects a principal dilogarithm on the wrong side of its cut. This accounts for eight failures. Direct `meijerg.evalf` independently loses the same distinction in the hypergeometric series used by mpmath.

## Which checks fail

| Path | Failing checks in `repro.py` |
| --- | --- |
| Symbolic expansion | Both definite integral failures, all three antiderivative failures (including `meijerint_indefinite` and the lower half-plane), the shifted derivative at 3, and both Meijer G `hyperexpand` failures |
| Numerical evaluation | Meijer G direct `evalf` at angle `-pi` |

I traced calls and local variables on SymPy `3de2294ddc` with mpmath 1.4.1. I also reran the unchanged script with each path varied independently in memory.

## The branch that the integral needs

Write `L = exp_polar(-I*pi)`, `u = 1 + x` and
`G(w) = meijerg([1,1,1], [], [1], [0,0], w)`.
In `sympy/integrals/meijerint.py`, `meijerint_indefinite` tries shifts and then undoes the successful one (1668–1672).

```python
res = _meijerint_indefinite_1(f.subs(x, x + a), x)
# ...
res = res.subs(x, x - a)
```

The trace gave `a = -1`, so the inner problem is `log(u-1)/u`. The logarithm entry in `_create_lookup_table` (195–197) is

```python
addi(log(t + a),
     constant(log(a)) + [(S.One, meijerg([1, 1], [], [1], [0], t/a))],
     True)
```

I inspected `_rewrite1(log(u-1)/u, u)`. It factored out `1/u` and returned two terms representing the constant `I*pi` and a third G function at `u*L`. For positive `u > 1`, running `hyperexpand` on that third term **before integration** gave `log(u-1) - I*pi`. The two imaginary parts cancel as required. The polar angle matters here.

In `_meijerint_indefinite_1` (1728–1740) the third term has `rho = 0`. The relevant lines are

```python
r = meijerg(
    list(g.an) + [1-rho], list(g.aother), list(g.bm), list(g.bother) + [-rho], t)
# ...
r = hyperexpand(r.subs(t, a*x**b), place=place)
```

The trace showed `G(u*L)` and `place=None`. The constant terms integrate to `I*pi*log(u)` on the positive interval. The third term must therefore have imaginary part `-pi*log(u)` up to a constant.

Independently, the series at zero gives `G(w) = -Li_2(-w)`. SymPy's *Polar Numbers and Branched Functions* documentation specifies continuation along circles from the positive axis. For radius `R > 1`, dilogarithm inversion gives

```text
G(R exp_polar(i theta)) = pi²/6 + (log R + i theta)²/2 + Li₂(-exp(-i theta)/R).
```

The last argument stays inside the unit disk. At `theta = -pi` the imaginary part is indeed `-pi*log(R)`. Equivalently, as `w` approaches the negative axis from below, `-w` approaches the dilogarithm cut from above. Evaluating plain `-polylog(2, R)` takes the opposite lip.

## Where the symbolic result changes branch

In `sympy/simplify/hyperexpand.py`, `_meijergexpand.do_slater` sets `cond = abs(z) < 1` for equal orders (2273–2275). The first expansion uses (2297–2303)

```python
k = polar_lift(S.NegativeOne**(len(ap) - len(bm)))
harg = k*zfinal
# ...
hyp = _hyperexpand(Hyper_Function(nap, nbq), harg, ops,
                   t, premult, bh, rewrite=None)
```

I saw `k = exp_polar(I*pi)`, so `harg = u`. The hypergeometric parameters are `(1,1,1)` and `(2,2)`. Calling `try_lerchphi` on that `Hyper_Function` gave the closed form `polylog(2, z)/z`. With the prefactor the first result is `-polylog(2, u)`, valid inside the disk. With a generic argument `w` the same cancellation occurs later when substituting into `-polylog(2, w*exp_polar(I*pi))`.

I recorded both candidates at line 2385 after the calls at 2369 and 2376. For positive `u` they were

| Domain before promotion | Expression | Weight after promotion |
| --- | --- | --- |
| `u < 1` | `-polylog(2, u)` | `(0, 0, 2)` |
| `1/u < 1` | `pi**2/6 + log(exp_polar(I*pi)/u)**2/2 + polylog(2, exp_polar(2*I*pi)/u)` | `(0, 0, 15)` |

The decisive lines in `_meijergexpand` (2385–2396, 2431–2439) are

```python
if m.delta > 0 or \
    (m.delta == 0 and len(m.ap) == len(m.bq) and
        (re(m.nu) < -1) is not S.false and polar_lift(z0) == polar_lift(1)):
    # ...
    if cond1 is not False:
        cond1 = True
    if cond2 is not False:
        cond2 = True
# ...
    return (c0, expr.count(hyper), expr.count_ops())
# ...
if min(w1, w2) <= (0, 1, oo):
    if w1 < w2:
        return slater1
    else:
        return slater2
```

Here `delta = 1`. Connectedness permits analytic continuation, but substituting into the principal value of a multivalued function need not perform that continuation. Both conditions became true and operation count decided the result. The generic case also chose the first formula, with weights `(0,0,5)` and `(0,0,12)`. At radius 3 the first gives imaginary part `+3.4513922952`, the second `-3.4513922952`.

After shifting back, differentiation gives `(log(-x) + I*pi)/(1+x)`. This exceeds the integrand by `2*I*pi/(1+x)` on positive reals and at `1-I`, and agrees at `1+I`. The shifted check sees the same excess with denominator `u`. In `sympy/integrals/integrals.py` I traced `_eval_integral` calling `meijerint_indefinite(g, x)` (1342) and `Integral.doit` passing the two terms to `Add(*others)._eval_interval(x, a, b)` (954). The extra term integrates to `2*I*pi*log((1+b)/(1+a))`, explaining both definite errors even away from zero.

**Isolation experiment.** I skipped the `delta > 0` promotion only for the parameter tuple of `G`. The still-conditional result selected the reciprocal formula outside the disk. For positive `x` the primitive became `log(1+x)**2/2 + polylog(2, 1/(1+x))`. The definite results became `-pi**2/12` and `0.147220676959241`. All eight symbolic failures passed. The direct numerical failure remained.

## Direct numerical evaluation

In `sympy/functions/special/hyper.py`, `meijerg._eval_evalf` encodes the angle using a root and a reciprocal exponent (713–732).

```python
n = ceiling(abs(branch/pi)) + 1
znum = znum**(S.One/n)*exp(I*branch / n)
# ...
v = ctx.meijerg(ap, bq, z, r)
```

At 22 digits the call used 80 bits, `z = -I*sqrt(3)` numerically and `r = 1/2`. The sign survives to this call. In mpmath's `functions/hypergeometric.py`, `meijerg` (1017–1024, 1033–1042) chooses the series and forms its hypergeometric argument as follows.

```python
if p == q:
    if m+n == p and abs(z) > 1:
        series = 2
    else:
        series = 1
# ...
hz = (-ctx.one)**(p-m-n) * z**(ctx.one/r)
```

Here `p = q = 3`, `m+n = 4`. Series 1 gives `hz = -z**2`, traced as `3 + 0j` to working accuracy. The prefactor also contains only the square. Thus either root sign feeds the same principal hypergeometric value on the cut. The ordinary mpmath call with `r=1` at `-3` also gives this sign, appropriate to SymPy's positive-angle control.

I called mpmath directly with the two roots and `r=0.5`. Series 1 returned imaginary part `+3.4513922952` for both. Adding `1e-28` to the real part of the negative imaginary root gave `-3.4513922952`, as did series 2 at that exact root. Series 2 preserved the positive sign for the other root. Intercepting only the `r=0.5` call for this G and selecting series 2 cleared just the direct failure. Combining both diagnostic changes gave 20 passes.

I recorded `sympy` for the reported integration bug. The additional direct check exposes a limitation of SymPy's use of mpmath's default series for polar continuation. The symbolic primitive is already wrong before any numerical evaluation of this G function. I did not establish a general branch convention for mpmath's optional `r`, test other versions, or check arbitrary parameters, winding numbers or convergence on the unit circle. The experiments concern these inputs only.

## Related issues

I searched the local SymPy and mpmath issue bodies and comments for references to 13850, logarithmic fractions, dilogarithms, the G parameters, and combinations of branch, polar, Slater, `hyperexpand`, `meijerg` and numerical evaluation terms. I checked the following matches on master.

* **#15749, comment 453302068, duplicate.** I ran the stated `Integral(expand(log(x)*apart(1/((x-1)*(x+1)))), (x,0,1)).doit()` and integrated the summands separately. The `x-1` term gave `pi**2/12`. The other is exactly minus half the integral here and contributed the entire error `-I*pi*log(2)`. I traced the same `G(u*L)` expansion. Retaining its domains gave the real total `1.23370055013617`. Only this comment overlaps.
* **#30842, duplicate examples.** With unrestricted `x` I differentiated the returned primitives and subtracted the integrands at 2. For `log(x)/(x+1)` and its translate `log(x+1)/(x+2)` the errors were `2*pi*I/3` and `pi*I/2`. Both used the identical shifted G, and both errors vanished in the domain experiment.
* **#30842, scaled examples, shared cause.** For denominators `x+2`, `x+3` and `2*x+1` I traced the same expansion with radii `1+x/2`, `1+x/3` and `1+2*x` after shifting back. Keeping the domains halved each derivative error at 2. For `x+2` the error fell from `pi*I` to `pi*I/2`, and the imaginary part over [1, 3] fell from 6.419224 to 3.209612. The constant terms already carry `log(-2*exp_polar(I*pi)) + I*pi` in `_rewrite1` and contribute `-(log(2) + 3*I*pi)*log(1/(x+2))` in the original primitive at positive x. That extra contribution is absent here. I did not investigate its origin further.
* **#30484, comment 5890809739, shared numerical cause.** I ran the forced Meijer integral of `-sqrt(1/(x+1))/(x*sqrt(1-x))` from 1/5 to 1/2 and isolated its two G terms at radii 4 and 25 with angle `-2*pi`. They use the same root encoding and default series 1, now with `r` near 1/3 and `hz = z**(1/r)` on the positive cut. Rounding can put the argument on either side. Perturbing the angle by `+1e-16` and `-1e-16` in mpmath gave opposite real parts of the total, `-0.975474` and `+0.975474`. I reproduced precision-dependent signs on the reconstructed sum. Selecting series 2 for only the polar calls gave `-0.975474 + 1.371884*I` at both 15 and 20 digits. The spurious imaginary part remains, so only the sign instability is linked.

### Candidates excluded

* **#13853** concerns `expand_func` on order one. I got `-log(-x)` for `polylog(1,1+x)` and the derivative check passed. **#31283 H5** also mentions this issue, but its nonintegral Lerch shift leaves a logarithm containing `exp_polar(4*I*pi/3)` even at 1/2 in my test. Here the Lerch shift is integral and the wrong value comes from extending the result outside the disk. **H2** uses incomplete gamma and Ei table entries.
* **#6255**, **#8404** and **#14055** concern residual polar factors or simplification of sums. **#13792** and **#14075** concern an unevaluated integral and an interval evaluation exception with the other denominator sign. The `1-x` control passed. **#17109** concerns numerical evaluation of a remaining Risch integral and **#28358** concerns finding a partial fraction split.
* **#9483** involves the boundary value of `Chi` in a Fourier transform. **#26523** concerns a singular Lerch limit, **#26525** parameter poles yielding `zoo` or `nan`, and **#31017 W12** the separate `delta == 0` test at unity.
* **#22126** gave the correct radical primitive on my run. **#25123** has unequal G orders (5 and 3) and a square-root sign ambiguity. **#30430** and **#31287 G1** discuss sign or winding errors in power and radical rewrites. I found no evidence of the same loss of the dilogarithm branch there.
* I traced **#30404** to expansions that still had separate radius conditions and **#29751** to a forced `place=0` expansion evaluated at the unit endpoint. **#31760** concerns a jump inside the interval and **#25786** a floating-point Gaussian integral.
* **mpmath #196** concerns the `m+n == p` inversion case. Both calls in that report gave `-0.02536226801595` here.

I did not search pull requests, discussions or images for additional cases, run every example in the large review issues, or exhaustively test other special functions for analogous branch errors.
