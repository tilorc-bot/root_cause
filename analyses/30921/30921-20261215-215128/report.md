# Slow rejection of unsupported real root counts

`dup_count_real_roots` builds a complete Sturm sequence before it learns that sign variation counting rejects the coefficient field. The rejection depends only on the field. For the reported polynomial, building the sequence consumed 10.628 of 10.631 seconds before the expected `DomainError`.

## Where the time goes

With no bounds, `Poly.count_roots` calls `f.rep.count_real_roots` in `sympy/polys/polytools.py:3620`. For these inputs, `DMP_Python.count_real_roots` in `sympy/polys/polyclasses.py:1843` delegates to `dup_count_real_roots` in `sympy/polys/rootisolation.py:776–786` (master `3de2294ddc`).

```python
    if dup_degree(f) <= 0:
        return 0

    if not K.is_Field:
        R, K = K, K.get_field()
        f = dup_convert(f, R, K)

    sturm = dup_sturm(f, K)

    if inf is None:
        signs_inf = dup_sign_variations([ dup_LC(s, K)*(-1)**dup_degree(s) for s in sturm ], K)
```

The field conversion turns `ZZ[a,b,c]` into `ZZ(a,b,c)`. This satisfies the field requirement in `dup_sturm` (same file, lines 58–69). Its polynomial arithmetic works with symbolic coefficients.

```python
    if not K.is_Field:
        raise DomainError("Cannot compute Sturm sequence over %s" % K)

    f = dup_sqf_part(f, K)

    sturm = [f, dup_diff(f, 1, K)]

    while sturm[-1]:
        s = dup_rem(sturm[-2], sturm[-1], K)
        sturm.append(dup_neg(s, K))

    return sturm[:-1]
```

Only after that loop does the first endpoint reach `dup_sign_variations` in `sympy/polys/densetools.py:1310–1325`. The relevant branch follows the numeric and algebraic field cases.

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

`ZZ(a,b,c)` has three generators. For `ZZ(a)`, the single symbol has `is_transcendental == None` and `is_comparable == False`. Both fields therefore fail before the loop reads a coefficient.

## Experiments

I timed the real calls with `perf_counter` wrappers around `dup_sturm`, `dup_rem` and `dup_sign_variations` in the `rootisolation` module on clean master with Python 3.13 and Python ground types. I let the reported call finish beyond the reproducer's two-second deadline. Each row made one Sturm call followed by one sign variation call that raised `DomainError`.

| Input in `repro.py` | Degrees returned by `dup_sturm` | Sturm time | Total time |
| --- | --- | ---: | ---: |
| Reported degree seven | 7, 6, 3, 2, 1, 0 | 10.628 s | 10.631 s |
| Symbolic quadratic | 2, 1, 0 | 0.53 ms | 0.72 ms |
| Cubic already over the fraction field | 3, 2, 1, 0 | 7.33 ms | 7.68 ms |

This accounts for all three failing `Sturm calls` checks and the `reported degree seven prompt rejection` timeout. The cubic bypasses field conversion. The degree-seven case spent 10.492 seconds just computing the final zero remainder of a linear polynomial by a constant. Here “constant” means independent of `x`. In a second run I counted 22 numerator terms and 13 denominator terms in that divisor as a rational function of the parameters.

I isolated the cost by temporarily making `dup_sturm` return `[[K.one]]` in memory. This dummy sequence lets the endpoint code run. All three calls still raised the same respective errors in under 0.3 ms each. I also passed `dup_sign_variations` an object whose `__iter__` raises an assertion. Both unsupported fields raised `DomainError` without touching it, while `QQ` triggered the assertion. The ordinary count for `x**7 - x**3` over the integers used both endpoint calls over `QQ` and returned 3. A symbolic constant returned 0 without either routine.

These are individual timings. I did not benchmark other ground types, reproduce the reporter's macOS environment, or test complex rectangles.

## Related issues

I searched issue bodies and comments in both tracker copies for root counting, sign variations, Sturm sequences, `rootisolation.py`, `log_to_real`, `ratint` and references to #30921 and #23605. I also screened titles for slow root and integration operations. The two matches concern specific intermediate calls. Both reports predate the explicit domain rejection introduced in `b0649a1dd7` in 2024, so the evidence below concerns the same inputs on later versions.

**#15726.** A member interrupted `log_to_real` at `R.count_roots()` and printed the degree-16 `R` in comment 471794724. I reconstructed it over `ZZ(a1,a2,a3,b)` by expanding

```python
s = a2**2/(8*b**2)
R = (4096*u**2*(u-a1)*(u+a3)*(u**2-s)*(u-(a1-a3)/2)**2
     *((u-a1/2)**2-s/4)**2*((u+a3/2)**2-s/4)**2)
```

The coefficients matched the printed polynomial after reordering two terms in the coefficient of `u**15`. On master, `Poly(R, u, domain=ZZ.frac_field(a1, a2, a3, b)).count_roots()` was still in `dup_sturm`'s square-free computation at six seconds. Both the empty sign list and the dummy sequence experiment gave the field rejection immediately. I could not attribute the whole integration delay to this call. On both master and 1.14.0 the default and `risch=True` integrals exhausted a 26-second budget in earlier polynomial arithmetic without reaching root counting.

**#23605.** I ran the original `integrate(integrand, nu)` and the last comment's `integrand.subs(T, 1).apart(nu).integrate(nu)` with the same call tracing. On 1.14.0 both reached a degree-nine Sturm computation, over `EX` and a three-generator fraction field respectively. Both were still inside it at 26 seconds. For each field an empty sign list already raised `DomainError`. With dummy sequences for unsupported fields, the integrator caught those errors and finished in 4.7 and 2.4 seconds respectively. On master both integrals finished without calling `Poly.count_roots`. I also reconstructed the degree-nine `EX` polynomial printed in comment 1150923687 and checked its expanded form against the comment. Its direct count on master was still in `dup_sturm` at six seconds and raised the same `DomainError` in under a millisecond with the dummy sequence.

**Other candidates.** I excluded the following based on their examples and tracebacks.

- #3425 calls the Sturm routine directly. #12602 counts roots over supported rational coefficients, where the sequence is used. #15340 reaches sign variations during interval refinement. #15355 concerns finding an integer solution and uses a successful count as a diagnostic.
- #5771 and #5817 fail unifying coefficients with zero during sign testing. #11542 and #12305 report failed polynomial divisions during Sturm construction. Those traces show arithmetic failures and predate the field rejection.
- #19124 reports a hang in `roots` on algebraically dependent generators. #28010 describes determinant and Routh table costs. Neither trace shows delayed domain rejection.
- #21301 concerns conversion of interval bounds. #26787 concerns incorrect signs over algebraic fields. Its symbolic quadratic illustrates why a domain error is appropriate. It reports no delay in obtaining that error.
- #8954 and #12050 concern the form of logarithmic answers. #25896, #28186, #28596 and #29637 concern incorrect antiderivatives. #31287 H6 traces its delay to division in `log_to_atan`. #31289 R5 concerns multiplicities on complex rectangle boundaries.

I did not run every search hit, search external links or attachments, or reproduce the original 2019 and 2022 environments. The six-second limits leave the eventual outcome of the two direct intermediate counts unmeasured.
