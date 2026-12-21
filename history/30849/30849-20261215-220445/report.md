All five failures come from `substitution` in `sympy/solvers/solveset.py`. When a solution is a union of conditional sets, its helper `_extract_main_soln` replaces each `ConditionSet` with its base set. Both conditions on the exponent disappear, leaving `Complexes` as the value of the second variable. This happens even in the pass that found the correct real roots.

## Where the restriction disappears

Line numbers refer to master `3de2294ddc`. I traced the calls from `nonlinsolve` (4128) into `substitution` with `sys.settrace`, recording the reduced equations, solver returns, extracted values and solution dictionaries in both passes (3668–3671).

For the reported input, the real pass first stores `m = log(2**(2*n))/log(2)`. The alternative expression for `n` depends on the already chosen `m`, so the loop skips it at 3631–3636. At 3548, `eq2 = eq.subs(res).expand()` gives `4*2**(2*n) - 2**(4*n)`. At 3578, `soln = solver(eq2, sym)` gives `{1}`. In `_solve_using_known_values` (3595–3599) the second equation also triggers a complex solve.

```python
if index > 0 and solver == solveset_real:
    # one symbol's real soln, another symbol may have
    # corresponding complex soln.
    if not isinstance(soln, (ImageSet, ConditionSet)):
        soln += solveset_complex(eq2, sym)  # might give ValueError with Abs
```

The complex result is the union of two `ConditionSet` objects over `Complexes`, with predicates `2**n - 2 = 0` and `2**n + 2 = 0` (renaming the bound dummy). I checked that the union contains 1, excludes 5 and is unchanged by adding `{1}`. The first predicate already covers the finite root. The `FiniteSet, Set` union rule in `sympy/sets/handlers/union.py` (138–144) removes elements for which `b.contains(x) == True`, preserving the solution set at this point.

The guard at 3610, `if isinstance(soln, ConditionSet):`, sees a `Union`, so the code that sets `soln = S.EmptySet` and `not_solvable = True` does not run here. The first call to `_extract_main_soln` (3621–3622) wraps the union's nonfinite members as individual elements via `sol += FiniteSet(sol_arg2)` (3415). The next call operates on each element (3624–3629).

```python
for sol in soln:
    # sol is not a `Union` since we checked it
    # before this loop
    sol, soln_imageset = _extract_main_soln(
        sym, sol, soln_imageset)
    sol = set(sol).pop()  # XXX what if there are more solutions?
```

Now the helper sees a `ConditionSet` directly. Its relevant lines are 3391–3393 and 3433–3435.

```python
if isinstance(sol, ConditionSet):
    # extracts any solution in ConditionSet
    sol = sol.base_set
# ...
if not isinstance(sol, FiniteSet):
    sol = FiniteSet(sol)
return sol, soln_imageset
```

Each call returned `{Complexes}` as its first output, so each pop yielded `S.Complexes`. The test `if isinstance(v, Expr) and isinstance(sol, Expr):` (3642) prevents substituting this set into the earlier expression for `m`. Line 3654 still executes `rnew[sym] = sol`. Both dictionaries thus contain the original expression for `m` and unrestricted `n`. The separate complex pass encountered four top-level conditional sets and returned only `[{}]`, skipped at 3699–3701. The final `FiniteSet` (3739–3740) collapses the two identical tuples. Taking `n = 0` now gives `m = 0` and residual 3 in the second equation.

## Experiments and scope

I observed the following values immediately before the union and at extraction. Each row lost both predicates. With a linear first equation the separate complex pass also reached the same extraction.

| Failing check | Real roots for n | Conditions in the complex union | Passes that lost them |
|---|---|---|---|
| reported system | 1 | `2**n = ±2` | real |
| coefficient 16 | 2 | `2**n = ±4` | real |
| base 3 | 1 | `3**n = ±3` | real |
| first equation linearized | 1 | `2**n = ±2` | both |
| related system 29315 with real symbols | 1, 3 | `2**n = 2` or `8` | both |

I ran two independent experiments in memory on master.

* With only the assignment at 3393 bypassed, all five outputs retained two conditional second coordinates with the predicates above. This isolates the loss of the predicates.
* As a control, I supplied the corresponding finite real roots in place of each complex solver return consisting of a union of conditional sets. The five results simplified to `{(2, 1)}`, `{(4, 2)}`, `{(2, 1)}`, `{(2, 1)}` and `{(1, 3), (3, 1)}` respectively. This tests back-substitution with scalar roots. It does not establish completeness over the complex numbers.

In the unmodified coefficient-1 control both scalar solves of the reduced equation returned `{0}`. Linearizing both equations avoided `substitution` entirely. The two standalone real `solveset` checks also passed. I did not investigate how to enumerate the periodic complex branches or test the full solver suite.

## Related issues

I searched the SymPy issue bodies, titles and comments for `nonlinsolve`, the two helper names, `Complexes`, `ConditionSet`, exponential examples and cross-references. I counted cases where a conditional member of a union reaches 3393 and its base domain becomes a variable value.

* **#29315.** I traced `nonlinsolve([x+y-4, 2**x+2**y-10], x, y)` with ordinary symbols as well as the real-symbol variant. Both passes stripped the conditions `2**y = 2` and `2**y = 8`, giving `{(4-y, Complexes)}`. The finite-root control gave `{(1, 3), (3, 1)}`.
* **#17594.** With ordinary symbols, `nonlinsolve([2**x+2**y-3, 4**x+4**y-5], x, y)` found real roots `{0, 1}` for `y`. The same extraction discarded `2**y = 1` and `2**y = 2`, returning `{(log(3-2**y)/log(2), Complexes)}`. The finite-root control gave `{(0, 1), (1, 0)}`. I count the current failure to solve the system, excluding the old exception in a comment.
* **#19814 and #31275 V277.** I reran the reported equations with ordinary `m, n` and ran `test_issue_19814()` from `sympy/solvers/tests/test_solveset.py` (3755–3757). The test passes because it asserts the same unrestricted tuple. Bypassing 3393 exposed the same two predicates as for real symbols. For #19814 the link covers only the question about the solution. On `e20ad30490` near the report date, I reproduced its original exception when an entire `ConditionSet` was substituted into an expression. By `3b03b95bca`, just before PR #21929, the same call substituted `Complexes` and raised on that object instead. The PR added the `Expr` check on `sol`. For these two historical runs I used `packaging.version.Version` in place of the unavailable `distutils.version.LooseVersion` at import time.
* **#27191.** I ran the posted 4 by 4 system `nonlinsolve(list(U @ X - B) + list(U @ U.H - eye(4)), list(U))` with unrestricted entries. The real pass combined explicit roots with a complex condition on `u_2_3` from the second row's norm. I logged 3393 extracting `Complexes` from that condition and found `u_2_3: Complexes` in the failing dictionary at 3548. Substituting just that entry into the row orthogonality equation containing `conjugate(u_2_3)` reproduced the reported `_eval_conjugate` AttributeError.

### Candidates excluded

* **#17566 and #31275 V275** use `9**y` in place of #17594's `4**y`. The reduced real equation returned a single top-level `ConditionSet`. Line 3612 skipped it and the partial dictionary survived, leaving `y` free at 3710. The same distinction held in my traces of **#19343**, **#21957**, the `x+exp(x)` example in **#22051**, **#22413** (**#31275 V276**), **#28659**, the identical floor examples **#29007 and #29026**, and **#31017 W9**. None extracted a domain at 3393.
* **#26798.** The four polynomial equations reproduced the `as_base_exp` exception. The trace showed `Complexes` coming from `Complement(Complexes, {0, v10*v11/v01})` at 3395–3398. There was no conditional member.
* **#21951** raised on `Abs` in the complex pass. In **#24060** the intermediate complex solve returned a union with image sets and `nan`. Neither run extracted a conditional domain. The examples in **#21908**, **#22723** and **#21022** (fixed symbol order) returned finite tuples without that extraction.
* I found no evidence of this step in the posted tracebacks for **#12346** (ordering a finite set), **#15422** (list removal and a later arithmetic error), or **#24787** (iterating a top-level conditional result during symbol restoration). I did not rerun those examples.

I did not run every search hit, check every historical version, or search mpmath or tracker discussions. I used pull requests for context only.
