# 31286: sympy/solvers: code review and bug hunt, 89 verified defects (wrong and missing solutions in solve, solveset, dsolve, rsolve, diophantine, inequalities)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#31286](https://github.com/sympy/sympy/issues/31286) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-11-23 |
| **Updated** | 2026-11-23 |

## Body

> **AI disclosure.** This issue text and the review behind it were produced by an AI agent (Claude Code, models Claude Opus 5.5 and Claude Fable 5.2) at the request of the account owner. Each finding was reproduced twice, first by the pass that found it and then by an independent re-run of its reproducer.

This is a code review and bug hunt of `sympy/solvers`, listing **89 verified defects**: returned solutions that do not satisfy the equation, real solutions that are silently missing, wrong ODE/PDE/recurrence solutions, wrong inequality and linear-programming results, wrong Diophantine solutions, crashes on valid input, and hangs. It follows the reviews of `sympy/core` (#31279), `sympy/functions` (#31281), `sympy/series` + `sympy/calculus` (#31282) and `sympy/simplify` (#31283) and leaves out what is already listed there and in #31275. It is one umbrella issue so the items can be triaged together and split out as needed.

All links and line numbers refer to commit 2542c76f56 (master, 2026-11-20).

### Method

- The package was split by module and each part was read in full. Hypotheses were confirmed with a minimal reproducer before being kept, and the reproducers were re-run afterwards.
- Every returned solution was substituted back and the residual evaluated with mpmath; missing solutions were found independently with `mpmath.findroot` from many starting points, sign-change scans and polynomial roots. ODE, PDE and recurrence solutions were checked by numerical residuals at random points and random constants (not only with `checkodesol`, which is itself reviewed here), and against `mpmath.odefun`/`mpmath.expm` for initial value problems. Diophantine results were compared with brute-force enumeration, inequality results with dense sampling of the real line, and linear programs with scipy and vertex enumeration.
- About 120 hypotheses were checked and refuted; they are not listed.
- Each item was searched for in the existing issues and PRs. Two are already reported, at least in part: E1 = #23380 (stale fix PR #23400) and R13 = #25869 (variable-coefficient case only). Another 31 items have a related issue or PR, noted in the item; for I2 a fix was attempted in the closed PR #30152 and the expected semantics are discussed in #23028. They are kept here so the cases can be checked when those are resolved.

### Summary

| Area | Items | Examples |
|---|---|---|
| solveset.py | 12 (V1-V12) | `solveset(exp(5*x) - exp(x) - 1, x, S.Reals)` gives `EmptySet` (root 0.1547); `solveset(sqrt(x)*(x - 3) + 1, x, S.Reals)` keeps a spurious root with residual 2; `Mod(x, 5) + 2 = 0` gets solutions; `nonlinsolve([sqrt(y) + 1, x - 1], [x, y])` gives `(1, 1)` |
| solvers.py, bivariate.py | 12 (S1-S12) | `solve(x**2 + x + exp(2*x) - 3, x)` gives `[]`; `solve(exp(x) - 3*x, x)` misses a real root; `solve(gamma(x) - gamma(2*x))` gives `[]`; `nsolve(exp(-x), x, 1)` returns 22.18 without error; `inv_quick` gives a zero inverse |
| diophantine | 8 (D1-D8) | a typo in `sqf_normal` gives unsound and missed ternary solutions (`(1, 2, 1)` for `2*x**2 + y**2 - 2*z**2`); `x**4 + y**4 = 1` has no solutions; `diophantine(x**5 - x - 1)` hangs |
| ode/ode.py, subscheck.py | 12 (O1-O12) | default `dsolve(f'' + sin(x)*f)` returns a "power series" with `sin(x)` in its coefficients; contradictory `ics` are dropped (`f = 1` for `f' = 0`, `f'(0) = 2`); `checkodesol` returns `(True, 0)` for non-solutions |
| ode/single.py, nonhomogeneous.py | 7 (E1-E7) | default `dsolve` returns non-solutions for `f' - f - 1/log(x)`, `f'' - x**3*f` and `(1 + 2*x*f)*f' + f + x*f**2`; the Euler hint matches non-Euler equations and returns four constants for a second-order ODE |
| ode/systems.py, lie_group.py | 10 (Y1-Y10) | `dsolve` returns `[]` for a solvable system; the forcing term of second-order type2 systems and of the Airy hint is dropped; the `function_sum` heuristic returns non-symmetries |
| inequalities.py, simplex.py, polysys.py, decompogen.py | 9 (I1-I9) | `linprog([1], bounds=(-3, 5))` gives 0 instead of -3; `sin(x) > 0` on `[2*pi, 3*pi]` gives `False`; `compogen(decompogen(2**x))` gives 4; `lpmin` returns an infeasible point |
| recurr.py, pde.py | 19 (R1-R19) | `rsolve(n*y(n+1) - (n+2)*y(n), y(n))` gives 0 instead of `C0*n*(n + 1)`; non-integer shifts are truncated; nonlinear recurrences are silently linearised; `pdsolve` captures a user symbol named `eta` and keeps the wrong branch of a characteristic |

Several items name the root cause of a wrong test expectation already filed in #31275 (D1 for V236, D2 for V237) or of an open issue; they are linked in the item. A core defect found during this review (`sin` of an unevaluated `Add` of multiples of `pi`) was added to #31279.

Each item gives the location, a severity label, a reproducer with the output it produced, the expected result and how it was checked, and the root cause when identified. The items are in the comments below, one collapsible block per item:

- [Comment 1](https://github.com/sympy/sympy/issues/31286#issuecomment-7106919052): V1-D8 (solveset.py; solvers.py, bivariate.py; diophantine/diophantine.py)
- [Comment 2](https://github.com/sympy/sympy/issues/31286#issuecomment-7106921160): O1-I9 (ode/ode.py, ode/subscheck.py, deutils.py; ode/single.py, ode/nonhomogeneous.py; ode/systems.py, ode/lie_group.py; inequalities.py, simplex.py, polysys.py, decompogen.py)
- [Comment 3](https://github.com/sympy/sympy/issues/31286#issuecomment-7106923565): R1-R19 (recurr.py, pde.py)

