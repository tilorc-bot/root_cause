All five timeouts come from refining complex `CRootOf` rectangles by repeated exact bisection. Each cut requires solving two new real polynomial problems. The 15-term sum spent 59.5 of 59.8 seconds in complex refinement steps and finished with a residual consistent with zero.

## Why these inputs are expensive

Three checks ask for the numerical value of an exact zero. In **quintic sum: all 15 terms**, the three terms for each root regroup as `exp(r)*(r**5 + 11*r - 2)`. **Quintic sum: complex root polynomial alone** keeps just that polynomial at root 4. In **quartic sum: difference of equal roots**, root 2 is the lower right fifth root of unity. The other expression equals that root since all five fifth roots sum to zero. The two **100 digits from cold** checks request high precision directly, even though no sum cancels.

In `sympy/core/evalf.py`, `add_terms` (570–581) estimates how many significant bits survive. For a nonzero mantissa it uses

```python
sum_bc = sum_man.bit_length()
sum_accuracy = sum_exp + sum_bc - absolute_error
```

A residual of the size of the estimated absolute error has essentially no significant bits, even if its absolute value is tiny. A negative estimate here is consistent with cancellation. After combining the real and imaginary accuracies, `evalf_add` (593–622, excerpted) retries with more bits until it meets the target or exceeds its extra precision budget.

```python
terms = [evalf(arg, prec + 10, options) for arg in v.args]
# ...
acc = complex_accuracy((re, im, re_acc, im_acc))
if acc >= target_prec:
    # ...
    break
else:
    if (prec - target_prec) > options['maxprec']:
        break

    prec = prec + max(10 + 2**i, target_prec - acc)
```

For the full sum I recorded working precisions of 57, 115, 173, 231, 289, 347 and 405 bits. The estimated accuracy was −1 bit every time. The last pass exceeded the default extra allowance of 332 bits (lines 1731–1739). This explains why the requests grow and why the evaluation eventually returns.

## Where the time goes

In `sympy/polys/rootoftools.py`, `ComplexRootOf._eval_evalf` (1005–1008) calls

```python
return self.eval_rational(n=prec_to_dps(prec))._evalf(prec)
```

`ComplexRootOf.eval_rational` (1053–1089, excerpts) scales its tolerance to the two coordinates of the current box and caches the result.

```python
rtol = S(10)**-(n + 2)  # +2 for guard digits
interval = self._get_interval()
# ...
dx = abs(interval.center[0]*rtol)
dy = abs(interval.center[1]*rtol)
interval = interval.refine_size(dx, dy)
# ...
self._set_interval(interval)
```

In `sympy/polys/rootisolation.py`, `ComplexInterval.refine_size` (2174–2182) repeats a single cut at a time.

```python
while not (expr.dx < dx and expr.dy < dy):
    expr = expr._inner_refine()
```

`_inner_refine` (2149–2164) splits the longer side, breaking ties horizontally, and keeps the half containing the root. Each step gains one bit of width in **one** coordinate. The vertical and horizontal cuts respectively call these lines in `_vertical_bisection` (1363) and `_horizontal_bisection` (1469).

```python
I_V = dup_isolate_real_roots_list([f1V, f2V], F, inf=v, sup=t, fast=True, strict=True, basis=True)
I_H = dup_isolate_real_roots_list([f1H, f2H], F, inf=u, sup=s, fast=True, strict=True, basis=True)
```

The arguments are the real and imaginary parts of the polynomial restricted to the new dividing line. To count roots on either side, SymPy needs the crossings on this line. `dup_isolate_real_roots_list` clears denominators, factors the resulting integer polynomials, then isolates and separates their real roots (648–677, excerpts).

```python
polys[i] = dup_clear_denoms(p, F, K, convert=True)[1]
# ...
for f, k in dup_factor_list(p, K)[1]:
    # ...
I_neg, I_pos = _real_isolate_and_disjoin(factors_list, K, eps=eps,
    inf=inf, sup=sup, strict=strict, basis=basis, fast=fast)
```

The midpoints acquire increasingly large denominators. I isolated quintic root 4 with `_get_interval()` first, obtaining the square with both coordinates in `(11/16, 11/8)`. Its subsequent `evalf(100)` alone took 684 more cuts, 342 per side, with 684 calls to the real isolation routine and 1,368 calls to `dup_factor_list`. The largest coefficient presented to the latter grew from 150 bits in the first 100 calls to 1,735 bits in the last 100. This makes later cuts expensive even though the degree stays small.

## Measurements

I ran the expressions in `repro.py` to completion on `3de2294ddc` with Python ground types. I wrapped the functions above with counters and elapsed-time measurements, logged `n` at entry to `eval_rational` and read the outer addition's precision and accuracy at `complex_accuracy`. I called `CRootOf.clear_cache()` before each cold run and repeated the same call without clearing it. Counts include initial isolation steps. The last column gives the fraction of cold elapsed time inside `ComplexInterval.refine_size`. Timings vary with machine load and some runs overlapped.

| Input | Outer sum passes | Largest n | Cold cuts in _inner_refine | Repeat cuts | Time in refine_size |
|---|---:|---:|---:|---:|---:|
| Full quintic sum | 7 | 129 | 3,520 | 0 | 99.6% |
| Quintic polynomial at root 4 | 7 | 128 | 902 | 0 | 99.6% |
| Quartic difference | 7 | 128 | 884 | 0 | 99.8% |
| Quintic root 4 at 100 digits | — | 101 | 724 | 0 | 98.4% |
| Quartic root 2 at 100 digits | — | 101 | 704 | 0 | 99.8% |

For the full sum, the 3,525 calls to `dup_isolate_real_roots_list` took 57.6 seconds in total, including 22.2 seconds in factorization and 35.2 in `_real_isolate_and_disjoin`. The repeat still made all seven passes and 175 calls to `eval_rational`, but took 0.064 seconds. Extending the cached quintic root from 100 to 101 digits required just six more cuts.

I varied both the cancellation and the precision limit. Omitting `-2*exp(r0)` from the full sum gave 61 accurate bits on the first pass and required 752 cuts. Adding one to the quartic difference gave 66 bits on the first pass and required 160 cuts. Keeping the zero difference but setting `maxn=18` reduced it to two passes and 280 cuts. The quintic polynomial at the **real** root still took seven passes, reached 130 digits and finished in 0.019 seconds without any complex refinement. Thus cancellation explains the demand for precision, while the cost of satisfying it depends on the kind of root.

I did not test GMPY or FLINT, reproduce the original hour-long wait, or verify the error estimates of `evalf` in general. The timeouts in the catalogue measure local performance budgets. All five evaluations terminated when allowed to run longer.

## Related issues

I searched the local SymPy and mpmath issue texts, including comments, for references to #15743 and #28486, the refinement and bisection function names, and combinations of `RootOf`, `all_roots`, `evalf`, precision and timing or hang reports. I used the same counters for candidate examples. For interrupted runs the counts are calls entered by the cutoff and times include the unfinished call.

### Duplicates

- **#28486** explicitly narrows the problem to slow complex root evaluation. I used root 11 of `x**12 - 3*x**10 + 9*x**8 - 4*x**6 + 9*x**4 - 3*x**2 + 1` from comment 3419709989. After `r.evalf()` returned, `r.evalf(100)` spent 155 seconds in `refine_size` before I stopped it, with 482 more cuts and 153 seconds in real root isolation. This duplicates the direct high-precision checks. I did not time the entire `function_range` example.
- **#31017**, section 3, first speed example. I evaluated `c**5 - c - 1 - sqrt(2)` for root 8 of `(x**5 - x - 1)**2 - 2`. It took seven passes, 906 cuts and 141 seconds, almost all in `refine_size`, and returned a residual of order `1e-128`. The repeat took 0.005 seconds. Changing the minus before `sqrt(2)` to plus gave approximately `2*sqrt(2)` in one pass and 196 cuts from cold. This duplicates the cancelling sums. The adjacent field conversion is outside this match.

### Same cause in other operations

- **#15340 and #15487** both time out in the same solver test. I ran its `solve(d*(1 + 1/d))` with `d = x**5 - x + 1`. On master I saw `_reject_by_denominator → checksol → evalf_add → eval_rational` in the stack, consistent with both reports. During a 50-second run the solver reached 132 digits for a complex root and spent 49.7 seconds in `refine_size` (2,218 complex steps overall). On SymPy 1.3 it spent 37.7 of the first 40 seconds there. Both reports concern the cost of checking candidate solutions, which also depends on the checks the solver performs.
- **#20749** asks about constructing a primitive element. I passed the three roots of `2*x**3 + x + 2` to `primitive_element(..., ex=True)`. On master `_choose_factor` called `evalf` and I saw a request for 409 digits during the run. Complex refinement took 44.9 of the first 45 seconds. On the issue-date checkout `6cd66656e6` it took 24.7 of the first 25 seconds. An intermediate version (`5d4477c8d2`) only requested up to 27 digits and completed in under a second. The caller's precision demands vary across versions.
- **#22736**, the field isomorphism timing. I ran `field_isomorphism(CRootOf(q, -1), exp(2*I*pi/5))` after resetting the root, with `q = x**4 + x**3 + x**2 + x + 1`. On the cited commit `5d4477c8d2`, `field_isomorphism_factor` evaluated a sum or difference to test equality (subfield.py, lines 150–154). It reached 125 digits and spent 24.8 of 25.6 seconds in complex refinement. Master returned the same `[1, 0]` in 0.13 seconds with a maximum request of two digits. The historical symptom was slow field comparison.
- **#22943**, comment 2220562152. I reproduced the candidate filter for `p = Poly(x**3 + sqrt(2)*x + 1, x, extension=True)` by evaluating `p(r).evalf(10, maxn=20)` for each root of `p.lift()`. It selected indices 1, 4 and 5, reached 42 digits for both selected complex roots and spent 17.3 of 18.2 seconds in complex refinement.
- **#24942**, comment 2925225313, and **#28507**, comment 3451007390. I ran `all_roots(..., extension=True)` on `sqrt(2)*x**2 + x + 1` and `x**5 + sqrt(2)*x + 1` respectively. Both stacks went through `Poly._which_roots` (polytools.py:4013), `evalf_add` and `ComplexRootOf._eval_evalf`. The quadratic spent 13.4 of 13.6 seconds in `refine_size`. The quintic spent 33.3 of the first 35 seconds there. Like #22943, these are slow searches through lifted candidates. I link only the filtering examples, excluding the general request for algebraic coefficient support, the Jordan form hang and the eigenvector domain exception.

For historical runs I used separate worktrees. To import older code on Python 3.13 I supplied compatibility aliases for removed collections, gcd and version APIs in the test process. I did not bisect the solver or number-field regressions.

### Candidates excluded

- **#6393** used a real root. Its example returned `-12.7530479110482` with zero complex steps. **#9019** concerned strict interior tests on an interval boundary in an older algorithm. Today its root of `x**2 + 1` evaluated to `-1.0*I` in 0.3 seconds. **#6394** discusses code duplication between two numerical methods.
- **#14291** concerns separating pairs with equal real parts and **#31498** shows a loop in `_refine_imaginary`. Both main products returned all their roots here without entering `eval_rational`. **#28527** and **#28425** compare eager isolation during root enumeration with constructing symbolic roots. On master `all_roots(x**10 + x + 1)` and `randMatrix(10, seed=42).eigenvals()` made no complex refinement calls. Their reports give no evidence of high-precision numerical evaluation.
- **#15753** concerns symbolic power reduction. **#16015** concerns solution verification, including the same quintic. The exponential form completed with an unsimplified zero residual. For the sine and cosine form in comment 467547947, just 0.31 of the first 14 seconds went to complex `refine_size`. **#18377** concerns ODE test organization.
- **#23677** also mentions slow root evaluation. I counted the real roots of the two distinct cubics and five distinct quintics appearing in its explicit `CRootOf` inputs. All seven polynomials had only real roots. **#19732** reports a failure to choose a minimal-polynomial factor with radicals and a float. **#28606** identifies the cost of building a field from several square roots, without evidence of complex root refinement.
- **#23163** spent the first four seconds of the real trigonometric solve without any `eval_rational` calls. **#23211** attributes the cost to operations on explicit radicals and presents `CRootOf` as the fast case. **#19164** proposes a numerical equation solver and supplies no matching failure in the cited discussion.

I did not search pull requests or separate discussion boards systematically, reproduce every incidental benchmark, or test every solver and matrix example that mentions roots. I did not infer a match solely from a shared low-level function in a traceback.
