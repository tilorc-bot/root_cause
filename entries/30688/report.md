`reduce_inequalities` moves a factor to the other side after a sign test that asks whether `is_positive` and `is_negative` are *both* unknown, when it needs one of them to be known to be `True`. The factor `x**2 + 1` has `is_positive = None` and `is_negative = False`, so it passes the test, and the next line then treats everything that is not `is_positive` as negative and reverses the inequality.

There is one failing check, `x**2*y + y >= 1 for y`, and one cause.

## What goes wrong

1. `reduce_inequalities` replaces every plain symbol by an extended real one (`sympy/solvers/inequalities.py`):

   ```python
   # make vanilla symbol real
   recast = {i: Dummy(i.name, extended_real=True)
       for i in gens if i.is_extended_real is None}
   ```

   An extended real `x` may be infinite, and `is_positive` implies finite. So for `a = x**2 + 1` the assumptions are `is_extended_positive = True`, `is_positive = None`, `is_negative = False`, `is_zero = False`. These values are right.

2. `_solve_inequality` (same file, lines 932-942) factors the left side as `a*y` and decides whether to divide by `a`:

   ```python
   if (a.is_zero != False or  # don't divide by potential 0
           a.is_negative ==
           a.is_positive is None and  # if sign is not known then
           ie.rel_op not in ('!=', '==')): # reject if not Eq/Ne
       e = ef
       a = S.One
   rhs /= a
   if a.is_positive:
       rv = ie.func(e, rhs)
   else:
       rv = ie.reversed.func(e, rhs)
   ```

   The chained comparison means `a.is_negative == a.is_positive and a.is_positive is None`: it is true only when both are `None`. Here it is `False == None`, so the division is not refused.

3. `if a.is_positive` then sees `None`, and the `else` branch, which is right only for a negative factor, reverses `>=` to `<=`.

The two steps disagree about what "sign known" means. The first lets through "not negative, positivity unknown"; the second reads that as "negative". The function's docstring states the intended rule: "no division by an unsigned value is attempted unless the relationship involves Eq or Ne".

The `-oo < y` in the output is a by-product. The reversed relation is true at `y = -oo` and the original is not, so the code just below adds a condition to exclude that point.

## How I know

**Trace.** I ran a copy of the module with prints at the test and at the branch:

| Call | `a` | `is_positive` | `is_negative` | sign test refuses | branch |
|---|---|---|---|---|---|
| issue's example, plain symbols | `x**2 + 1` | `None` | `False` | no | reverse (wrong) |
| same, `real=True` symbols | `x**2 + 1` | `True` | `False` | no | keep (right) |

**Changing one thing at a time.** Each change was applied alone to a clean copy and `repro.py` was run on it. These are experiments to locate the cause, not proposed fixes.

| Change | Failing check | Controls |
|---|---|---|
| none | BUG | OK |
| sign test refuses unless `is_positive` or `is_negative` is `True` | OK | OK |
| branch tests `is_extended_positive` instead of `is_positive` | OK | OK |
| symbols recast with `real=True` instead of `extended_real=True` | OK | OK |

So the wrong answer needs all three: the extended real symbols, the sign test that lets the factor through, and the branch that reads `None` as negative.

**Other factors.** Calling `_solve_inequality(a*y >= 1, y)` directly, with `y` real and the symbols in `a` extended real:

| `a` | `is_positive` / `is_negative` | Result |
|---|---|---|
| `exp(x)`, `Abs(x) + 1`, an `extended_positive` symbol | `None` / `False` | `y <= 1/a`, wrong |
| `-x**2 - 1`, an `extended_negative` symbol | `False` / `None` | `y <= 1/a`, right, because `else` happens to fit |
| a `nonzero` symbol | `None` / `None` | not divided, right |

The failure is therefore not specific to polynomials: it affects factors known to be extended positive but not known to be finite. `solve(exp(x)*y > 1, y)` returns `(-oo < y) & (y < exp(-x))` on master.

**It is not limited to `reduce_inequalities`.** `Piecewise` integration calls `_solve_inequality` too. With `a = Symbol('a', extended_real=True)` and `t` real, `integrate(Piecewise((1, (a**2 + 1)*t < 1), (0, True)), (t, 0, 5))` gives `5 - Min(5, 1/(a**2 + 1))`, which is 9/2 at `a = 1`; the correct value is 1/2. With `a` declared `real=True` it is right.

**History.** The sign test and the branch predate the failure: they are in `c0d14d2379` (2017), when `is_positive` was still `True` for this factor. A bisection between `28c7b257bc` (April 2019, right answer) and 1.5 (wrong answer) ends at three commits:

- `24c55a0b23` and `4bd14a7ec3`: work-in-progress commits that could not be judged. They leave the inequality undivided, because both assumptions are `None`.
- `41fcd6b3af`, "positive -> extended_positive in Add": the first commit with the wrong answer.

They belong to the change that made `positive` imply finite (PR #16666). `28c7b257bc` had already switched the symbols in this file from `real` to `extended_real`, but the sign test and the branch kept using `is_positive` and `is_negative`. Releases 1.5 and 1.9 give the wrong answer.

## What I did not check

- SymPy 1.4 and earlier: they did not import on the Python 3.13 used here, so "worked before 1.5" rests on development commits, not on a release.
- Whether the other callers (`laplace.py`, `transforms.py`, `physics/control/lti.py`) can reach the failure. I ran only `solve`, `reduce_inequalities` and `Piecewise` integration.
- The SymPy test suite with any of the three experimental changes.
- The issue's other two points, symbols assumed real and conditions on the divisor. They are design questions and no check covers them.

## Related issues

I found no other issue that reports this bug or shares its cause, so `cause.json` lists no candidates.

Considered and rejected. "Run" means I ran an example from the issue on master.

- #19173, `solve(2*x*y < z, x)` unchanged: the same lines, but the opposite outcome. The coefficient `2*y` has unknown sign and is rightly not divided; the request is to divide by the 2. Run.
- #16759, `a*b < c` left unsolved, and #7025, `x/y < 0` left unsolved: the coefficient's sign is unknown and the relation comes back unchanged. #7025 was run; #16759 shows its output.
- #30598, lost finiteness conditions: also `_solve_inequality`, but the fault is moving a possibly infinite term across the relation before any division. In its example the coefficient `-a` has unknown sign and is not divided by. Run.
- #30658, transformations of relationals: about `factor_terms` acting on a relational when infinities may cancel. No division or sign test is involved.
- #13116, #6547 and #27779: these raise `NotImplementedError` instead of returning a wrong bound. Examples from each were run.
- #30529, #25983 and #10237, wrong results from `reduce_inequalities`: a cancelled singularity, wrong and/or grouping in `reduce_rational_inequalities`, and a lost condition in a one-symbol system. None divides by a symbolic factor.
- #28462: an `And` passed as input is compared with 0.
- #28400: `_solve_inequality` on a periodic function; the solution over one period is taken for the whole.
- #31286, the review of `sympy/solvers`: I read the titles of its inequality items I1 to I9, and none describes this failure.
- #25580, whether `positive` and `extended_positive` are swapped: it asks about the same distinction, but it was closed as working correctly. The assumptions are right here too; their use is wrong.
- #28141, `exp(x)` of an extended real is reported as nonzero: a wrong assumption on `exp`. The factor `x**2 + 1` does not depend on it.
- #25627, cited by the issue: `solve` given a string, which loses the symbol's assumptions.

**How I searched.** I listed SymPy issues labelled `solvers.inequalities` or with "inequality", "inequation" or "relational" in the title; files that mention `reduce_inequalities` or `_solve_inequality`; example lines that solve an inequality in more than one name; and issue text about flipped or reversed inequalities and about `extended_real` with `is_positive`. I judged most hits by their title or matching line and opened the likely ones.

**What I did not search.** GitHub Discussions, the mpmath tracker, and pull requests beyond text matches. PR #30608, which a comment on this issue says overlaps with it, is empty in the tracker copy. I also did not look systematically for wrong integrals or transforms that might reach this code through `Piecewise`.
