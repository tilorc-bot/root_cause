`nonlinsolve` loses the equations restricting `y` when it replaces each `ConditionSet` inside a union with its base set. Separately, it discards the unresolved complex solutions for `x` and returns only the principal logarithm from the real pass.

## How the second coordinate becomes unrestricted

The two failing checks **exclude (log2(2.5), -1)** and **sums 4 and 10 exclude (1, 1)** both exercise this path. Line numbers refer to `sympy/solvers/solveset.py` at `3de2294ddc`. I traced the calls with Python line tracing, recording solver returns, the values passed to the nested helpers and the branch dictionaries.

For the reported system, `nonlinsolve` passes both equations to `substitution` at line 4128 with `poly_sol = [{}]`, no denominators and no radical transformations. In the real pass of `_solve_using_known_values`, the first equation gives `x = log(3 - 2**y)/log(2)`. The reciprocal assignment for `y` depends on the already chosen `x` and is skipped at 3631–3636. Line 3548 evaluates `eq2 = eq.subs(res).expand()` for the next equation. I obtained the following intermediate results, also reproducible separately.

```python
q = 4**y + 4**(log(3 - 2**y)/log(2)) - 5
solveset_real(q, y)
# {0, 1}
solveset_complex(q, y)
# Union(ConditionSet(y, Eq(2**y - 2, 0), Complexes),
#       ConditionSet(y, Eq(2**y - 1, 0), Complexes))
```

This is consistent with `q = 2*(2**y - 1)*(2**y - 2)`. Lines 3595–3599 combine the results.

```python
if index > 0 and solver == solveset_real:
    # one symbol's real soln, another symbol may have
    # corresponding complex soln.
    if not isinstance(soln, (ImageSet, ConditionSet)):
        soln += solveset_complex(eq2, sym)  # might give ValueError with Abs
```

The union already contains both real roots. Adding them leaves the two conditional sets in a `Union`. I checked membership in the sum at `-1, 0, 1` and obtained `False, True, True`. The restriction is still intact here.

The top-level `isinstance(soln, ConditionSet)` test at line 3610 fails for a union. The first call to `_extract_main_soln` (3621) collects each non-finite union member as an element via `sol += FiniteSet(sol_arg2)` (3415). The loop at 3624–3629 calls the helper again on each element. Now the following lines apply (3391–3393 and 3433–3435).

```python
if isinstance(sol, ConditionSet):
    # extracts any solution in ConditionSet
    sol = sol.base_set
# ...
if not isinstance(sol, FiniteSet):
    sol = FiniteSet(sol)
return sol, soln_imageset
```

Both calls returned `{Complexes}`. Neither predicate was recorded. At 3629, `sol = set(sol).pop()` therefore takes the sole element `S.Complexes`. The guard at 3642, `if isinstance(v, Expr) and isinstance(sol, Expr):`, skips substitution into the old `x` expression. Line 3654 still executes `rnew[sym] = sol`. I saw two identical dictionaries with `y: Complexes` before deduplication. The resulting `{(log(3 - 2**y)/log(2), Complexes)}` admits `y = -1`, giving a second-equation residual of `3/2`.

With sums 4 and 10 the real roots were `0` and `log(3)/log(2)`. The same two calls stripped the conditions `2**y = 1` and `2**y = 3`. The family now admits `(1, 1)`, whose squares sum to 8.

**Isolation experiment.** I wrapped `solveset_complex` in memory to return `EmptySet` only to line 3599, leaving the separate complex pass untouched. The outputs became `{(0, 1), (1, 0)}` and the two permutations of `(0, log(3)/log(2))`. Both spurious points disappeared. The missing complex solution remained missing.

## Why the shift in x is missing

The failing check **include (0, 1) shifted by one x period** uses `T = 2*pi*I/log(2)`. Direct substitution of `(T, 1)` gives zero in both equations. At `y = 1` the real pass's logarithm gives only zero. The control shifting `y` passes because `y` is unrestricted and `2**(1 + T) = 2`.

I ran `invert_complex(f, 0, x)` on each original left side. It stopped at `(2**x, {3 - 2**y})` and `(4**x, {5 - 4**y})`. In `_invert_complex` the power special case at 543–549 requires `if expo.is_Rational and g_ys == FiniteSet(0):`. The periodic inverse at 560 starts with `if isinstance(f, exp) or (f.is_Pow and f.base == S.Exp1):`. Neither applies. I also called `_transolve` directly. The isolated power fails its `if lhs.is_Add:` test at 2395, leaving the conditional result from 2385. Both complex conditions still admit `x = T` at `y = 1`.

In the separate complex pass (3670–3671) the four attempts, one per equation and symbol, all returned top-level conditional sets. This time `_solve_using_known_values` takes lines 3610–3616.

```python
if isinstance(soln, ConditionSet):
    if soln.base_set in (S.Reals, S.Complexes):
        soln = S.EmptySet
        # don't do `continue` we may get soln
        # in terms of other symbol(s)
        not_solvable = True
        total_conditionst += 1
```

No new branch is appended. The complex pass returned `[{}]` with counts `(4, 4)`, the real pass counts `(3, 0)`. The system fallback at 3679–3680 uses totals across **both** passes.

```python
if total_conditionset == total_solveset_call and total_solveset_call != -1:
    return _return_conditionset(eqs_in_better_order, all_symbols, exclude)
```

The counters start at `-1`, so the comparison was `3 == 6`. The empty dictionary is skipped at 3699–3701. This leaves no representation of the unresolved complex branch. As a diagnostic I made every real call return its unevaluated equation in a `ConditionSet` over the reals. The fallback then returned both original equations over `Complexes**2`. Its membership test accepted `(T, 1)` and rejected `(log(5/2)/log(2), -1)` using exact rationals.

## Related issues

I searched SymPy issue bodies and comments for `nonlinsolve`, both nested helper names, the powers and logarithms, `ConditionSet`, `Complexes` and references to the closest reports. I compared the intermediate sets and assignments on master.

### Matches

- **#19814, #30849 and #31275 V277** duplicate the exponential-system failure. I ran `[2**m - 2**(2*n), 4*2**m - 2**(4*n)]` with ordinary symbols (#19814 and V277) and real symbols (#30849). The real pass found `n = 1`. The union members for `2**n = ±2` both became `Complexes` at 3393, admitting `(0, 0)` with residual 3. Suppressing just the extra call at 3599 gave `{(log(4)/log(2), 1)}` in both runs. V277 identifies the test asserting the erroneous family.
- **Historical check for #19814 and #17594.** I ran both original systems on `d726f16edf` from 2 February 2021. I used a scratch checkout with a compatibility import for Python's removed `distutils.version.LooseVersion` using pip's vendored `Version`. Both raised the reported `ConditionSet` attribute error at the same `rnew[k] = v.subs(sym, sol)` (then line 3185). The traceback locals showed a union member still stored as a `ConditionSet` being substituted into the logarithm. Today's extraction and expression guard explain the change in symptom.
- **#29315** duplicates the unrestricted coordinate. For `[x+y-4, 2**x+2**y-10]` I saw `{1, 3}` and conditions `2**y = 2` or `8`. Both passes stripped those predicates at 3393. Suppressing the call at 3599 restored the real pairs alongside the still-invalid `(4-y, Complexes)` from the complex pass. This isolates the common error in extraction.
- **#27191** shares the extraction error with a different symptom. I ran the posted matrix system with complex entries and monitored lines 3393 and 3548. A union containing a condition on `u_2_2` produced `u_2_2: Complexes`. Substitution into a later equation containing its conjugate raised the reported `AttributeError` for `_eval_conjugate`.
- **#17566, comment 903165581, and #31275 V275** share only the missing complex branches. With `9**y` in place of `4**y`, the four complex calls again returned conditions and the global fallback was bypassed. I verified `(1 + T, 0)` satisfies both equations, is absent from the reported logarithmic family and is admitted when forcing the fallback. The original recursion report and the spurious free `y` are outside this link. Here the reduced real equation gives a single top-level condition. Line 3664 retains the previous partial result when `newresult` is empty, and 3710 fills in `y` with itself. No union member goes through 3393.

### Other candidates and limits

- **#26798** also crashed at 3548, but I traced `v00: Complexes` to a `Complement`. No conditional set reached 3393.
- **#19343, #21957 (logarithms) and #22051 (the two-equation exponential comment)** dropped individual unresolved equations and left free parameters. None stripped a union of conditions or lost an independent logarithmic period as here.
- **#18552 and #19587** reported recursion. I obtained the real pair `(-log(81)/log(3), 1)` with no recursion or stripped union. **#21951** stopped on the complex `Abs` guard. **#24060** had `nan` and image sets in the union before extraction.
- **#16877** returned both sine branches. **#21022** returned four branches with symbol order `[x, y, z, k, p, d, abc, efg]`. **#21908** returned both points and **#22723** returned `(E, ±1)`. None reproduced the conditional extraction failure.
- **#11307 and #17567** concern standalone `solveset`. I confirmed the conditional answers for `2**x = 4` and `2**x = 3`. They preserve the predicates, as does the input to `substitution` here. **#10688** has two dependent powers and returned a finite set from a different path. **#17940** returned an image set for the nested exponential.

I also screened several reports by their traceback or reproducer alone. **#12346** failed during final set construction, **#24787** during iteration after recasting symbols and **#24269** involved a `ProductSet` with no evidence of a stripped conditional member. **#31286 V9 and V11** concern validation after radical elimination, which the trace for #17594 never enters.

I did not search mpmath, external links or unmirrored material, run every tracker hit, or bisect the history. I checked representative points and the traced branches, without testing all possible set representations or running the full SymPy suite.
