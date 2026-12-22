In `nonlinsolve`, the substitution solver treats each `ConditionSet` inside a union as a candidate value and replaces it with its base set. This discards the restriction on `n` in both branches and leaves `Complexes` in the answer. The same step breaks both `nonlinsolve: reported system` and `nonlinsolve: multiplier 16`.

## Where the restriction disappears

Line numbers refer to `sympy/solvers/solveset.py` at `3de2294ddc`. I traced the local variables with `sys.settrace` while running the two systems with real symbols. At line 4128, `nonlinsolve` passes both equations to `substitution` with `poly_sol = [{}]` and no denominators. The **real pass** of its nested function `_solve_using_known_values` produces the bad tuple.

Write `c` for the multiplier. The first equation gives `m = log(2**(2*n))/log(2)`. At line 3548, `eq2 = eq.subs(res).expand()` gives `c*2**(2*n) - 2**(4*n)`. The real solver finds the correct singleton at line 3578. On this second equation lines 3595–3599 also ask for complex solutions.

```python
if index > 0 and solver == solveset_real:
    # one symbol's real soln, another symbol may have
    # corresponding complex soln.
    if not isinstance(soln, (ImageSet, ConditionSet)):
        soln += solveset_complex(eq2, sym)  # might give ValueError with Abs
```

I also called the two solvers directly on each residual. Here `C(a)` denotes `ConditionSet(t, Eq(2**t - a, 0), Complexes)` with a bound dummy `t`.

| c | Real result | Complex result | Value of soln after union |
|---|---|---|---|
| 4 | `{1}` | `Union(C(2), C(-2))` | `Union(C(2), C(-2))` |
| 16 | `{2}` | `Union(C(4), C(-4))` | `Union(C(4), C(-4))` |
| 1 | `{0}` | `{0}` | `{0}` |

For 4 and 16 the positive branch already contains the real root. The union correctly absorbs the singleton and still excludes zero, as verified with `.contains(0)`. Indeed, dividing by the nonzero `2**(2*n)` gives `2**(2*n) = c`, hence `2**n = ±sqrt(c)`.

The test `if isinstance(soln, ConditionSet):` at line 3610 sees a `Union` and falls through. Lines 3620–3629 call `_extract_main_soln` twice, first on the union and then on each member.

```python
if soln is not S.EmptySet:
    soln, soln_imageset = _extract_main_soln(
        sym, soln, soln_imageset)

for sol in soln:
    # sol is not a `Union` since we checked it
    # before this loop
    sol, soln_imageset = _extract_main_soln(
        sym, sol, soln_imageset)
    sol = set(sol).pop()  # XXX what if there are more solutions?
```

On the first call, lines 3404–3415 collect each member other than a `FiniteSet` with `sol += FiniteSet(sol_arg2)`. On the second call, lines 3391–3393 erase its predicate.

```python
if isinstance(sol, ConditionSet):
    # extracts any solution in ConditionSet
    sol = sol.base_set
```

Lines 3433–3435 wrap this domain in `FiniteSet(sol)`, so the pop yields `S.Complexes` on **both** iterations. Back in `_solve_using_known_values`, the guard at line 3642, `if isinstance(v, Expr) and isinstance(sol, Expr):`, skips `rnew[k] = v.subs(sym, sol)` because the domain is a set. Thus `m` still depends on `n`. Line 3654 nevertheless executes `rnew[sym] = sol`. I observed two identical dictionaries with `n: Complexes` at line 3666. Lines 3712–3713 retain one copy.

The separate complex pass at lines 3670–3671 encountered four top-level conditional sets and returned `[{}]`. The empty dictionary is skipped at lines 3699–3701. This explains why the `not_solvable` path mentioned in the issue does not account for the `Complexes` value.

## Experiments isolating the cause

* In a temporary in-memory copy of `substitution` I bypassed only `sol = sol.base_set` at line 3393. Both systems then returned two conditional second coordinates. Each rejected zero. This isolates the exact operation that admits the spurious pair `(0, 0)`.
* Independently, I wrapped `solveset_complex` to return `EmptySet` only for the residual in `n`, leaving the complex calls on the original equations alone. The results became `{(log(4)/log(2), 1)}` and `{(log(16)/log(2), 2)}`, equivalent to `{(2, 1)}` and `{(4, 2)}`. The multiplier 1 control gave `{(0, 0)}` throughout. Its scalar zero passes the expression guard.
* These probes test the lost restriction and the real solutions. I did not test completeness of complex branches, arbitrary bases or the full solver suite.

## Related issues

I searched SymPy issue bodies and comments for `nonlinsolve`, `substitution` calls and imports, the nested helper names and occurrences of `Complexes` in results. I compared the actual inputs and traced how candidate values were produced. A free variable or an exception mentioning a set alone was insufficient.

### Duplicates

* **#29315.** I ran `nonlinsolve([x+y-4, 2**x+2**y-10], x, y)`. After `x = 4-y`, the real roots were `{1, 3}`. Both passes extracted `Complexes` from the union for `2**y = 2` or `8`, yielding `{(4-y, Complexes)}`. Bypassing line 3393 preserved both conditions, each excluding zero. The same loss of the exponent restriction occurs twice here because both solvers can handle the linear first equation. Suppressing the complex residual in both passes left `{(4-y, y)}` instead. The complex pass then retained a partial dictionary, which took priority over the real pairs at line 3719.
* **#17594.** For `[2**x+2**y-3, 4**x+4**y-5]` the real roots for `y` were `{0, 1}`. The union for `2**y = 1` or `2` went through the same two calls and gave `{(log(3-2**y)/log(2), Complexes)}`. Suppressing the complex residual alone gave `{(0, 1), (1, 0)}`. The original complaint about combining the exponential solutions reproduces directly, though an older comment shows an exception.
* **#31275, V277.** I ran `test_issue_19814` in `sympy/solvers/tests/test_solveset.py` (lines 3755–3757). It passes by asserting the very tuple at issue. Tracing its call with unrestricted symbols showed the same two conditional branches reduced to `Complexes`. V277 explicitly reports this wrong answer.

### Shared cause with a different symptom

* **#19814.** I ran the same equations with `symbols('m n')`. On master they follow the V277 trace. I also reproduced the reported `ConditionSet.as_coeff_Mul` error on 1.6.1. The same union unpacking and pop treated a conditional branch as a single value and line 3084 tried to substitute it into the logarithm. That version predates the base-set conversion. On 1.8 I traced that conversion and the analogous exception on `Complexes` at line 3311. The common mistake is passing a conditional union member through the scalar solution loop. The historical report concerns an exception, whereas the current expression guard lets the invalid assignment reach the output. For these old tags on Python 3.13 I supplied a version comparison shim for the missing `distutils.version.LooseVersion`.
* **#24269.** I ran the six derivatives of the reported Lagrangian and logged the input and output of the inner extraction. The union included `ConditionSet(y, Eq(E*c*exp(y**2) + y, 0), Complexes)`. It became `y: Complexes`. At line 3548 the next substitution into `-4*y**2 + (d - 2*c*y)*exp(x**2 + 2*y**2) + 1` squared that set, leading to the reported `ProductSet.as_coeff_Mul` error.
* **#27191.** I ran the reported 4 by 4 matrix system `list(U*X-B) + list(U*U.H-eye(4))` with unrestricted entries. A conditional branch for the second row's norm became `u_2_3: Complexes` in the same helper. The failing frame at line 3548 substituted that dictionary into the row inner product containing `conjugate(u_2_3)`, raising the reported missing `_eval_conjugate` error. In both matrix and Lagrange multiplier examples, later equations consume the domain as an expression before the solver can return it.

### Candidates excluded

* **#17566 (also #31275 V275), #21957 (logarithms), #22413 (also V276), #28659 and #31017 W9.** In my runs a top-level `ConditionSet` reached line 3610. The partial dictionary survived and lines 3705–3711 filled a missing coordinate with the symbol itself. None passed a conditional union member through line 3393. For #17566, bypassing that line left the wrong result unchanged. The `x+exp(x)` example in **#22051** likewise hit the top-level test.
* **#26798** reproduced an error on `Complexes`, but I traced it to a `Complement(Complexes, ...)` at lines 3395–3398. **#28970** stopped on an interval at line 3602. **#24868** exceeded my 16-second probe limit without evidence of this conversion.
* **#21890 (also #31275 V278)** produced the origin in the intermediate results and lost it when line 3719 preferred parametric branches. **#29969** retained a contradictory scalar assignment in `substitution([a-1, a-2], [a])` without any conditional sets. The inconsistent polynomial system in **#22628** returned `EmptySet`.
* **#18552 and #19587** gave the real pair equivalent to `(-4, 1)`, and **#22723** gave `(E, ±1)`. **#21951** stopped at the complex `Abs` guard. **#24060** produced image sets and **#19343** left `b` free. None showed the conditional branch conversion. I also saw no such conversion for the polynomial gradient system in **#17479 and #18449** or the **#21022** system with the explicitly listed variable order.

I did not search mpmath, discussions or external links, run every search hit, or reconstruct every historical exception. The search could miss reports with the example only in an attachment or with different terminology.
