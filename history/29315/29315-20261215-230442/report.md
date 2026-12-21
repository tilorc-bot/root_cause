# How nonlinsolve loses the exponential constraint

In `sympy/solvers/solveset.py`, the `substitution` step of `nonlinsolve` discards the predicate of a `ConditionSet` in two ways. For **reported base 2 sum** and **base 3 sum**, it takes each member of a union of conditional sets to be its entire base set, giving `y: Complexes`. For **base 2 double root**, it skips a single conditional set, keeps the solution of just the first equation and fills in `y: y`. Both results admit the entire line.

## What reaches substitution

I traced the seven calls in `repro.py` with `sys.settrace` on master `3de2294ddc`. Line numbers below refer to that checkout. At line 4128, `nonlinsolve` passes both equations of each failing system to `substitution`, with `poly_sol = [{}]`. In both the real and complex passes, the first equation leaves `[{x: 4 - y}]`. In the nested `_solve_using_known_values`, line 3548 is `eq2 = eq.subs(res).expand()`. I recorded the following values at lines 3579 and 3601.

| Reduced expression | Real solver result | Complex result, also seen after the union on the real pass |
| --- | --- | --- |
| `16/2**y + 2**y - 10` | `{1, 3}` | `C(2, 8) ∪ C(2, 2)` |
| `81/3**y + 3**y - 30` | `{1, 3}` | `C(3, 27) ∪ C(3, 3)` |
| `16/2**y + 2**y - 8` | `{2}` | `C(2, 4)` |

Here `C(b, a)` abbreviates `ConditionSet(y, Eq(b**y - a, 0), Complexes)`. These are exact restrictions. Multiplication by the nonzero `t = b**y` gives a quadratic with factors `(t-8)(t-2)`, `(t-27)(t-3)` or `(t-4)**2`, respectively.

The real pass also consults the complex solver at lines 3595–3599.

```python
if index > 0 and solver == solveset_real:
    # one symbol's real soln, another symbol may have
    # corresponding complex soln.
    if not isinstance(soln, (ImageSet, ConditionSet)):
        soln += solveset_complex(eq2, sym)  # might give ValueError with Abs
```

The finite real roots already belong to the complex sets. The union absorbs them, so both passes now process the same restricted sets. The conditions are still present at this point.

## A union yields Complexes

A `Union` bypasses the top-level `ConditionSet` test at line 3610. The first call to `_extract_main_soln` at lines 3620–3622 collects the union's non-finite branches as elements of a finite set (`sol += FiniteSet(sol_arg2)`, line 3415). The loop then calls the same helper on each branch at lines 3627–3629.

```python
sol, soln_imageset = _extract_main_soln(
    sym, sol, soln_imageset)
sol = set(sol).pop()  # XXX what if there are more solutions?
```

This second call reaches lines 3391–3393 of `_extract_main_soln`.

```python
if isinstance(sol, ConditionSet):
    # extracts any solution in ConditionSet
    sol = sol.base_set
```

I saw each predicate in the table enter this block. Only `Complexes` survives, wrapped by `sol = FiniteSet(sol)` at line 3434 and unpacked at line 3629. The guard `if isinstance(v, Expr) and isinstance(sol, Expr):` at line 3642 skips substitution into `4 - y` because `Complexes` is a set. Line 3654 still executes `rnew[sym] = sol`. At line 3664 each pass already has two copies of `{x: 4 - y, y: Complexes}`. Deduplication leaves one. For example, `y = 2` violates both original base 2 predicates but belongs to their base set.

## A single condition leaves y free

For the double root, both passes take the other path in `_solve_using_known_values` at lines 3610–3616.

```python
if isinstance(soln, ConditionSet):
    if soln.base_set in (S.Reals, S.Complexes):
        soln = S.EmptySet
        # don't do `continue` we may get soln
        # in terms of other symbol(s)
        not_solvable = True
        total_conditionst += 1
```

The loop over `soln` runs zero times. I observed `newresult = []` and `result = [{x: 4 - y}]` on both passes. Lines 3664–3665 therefore keep the old branch.

```python
if newresult:
    result = newresult
```

The fallback in `substitution` at lines 3679–3680 only covers failure across **all** counted calls.

```python
if total_conditionset == total_solveset_call and total_solveset_call != -1:
    return _return_conditionset(eqs_in_better_order, all_symbols, exclude)
```

The counters start at −1. I saw 1 and 5 here, corresponding to two conditional results and six counted calls, including the successful linear solves. The remaining dictionary lacks `y`, so lines 3709–3710 execute `res[unsolved_sym] = unsolved_sym`. This admits `(3, 1)`, whose powers sum to 10. For all three failures, `unrad_changed` is empty and `nonlinsolve` returns `subs_res` directly at line 4141.

## Experiments isolating the two paths

I temporarily wrapped `solveset_complex` in memory, changing only its two calls for the reduced expression in each run. I left the real solver and the original systems unchanged. For each system I supplied three equivalent descriptions of its complex roots.

* A single `ConditionSet` with `Eq(eq2, 0)` gave `{(4 - y, y)}` in all three runs.
* A union of two conditional sets gave `{(4 - y, Complexes)}` in all three. For the double root I split `2**y = 4` into `2**(y/2) = 2` or `-2`.
* Explicit `ImageSet` families for `y = k + 2*pi*I*n/log(b)`, with integer `n` and the real roots `k` from the table, produced the corresponding periodic tuples with the opposite shift in `x`.

Thus even the same equation switches between the two wrong outputs depending on the form of the set. In the unmodified controls, the natural exponential sum already gives two `ImageSet` branches. The polynomial system finishes before line 4128. The two products reduce to constants 0 and 6 and go through the no-unknowns branch at line 3559, yielding the whole line and the empty set respectively.

## Related issues

I searched SymPy issue titles, labels, bodies and comments for `nonlinsolve` or `_solve_using_known_values` (130 matches), then screened for free variables, exponential systems, set-valued results and references to the helpers and issue numbers. I traced the following calls on the same master. The links concern the indicated behavior on these inputs. I did not reproduce historical exceptions on earlier releases.

### Same loss inside a union

* **#17594.** With `[2**x + 2**y - 3, 4**x + 4**y - 5]`, the real pass finds `{0, 1}` for `y`. After the union, line 3393 reduces both `2**y = 1` and `2**y = 2` to `Complexes`. The returned first coordinate is `log(3 - 2**y)/log(2)`.
* **#30849, #19814 and #31275 V277.** I ran `[2**m - 2**(2*n), 4*2**m - 2**(4*n)]` with real symbols (#30849) and ordinary symbols (#19814 and the V277 test). The real pass gives `{1}` for `n`, then a union with predicates equivalent to `2**n = ±2`. Both reach line 3393 and yield `n: Complexes`. The separate complex pass returns only `[{}]`. This explains the wrong answer to #19814's solution question on master. Its original exception is outside this attribution.
* **#27191.** I ran the posted 4 by 4 matrices with `nonlinsolve(list(U @ X - B) + list(U @ U.H - eye(4)), list(U))`. After a timed trace, I logged just the assignments of `Complexes` in an in-memory copy of `substitution`. The union for `u_2_3` included a conditional branch from the row norm equation. Line 3393 stripped it. The failing dictionary contained `u_2_3: Complexes` at line 3548, where the next equation took its conjugate and raised the reported `_eval_conjugate` error.

### Same loss of a top-level condition

* **#17566 and #31275 V275.** Changing `4**y` in #17594 to `9**y` left a real `ConditionSet` for `-6*2**y + 2**(2*y) + 3**(2*y) + 4 = 0`. Line 3612 discarded it and the real pass kept only the formula for `x`. The output leaves `y` free, as discussed in #17566's comments. At `y = 1` the residual is 5.
* **#21957.** For `[4*log(x) - y, 4*log(y)/x - 4]` both passes skipped `4*log(log(y)) - y = 0` at line 3612. Only `x = log(y)` and the denominator exclusion `y != 1` survived.
* **#22413 and #31275 V276.** I ran the two exponential equations in `test_issue_22413`. Both passes discarded the conditions `4*(x+1)*exp(2*x) + 1 = 0` on the `y = 0` branch and `4*y*exp(y) + E*exp(2*exp(y)) - 2 = 0` on the `x = -exp(y) - 1/2` branch. Empty `newresult` left both unrestricted families in the answer.
* **#29007 and #29026.** I ran the identical `[floor(x) - 5, y - x - 1]` example from each. Both passes discarded the floor condition first, kept `[{}]`, then solved just the line and returned `{(y - 1, y)}`.
* **#31017 W9.** For `[x**5 - x - 1 - y, y**2 - 2]`, the two values of `y` survived. Both passes skipped the resulting conditional quintics at line 3612 and left `x` free. This attribution covers only `nonlinsolve`.
* **#28851.** For `[re(x) - 1, im(x) - 2]` the real pass rejected `x = 1`. The complex pass discarded both conditions at line 3612. As with the double root, a successful real solve prevented the global fallback. Here only empty dictionaries remained, so line 3699 skipped them and the result was `EmptySet`. Replacing just the real solver's `{1}` with the equivalent real condition on `re(x)` made the counters equal and returned the conjunction over the complex domain.

### Candidates excluded and limits

* **#26798** reproduced the `as_base_exp` error. Its `Complexes` assignments came from extracting `Complement` branches at lines 3395–3398. No conditional branch reached line 3393.
* **#21957's polynomial example, #23043, #23350, #24185 and #31275 V278** had isolated points at line 3715 that disappeared when line 3719 preferred parametric branches. No predicate was stripped on either path above.
* **#17941** gave an empty real solve in the constant-exponent example and an `Abs` exception in the other. **#28742** also stopped at the complex `Abs` guard and **#28970** at an unsupported interval. **#19050** and **#24060** produced `ImageSet` branches without either loss.
* **#19343** reported a `ValueError` in denominator checking. Its current input does lose a condition on `b` and returns `{(12/e, b)}`, but the issue only reports the earlier exception. **#12346** now gives four points without visiting either path. **#24787** timed out after 8 seconds traced and 35 seconds untraced. I could not connect its reported iteration error to either path.
* **#21908** and **#22723** now return the reported isolated solutions. In #22723 the skipped condition belongs to an invalid `x = 0` branch and the two valid branches populate `newresult`. **#22051** and **#22628** give `EmptySet` for inconsistent systems. **#30522** retains the denominator exclusion. **#31286 V9 and V11** involve radical checks. The first examples gave a spurious polynomial point and an error with an `ImageSet`, respectively, without these losses.
* **#19072** has no usable equations in the mirror. I did not follow external links, search mpmath or discussions, run every textual match, or investigate unrelated performance reports. I did not establish when either behavior began, test general systems with further equations after a skipped condition, or run the full SymPy suite.
