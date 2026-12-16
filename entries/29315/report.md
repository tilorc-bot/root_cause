`nonlinsolve` loses the exponential equation in `substitution`. For a union of conditional solutions it takes each `ConditionSet`'s entire base set as a solution. For a single `ConditionSet` over the reals or complexes it discards the condition and can return an earlier partial solution. These paths explain the two different unrestricted answers in the checks.

## Where the restriction disappears

Line numbers refer to `sympy/solvers/solveset.py` at `3de2294ddc`. I traced the calls and local variables with `sys.settrace`. In all four failing checks, `nonlinsolve` passes both equations and `poly_sol = [{}]` to `substitution` at line 4128. Its real and complex passes (3668–3671) each first obtain `{x: 4 - y}`. In the nested `_solve_using_known_values`, line 3548 is

```python
eq2 = eq.subs(res).expand()
```

This gives `16/2**y + 2**y - T` for total `T`. I also called `solveset_real` and `solveset_complex` directly on this expanded expression. Write `C(a)` for `ConditionSet(y, Eq(2**y - a, 0), Complexes)`.

| Checks | Real result | Complex result | Final tuple |
| --- | --- | --- | --- |
| Both reported system checks, T = 10 | `{1, 3}` | `Union(C(2), C(8))` | `(4 - y, Complexes)` |
| Sum of powers is 17 | `{0, 4}` | `Union(C(1), C(16))` | `(4 - y, Complexes)` |
| Sum of powers is 8 | `{2}` | `C(4)` | `(4 - y, y)` |

These conditional answers express the right restrictions. Multiplying by the nonzero `t = 2**y` gives `t**2 - T*t + 16 = 0`. For 10, I checked membership in the union at 1, 2 and 3 and again after adding `2*pi*I/log(2)`, rewriting the powers as exponentials and simplifying. Both times I got true, false, true.

The real pass also sees the complex answer. At lines 3595–3599, with intervening comments omitted,

```python
if index > 0 and solver == solveset_real:
    if not isinstance(soln, (ImageSet, ConditionSet)):
        soln += solveset_complex(eq2, sym)  # might give ValueError with Abs
```

Set addition takes the union. In all three runs I verified that this union equals the complex answer since it already contains the real points. The condition is still present at line 3610.

### Totals 10 and 17

The outer `Union` bypasses the `isinstance(soln, ConditionSet)` test at 3610. The first call to `_extract_main_soln` at 3621 packs the union members into a finite set via `sol += FiniteSet(sol_arg2)` (3415). The loop at 3624–3629 calls the helper again on **each member**. This time it executes lines 3391–3393 and 3433–3435.

```python
if isinstance(sol, ConditionSet):
    # extracts any solution in ConditionSet
    sol = sol.base_set
...
if not isinstance(sol, FiniteSet):
    sol = FiniteSet(sol)
return sol, soln_imageset
```

I saw each call return `({Complexes}, {})`. The predicate has gone. The caller takes the sole element and constructs an assignment (3629, 3641–3647, 3653–3654, excerpts).

```python
sol = set(sol).pop()  # XXX what if there are more solutions?
...
for k, v in res.items():
    if isinstance(v, Expr) and isinstance(sol, Expr):
        ...
        rnew[k] = v.subs(sym, sol)
...
if sol in soln_imageset.keys():
    ...
else:
    rnew[sym] = sol
```

Here `sol` is the set `S.Complexes`, so the expression substitution is skipped and `x` remains `4 - y`. The assignment to `y` still runs. Each pass produced two identical dictionaries `{x: 4 - y, y: Complexes}` and counted zero unresolved conditions. They collapse to one tuple. This explains both the integer and shifted counterexamples.

### Total 8

Here the top-level test succeeds. In `_solve_using_known_values` (3610–3616 and 3664–3666),

```python
if isinstance(soln, ConditionSet):
    if soln.base_set in (S.Reals, S.Complexes):
        soln = S.EmptySet
        # don't do `continue` we may get soln
        # in terms of other symbol(s)
        not_solvable = True
        total_conditionst += 1
...
if newresult:
    result = newresult
return result, total_solvest_call, total_conditionst
```

The loop over `soln` has no values of `y` to try. I saw `newresult = []` and each pass returned `([{x: 4 - y}], 3, 1)`. The fallback in `substitution` (3679–3680) only applies when **all** counted calls were conditional.

```python
if total_conditionset == total_solveset_call and total_solveset_call != -1:
    return _return_conditionset(eqs_in_better_order, all_symbols, exclude)
```

The two counters start at −1 and reached 1 and 5 respectively. The successful calls on the linear equation prevent the fallback. Line 3710, `res[unsolved_sym] = unsolved_sym`, fills in `y: y`. In both paths `unrad_changed` was empty, so `nonlinsolve` returns `subs_res` unchanged at 4141.

## Experiments separating the paths

I temporarily wrapped only `solveset_complex` for the expanded scalar residuals, leaving the input systems and real solver unchanged. Returning the equivalent single `ConditionSet(y, Eq(eq2, 0), S.Complexes)` for 10 or 17 changed the output to `{(4 - y, y)}`, exactly as for 8. In a separate run I supplied the same complex roots as integer-indexed `ImageSet` families `k + 2*pi*I*n/log(2)`, one per real root `k` in the table. All seven checks passed in this experiment. This isolates the dependence on the representation of the scalar answer.

On unmodified master the three controls all reach the no-unsolved-symbol branch at 3559. The redundant exponential reduces to zero. Fixing `y` at 1 or 2 gives residuals 0 and −2 respectively, so the former point survives and the latter is rejected. I checked sampled coordinate membership, without assessing every complex branch or the binding of parameters between coordinates in general `ImageSet` output. I did not investigate why the scalar solver leaves these powers implicit.

## Related issues

I searched the SymPy issue bodies and comments for `nonlinsolve`, `substitution` calls, the helper names, the powers and references to the matching issues and tests. I reran the following systems on master and traced the same intermediate values. The comparisons concern the reported solver behaviour, including specific examples in comments.

### Duplicates of the unrestricted Complexes result

- **#30849 and #31275 V277.** I ran `[2**m - 2**(2*n), 4*2**m - 2**(4*n)]` with the real symbols of #30849 and also with the plain symbols of the test in V277. After solving for `m`, the real result for `n` is `{1}`. The augmented result has two conditions for `2**n = ±2`. Both become `Complexes`, yielding `(log(2**(2*n))/log(2), Complexes)`. This admits `(0, 0)`, which leaves residual 3.
- **#17594.** With `[2**x + 2**y - 3, 4**x + 4**y - 5]`, the real pass found `{0, 1}` for `y`, then extracted `Complexes` from both `C(1)` and `C(2)`. Master returned `(log(3 - 2**y)/log(2), Complexes)`. I count the unsolved exponential system on master here, separately from the historical exception in a comment. In all three examples the same power substitution produces the same erroneous unrestricted coordinate as in #29315.

### Shared causes with different symptoms or systems

- **#27191.** I ran the posted 4-by-4 system `list(U @ X - B) + list(U @ U.H - eye(4))` and logged which set produced each `Complexes` assignment. A union member constraining `u_2_3` and its conjugate became `u_2_3: Complexes` at the same extraction step. Substitution into the next row orthogonality equation hit `conjugate(u_2_3)` and raised the reported `_eval_conjugate` error before a tuple could be returned.

The following cases share the **single-condition** path of the total-8 check. In each run, the top-level condition became `EmptySet` and the aggregate fallback was bypassed. The resulting wrong answers differ from the union extraction in the original report.

- **#17566 and #31275 V275.** Changing `4**y` in #17594 to `9**y` gave a single real condition on `2**(2*y) - 6*2**y + 3**(2*y) + 4`. The earlier logarithmic assignment survived with free `y`. At `y = 1` the residual is 5. This concerns the wrong answer in the comments, independent of the earlier recursion error.
- **#21957.** For `[-y + 4*log(x), -4 + 4*log(y)/x]`, both passes lost the condition `4*log(log(y)) - y = 0`. Only `x = log(y)` and a denominator exclusion at `y = 1` survived. For example `y = E` fails the lost equation.
- **#22413 and #31275 V276.** Running the two equations of `test_issue_22413` produced branches `y = 0` and `x = -exp(y) - 1/2`. Both second-equation conditions were discarded in each pass, leaving both families free. On the former branch the lost residual is `4*(x + 1)*exp(2*x) + 1`. This is the wrong answer discussed after the original exception.
- **#28659.** In the four-equation system with logarithms, both passes solved for `x, u, y` and discarded the remaining condition on `z`. Substituting the returned tuple at `z = 0` gave a first residual of approximately −1.6566. The match is the spurious family in the discussion, excluding the original `GeneratorsNeeded` error.
- **#31017 W9.** For `[x**5 - x - 1 - y, y**2 - 2]` both quintics after `y = ±sqrt(2)` gave conditional sets in both passes. The empty update kept both partial assignments with unrestricted `x`. This concerns only `nonlinsolve`.
- **#29007 and #29026.** Both report `[floor(x) - 5, y - x - 1]`. The condition was dropped on the first equation in both passes. The second then produced `(y - 1, y)`, which even allows `x = 0`. **#22051** has the same order of events in its comment with `[y*(exp(x)+1), x+exp(x)]`. The solver processes `x+exp(x)` first, drops its condition and later accepts `(x, 0)` even at `x = 0`.
- **#28851.** For `[re(x)-1, im(x)-2]`, the complex pass discarded both conditions. The real pass had solved `x = 1` before rejecting it, so the combined counts were unequal. With no nonempty assignment to retain, the same loss of conditions gave `EmptySet` despite the solution `1 + 2*I`.

### Candidates excluded

- **#19814** reports a specific `ConditionSet.as_coeff_Mul` exception on the system of V277. I reproduced it on SymPy 1.6.1. That version substituted a whole `ConditionSet` into an expression before the base-set extraction existed. On 1.8 I saw extraction followed by an exception on `Complexes` instead. I counted the current wrong result under V277. The #17594 system showed the same historical distinction. For these older tags I supplied `packaging.version.Version` as the missing `distutils.version.LooseVersion` import on Python 3.13.
- **#26798** raised `as_base_exp` in the posted bilinear system. Logging the origin of `v00: Complexes` showed `Complement(Complexes, {0, v10*v11/v01})`. No conditional member was stripped. **#24787** shows iteration over a returned `ConditionSet` during symbol replacement in its traceback. **#28742** on 1.14.0 skipped `Abs` via an explicit `continue` in the complex pass. Master raises on `Abs` for that system and for **#21951**. The latter also skipped an equation involving `Abs` on 1.8.
- **#22723** now gives `(E, ±1)`. The conditional branch at `x = 0` does not survive the nonempty update. **#21908** now returns both points, **#23318** returns a numerical point, and **#23350** returned `EmptySet` without a conditional solve. The body and final polynomial example of **#22051** gave `EmptySet` and `(1/y, y, 0)` respectively.
- The polynomial comment in **#21957** and **#31275 V278** omit an isolated origin. Neither trace counted a conditional solve or extracted a conditional member. **#22874** and **#24060** already had `nan` alongside image sets before extraction. **#21511** matched the powers in a simplification example outside `nonlinsolve`.
- **#19072** has no system in the tracker copy. **#23637** reports a crash and resource exhaustion in polynomial solving. I found no trace of a discarded condition there. **#31286 V9 and V11** concern radical verification and a set-valued result during that verification. The power systems here never enter that block.

I did not search mpmath, pull requests, discussions or external attachments. I screened search hits by relevance and did not rerun every solver issue, reconstruct every historical failure or check the other solvers in multi-solver reports.
