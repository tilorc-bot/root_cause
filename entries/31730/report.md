# SymPy #31730 — An inconsistent subsystem becomes an empty assignment

All four failures have one cause in `_solve_system` in `sympy/solvers/solvers.py` at `3de2294ddc`. The linear solver finds that the first two equations have no common solution. The system solver then creates one candidate with no bindings, extends it using only the third equation, and keeps it when the individual checks on the first two equations are inconclusive.

## Where the contradiction is lost

I ran `solve([exp(x) - 2, exp(k*x) - b, (y - c)*exp(x)], (x, y), dict=True)` with real symbols on clean master. I used Python's `sys.settrace` to record local variables in `_solve_system` and the return values of the final `checksol` calls.

| Failing check | (k, b, c) | Returned |
| --- | --- | --- |
| direct contradiction with y*exp(x) | (1, 3, 0) | `[{y: 0}]` |
| doubled exponent with y*exp(x) | (2, 3, 0) | `[{y: 0}]` |
| tripled exponent with y*exp(x) | (3, 7, 0) | `[{y: 0}]` |
| direct contradiction with shifted y | (1, 3, 1) | `[{y: 1}]` |

All three expressions share `x`, so they stay in one component. After `_invert`, clearing denominators and polynomial conversion (1850–1867), the trace showed two linear polynomials and just the product in `failed`. The augmented matrix had rows `[1, 0, log(2)]` and `[k, 0, log(b)]`. These logarithmic equations are equivalent to the originals for real `x` and positive right sides. Consistency requires `b = 2**k`, which fails in every row.

At 1886–1887 the trace showed `None` from `solve_linear_system`, then `[]`. The linear solver distinguishes inconsistency (`None`) from a system with all variables arbitrary (`{}`, see 2339–2343 and 2371–2375). Both give the same empty list here.

```python
                result = solve_linear_system(matrix, *symbols, **flags)
            result = [result] if result else []
```

At 1934–1938 that list becomes `[{}]`, the same starting point used when there were no polynomials to solve.

```python
    # convert None or [] to [{}]
    result = result or [{}]

    if failed:
        linear = False
```

Now `for r in result:` (1971) runs once with `r = {}`. The only equation in the loop is the product. At `soln = _vsolve(eq2, s, **flags)` (1997), I saw `[c]` for `y` and `[]` for `x`. Thus `result = newresult` (2030) installs `[{y: c}]`. The two linear constraints never enter that loop.

The final filter (2057–2061) tests the original expressions separately.

```python
    if check and not linear:
        result = [r for r in result
            if not any(checksol(e, r, **flags) is False for e in exprs)]

    result = [r for r in result if r]
```

In all four runs I recorded `None, None, True`. Substituting `y` leaves both exponentials unchanged. In `checksol` (315–362) each of the first two residuals contains a function, and `nz = fuzzy_not(val.is_zero)` gave `None`. Each equation can vanish for some `x`. These checks cannot establish whether the *same* `x` works for both. Neither returns `False`, and the dictionary is nonempty.

## Experiments isolating the failure

* In a second run on Python 3.13 I used the trace hook to set the frame's `result` back to `[]` when it was `[{}]` just before line 1937. All four wrong answers became `[]`. The consistent case `(2, 4, 0)` retained `{x: log(2)}` from the linear solver and returned `[{x: log(2), y: 0}]` in both runs.
* With either reported pair alone, the same conversion happened, but nothing extended `{}`. The first `checksol` returned `False` at 291. With plain `y` as the third equation, the component split at 1805–1839 gave solution lists `[]` and `[{y: 0}]`, whose Cartesian product was empty.
* Replacing the first pair by `x - log(2), x - log(3)` reproduced the failure even with the logarithms already explicit. With `x - 2, x - 3`, the same partial candidate reached the filter, but `checksol` returned `False` at 330 on the first residual, which contains no function or noninteger power.
* The trace intervention also lost the valid floor solution. For `p = exp(-a)/2` with positive `a`, the transformed polynomials were `x` and `2*exp(a)*x - 1`. They conflict although both original floors vanish at `p`. Normally the sine equation generates `p` and `p + pi`. The checks for `p` gave `None, True, True`, while `x - p` ruled out the other candidate. Thus the meaning of inconsistency in the transformed equations depends on the inversion.

I did not test complex branches, alternative solving modes such as `manual=True` on the four failures, or the full SymPy suite.

## Related issues

I found no other issue with evidence of the same loss of a known contradiction. I searched the local SymPy issue titles, bodies and comments for `_solve_system`, the empty-dictionary conversion, references to #31730, and reports of inconsistent systems, partial answers and extra solutions involving `solve`. PR #31735 addresses this issue and is excluded from the issue list.

I traced the following examples on master.

* **#31286, S4** also returned a partial answer. For `[x**2 - 1, (x + 1)*exp(y) - 2 - a*(x - 1)]`, line 1935 already had both roots of `x**2 - 1`. The `break` at 1994 for `x = -1` skipped line 2030, losing the extension `y = 0` for `x = 1`.
* **#31711** returned `{x: 0}` for `[x, 1/(c+1) + c/(c+1)]` solved for `x`. Only `[x]` reached `_solve_system`. The other equation was already absent after `solve` filtered the input (1088–1107).
* **#29969** gave `{(2,)}` and `{(1, 1, f)}` in its two examples. Both call `solveset.py`'s `substitution` and neither entered `_solve_system`.
* **#22133** and **#21882** concern earlier failures with disconnected systems. The former's five linear equations gave `[]` with no deferred equation in the inconsistent component. For the latter's nine equations, all eight equations of the nonlinear component reached `failed` together and the solver returned three dictionaries. Neither discarded a contradiction while solving a remaining equation. I also inspected merge `a20100fbd1`, which removed an earlier selection of only some equations during component splitting.
* **#31017, W9** gave `[]` for `[x**5-x-1-y, y**2-2]`. The polynomial solver found no candidates and `failed` was empty. No partial assignment arose.
* **#7780** and **#26080** concern representing unrestricted solutions. The constant and empty inputs returned `[]` before entering `_solve_system`. The trigonometric identity in #26080 had no polynomial subsystem at all.
* **#22859** concerns direct calls such as `checksol(sin(x), {})`, which returned `False`. **#17418** returned `[y]` for `solve(sqrt(z-x) + sqrt(y-x), z)`. Neither example entered the system solver.
* **#25781** gave both `0` and `1/2` for `solve([Eq(sqrt(x/2), x)], x, dict=True)` with real `x`. The single equation was in `failed` from the start, so creating an empty assignment discarded no constraints.

I also reviewed **#23110** (redundant or missing families for products with a common factor), **#28041** (a request for solutions conditional on compatibility of circuit coefficients) and **#25849** (a polynomial construction error for an equation without target symbols). None of those reports shows an inconsistent subsystem followed by a solution of the remaining equation.

I screened search hits by relevance and did not run every example or reconstruct older releases. I did not search mpmath, discussions or external links.
