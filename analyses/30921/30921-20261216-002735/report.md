# Why symbolic real-root counting takes seconds to reject the domain

`dup_count_real_roots` constructs the entire Sturm sequence before the first call to `dup_sign_variations`. For the field `ZZ(a,b,c)`, that call raises `DomainError` without reading a single sign. All three failures come from this ordering. Both inputs incur a Sturm computation, and on the degree-seven input that computation alone exceeds the two-second deadline.

## Where the work happens

On master `3de2294ddc`, both calls take the real-interval branch of `Poly.count_roots` in `sympy/polys/polytools.py:3618–3620`. The representation is `DMP_Python`, whose `count_real_roots` in `sympy/polys/polyclasses.py:1841–1843` passes the dense coefficients, domain and bounds to `dup_count_real_roots` in `sympy/polys/rootisolation.py:776–788`.

```python
    if dup_degree(f) <= 0:
        return 0

    if not K.is_Field:
        R, K = K, K.get_field()
        f = dup_convert(f, R, K)

    sturm = dup_sturm(f, K)

    if inf is None:
        signs_inf = dup_sign_variations([ dup_LC(s, K)*(-1)**dup_degree(s) for s in sturm ], K)
    else:
        signs_inf = dup_sign_variations([ dup_eval(s, inf, K) for s in sturm ], K)
```

The degree-seven example starts over `ZZ[a,b,c]` and converts to its fraction field. The quadratic already has that field. Both reach line 783. For the degree-seven input the code derives signs at negative infinity from the leading coefficients and degrees. For the quadratic it evaluates the sequence at −1. Python builds the entire argument list before entering the sign routine in either branch.

In `sympy/polys/densetools.py:1310–1325`, `dup_sign_variations` first handles `ZZ`, `QQ`, `RR` and comparable algebraic extensions. The fraction-field condition on line 1314 precedes any access to the coefficients.

```python
    elif ((K.is_PolynomialRing or K.is_FractionField) and len(K.symbols) == 1 and
          (K.dom.is_ZZ or K.dom.is_QQ or K.is_AlgebraicField) and
          K.symbols[0].is_transcendental and K.symbols[0].is_comparable):
        # We can handle a polynomial ring like QQ[E] if there is a single
        # transcendental generator because then zero equivalence is assured.
        is_negative = is_negative_sympy
    else:
        raise DomainError("sign variation counting not supported over %s" % K)

    prev, k = K.zero, 0

    for coeff in f:
```

The field has three generators. The rejection depends only on `K`, so neither the sequence nor either bound can affect the decision. The upper endpoint is never reached.

## Measurements on master

I wrapped the functions in the `rootisolation` module with `perf_counter` timers that forwarded their arguments and recorded the results or exceptions. I used Python 3.13.18 with Python ground types on the clean tree. These are elapsed times from one run, excluding construction of the inputs.

| Call | Degrees returned by `dup_sturm` | Time in `dup_sturm` | Total to `DomainError` |
| --- | --- | ---: | ---: |
| `Poly(x**7 + a*x**3 + b*x**2 + c, x).count_roots()` | 7, 6, 3, 2, 1, 0 | 12.379 s | 12.381 s |
| `Poly(a*x**2 + b*x + c, x).to_field().count_roots(-1, 1)` | 2, 1, 0 | 1.45 ms | 1.82 ms |

Each trace showed one completed `dup_sturm` followed by one failing `dup_sign_variations`. That accounts for both `Sturm calls before rejection` failures. Only `degree seven: prompt rejection` timed out. The uninstrumented degree-seven run during triage took 10.65 s.

The time concentrates in the remainder loop of `dup_sturm` in `sympy/polys/rootisolation.py:63–69`.

```python
    sturm = [f, dup_diff(f, 1, K)]

    while sturm[-1]:
        s = dup_rem(sturm[-2], sturm[-1], K)
        sturm.append(dup_neg(s, K))

    return sturm[:-1]
```

The final remainder alone took 12.237 s. Its divisor has degree zero in `x`, but its coefficient is a rational function in three parameters. In a separate run I counted 22 terms in its numerator and 13 in its denominator. The field division in `sympy/polys/densearith.py:1641–1646` computes a quotient term, multiplies and subtracts even on this last step. Fraction arithmetic reduces intermediate results in `FracElement.new` (`sympy/polys/fields.py:346–347`) with `return f.raw_new(*numer.cancel(denom))`. Timing `PolyElement.cancel` inside that last `dup_rem` accounted for 23.44 of 23.48 s in the separate run. The remainder was zero.

I tested the dependency in two ways.

* I saved each actual sequence and made only `dup_sturm` return that sequence on ten repetitions. All ten produced the identical error for each input. Mean time to rejection fell to 2.41 ms for the degree-seven input and 0.15 ms for the quadratic, including the endpoint work.
* I passed `dup_sign_variations` an object that raises on iteration, indexing or length queries. Both symbolic fields gave the same `DomainError` without touching it. Over `QQ` it raised my iteration sentinel. As end-to-end controls, `x**7 - x**3` and `x**2 - pi` reached both sign calls and gave 3 and 2 roots respectively. The constant `a+b+c` in `x` returned 0 without either routine.

I did not benchmark other ground types, the reporter's hardware or Python version, or complex rectangles. The timings describe these inputs and vary with load.

## Related issues

I found two historical instances of the same wasted work in rational integration. Both links are limited to a step I could reproduce on **SymPy 1.14.0** (`16fa855354`). The original discussions predate the explicit domain rejection introduced in `b0649a1dd7` in 2024. For example, the 1.12 version of `dup_sign_variations` went straight to the coefficient loop. The old tracebacks alone therefore cannot establish this cause.

In 1.14.0, `sympy/integrals/rationaltools.py:388–390` in `log_to_real` builds `R = Poly(resultant(c, d, v), u)` and calls `_get_real_roots(R, u)`. The latter contains these lines at 332–335.

```python
    try:
        num_roots = f.count_roots()
    except DomainError:
        return rs
```

In that release `dup_count_real_roots` still calls `dup_sturm` at line 781 before the domain rejection in `densetools.py:1277`. The integration routine can thus spend a long time trying to verify a count and finally fall back to its existing roots. Commit `9bef76b40d` replaced this part of `log_to_real`. Master calls `_roots_real_complex(q)` at line 397.

### #23605 — same cause in the degree-nine root count

I ran the reported integral of `p - T*diff(R*T/(nu-b) - a(T)/(nu**2+b*nu), T)` with respect to `nu`, using the stated positivity assumptions. On 1.14.0 the first `Poly.count_roots` reached `dup_sturm` on a degree-nine polynomial over `EX` about 3.2 s into the run. It had not left that call at the 120 s cutoff. In a separate run I probed the same field with `[K.one, -K.one]` and, for rejected fields only, substituted the single input polynomial for the sequence. The first actual endpoint call then raised the same unsupported-`EX` error as the probe. The integrator caught it and continued. This experiment tested the path to rejection, without waiting for the full sequence or assuming the resulting antiderivative was correct.

I also ran the variant from comment 1568230375, `integrand.subs(T, 1).apart(nu).integrate(nu)`, on 1.14.0 with timing wrappers only. This time I observed the entire sequence of events. Of 136.50 s total, 132.42 s went into the first `dup_sturm`. The very next sign call rejected `ZZ(b,R,Subs(Derivative(a(T), T), T, 1))` in 0.24 ms. The result also failed a derivative check by `-Subs(Derivative(a(T), T), T, 1)/(b*nu + nu**2)`. I did not investigate that separate discrepancy.

On master, for the original integral, I observed zero calls to `Poly.count_roots`, a run time of 2.01 s, and zero from `ratsimp(result.diff(nu) - integrand)`. The issue covers the overall cost of integration, including work outside root counting. Its historical root-counting cost shares this cause, while the current integration path is independent of it.

### #15726 — same cause in the later root count only

Comment 471732432 distinguishes a long inversion from a subsequent stall at `R.count_roots()`. I ran the default integral of `a1/(V-b) - a2/(V**2+2*b*V-b**2) - a3/V` with nonzero symbols on 1.14.0 and master. Neither run reached root counting within 110 s. Stack samples showed `h_lc.invert(q)` in `ratint_logpart`.

To isolate the subsequent step, I captured `q` at that inversion on 1.14.0 and verified by cancellation that it equals `(t-a1)*(t+a3)*(t**2-a2**2/(8*b**2))`. I ran the old `log_to_real` with this quartic over `EX` and a placeholder `h = Poly(V, V)`. Only the real and imaginary parts of `q(u + I*v)` enter the first resultant, so this preserves the root-counting input. The routine called `count_roots` on a degree-16 polynomial over `ZZ(a1,a2,a3,b)`. The field probe rejected it immediately. I interrupted the real `dup_sturm` after four seconds and supplied the one-term sequence as above. The first sign call raised the same domain error. This establishes the wasted work in the isolated step. It leaves the earlier inversion cost, the full integration time and the manual integration result unexplained, so neither integration issue is a duplicate of #30921.

### Candidates excluded

* **#12602** also reports slow root counting with Python ground types. I reconstructed its degree-14 polynomial from the integer numerators and denominators. Master returned 0 with two successful sign calls over `QQ`. **#3425** directly requests a Sturm sequence, so the construction itself is required.
* **#21301** gave me `CoercionFailed` for both `sqrt(2)` and `pi` as upper bounds before entering `dup_sturm`. **#26787** and the related example in **#22943** concern incorrect signs in an algebraic field. On master I got 2 on `[-10, 10]` for `x**2 + 2*sqrt(2)*x + 1` over `QQ<sqrt(2)>`. The symbolic quadratic in the comments to #26787 illustrates why rejection is appropriate. The complaint there concerns the count itself.
* **#28186** and **#28596** traverse unsupported fields in 1.14.0. I ran both with and without the one-term substitution. Both wrong antiderivatives persisted unchanged, including 0 for #28596. **#29637** reports missing terms and **#28657** doubled contributions in integration. The tracker traces these to root handling in `log_to_real`, with no evidence that the delay in rejecting a domain caused the errors. **#25896** concerns the zero polynomial in that routine, and **#12050** concerns an indeterminate parameter sign.
* **#5771** and **#5817** show older unification failures inside sign comparisons. **#11542** and **#12305** show failures to reduce the degree in polynomial division, over `RR` and `EX` respectively. Those traces give no evidence of a delayed domain rejection. **#15340** times out refining an isolating interval. **#14738** and **#31289 R5** concern complex rectangles, and **#26202** requests additional region and boundary options.

I searched issue bodies and comments in both tracker copies for root-counting names and phrases, Sturm sequences, sign variations, `log_to_real` and issue references. I also screened SymPy issue titles for slow integration. I did not search outside the copies, inspect attachments or exhaustively run unrelated integration examples. Except for the runs described above, the exclusions rely on the reports and their traces. I did not reproduce the original pre-2024 environments or time either original integral to completion on 1.14.0.
