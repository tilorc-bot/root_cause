# Cause

`Sum.doit()` turns the series into a hypergeometric function and replaces that function by a closed form that is only valid for `z != 0`. The guard attached to the closed form is the convergence condition of the series, which is true at `z = 0`. So at `x = 0` the `Piecewise` selects a formula that is `zoo + nan` there, although the hypergeometric function it replaced is 1 and the sum is 0.

There is one failing check, `doit then subs x=0`, and it has this one cause.

## What happens, step by step

`doit()` moves one factor `x` outside the sum and evaluates `Sum((-1)**n*x**(2*n)/(2*n + 1), (n, 1, oo))`.

1. `_eval_sum_hyper` (`sympy/concrete/summations.py`, lines 1386-1389) writes this as `-x**2/3 * hyper((1, 3/2), (5/2,), -x**2)`, which is correct at `x = 0`, and then returns

   ```python
   h = hyper(ap, bq, x)
   f = combsimp(f)
   return f.subs(i, 0)*hyperexpand(h), h.convergence_statement
   ```

   The first item is the expanded formula, the second the convergence condition of the *unexpanded* `h`. Nothing records where the expansion is valid.

2. `_hyperexpand` (`sympy/simplify/hyperexpand.py`) handles zero only when the argument is already known to be zero (lines 1968-1969):

   ```python
   if z.is_zero:
       return S.One
   ```

   Here `z = -x**2`, and `is_zero` is `None`. It goes on to the table formula for `hyper((1/2, 1), (3/2,), z)` (lines 133-135), whose basis function is defined in `sympy/functions/special/hyper.py` (lines 949-955) as

   ```python
   """ Represent hyper([1/2, 1], [3/2], z) == atanh(sqrt(z))/sqrt(z). """
   ```

   That is already 0/0 at `z = 0`. The operators that shift the parameters to `(1, 3/2), (5/2,)` add further `1/z` coefficients. The result is `3/x**2 - 3*atan(x)/x**3`, with no condition on `x`.

3. `eval_sum_hyper` (line 1449) pairs the two: `return Piecewise(res, (old_sum, True))`. The value is

   ```
   x*Piecewise((-x**2*(3/x**2 - 3*atan(x)/x**3)/3, Ne(x**2, -1) & (Abs(x**2) <= 1)),
               (Sum((-1)**n*x**(2*n)/(2*n + 1), (n, 1, oo)), True))
   ```

4. `.subs(x, 0)` makes the first condition `True`, so the first branch is used. Inside it `3/x**2` is `zoo` and `atan(x)/x**3` is `nan`. The factors `x` and `x**2` in front cannot repair that: `0*nan` is `nan`.

`Piecewise` and `subs` do what they should with the expression they are given. The singularity is removable, but the information that the value at 0 is 1 is lost in step 2.

## How I know

All runs are on `3de2294ddc`.

- **Trace.** I wrapped `_eval_sum_hyper`, `hyperexpand`, `_hyperexpand`, `apply_operators` and the formula lookup. In the reported example `hyperexpand` receives `hyper((1, 3/2), (5/2,), -x**2)`, whose value at `x = 0` is 1, and returns `3/x**2 - 3*atan(x)/x**3`, whose value at `x = 0` is `nan`. This is the first step where the value at 0 is lost.
- **Leave out the expansion.** With `hyperexpand` replaced by the identity, the same `doit()` gives the same `Piecewise` with `hyper` in it, and `.subs(x, 0)` gives 0.
- **Keep the expansion, supply only the value at 0.** With `hyperexpand(h)` replaced by `Piecewise((1, Eq(x, 0)), (hyperexpand(h), True))`, `.subs(x, 0)` gives 0, and the value at `x = 1/2` is still `atan(1/2) - 1/2`. So the missing value at 0 is all that is wrong.
- **`hyperexpand` alone.** `hyperexpand(hyper(a, b, z)).subs(z, 0)`, where the correct value is always 1:

  | `a; b` | expansion | at `z = 0` |
  |---|---|---|
  | `1, 3/2; 5/2` | `3*atanh(sqrt(z))/z**(3/2) - 3/z` | `nan` |
  | `1/2, 1; 3/2` | `atanh(sqrt(z))/sqrt(z)` | `nan` |
  | `1, 1; 2` | `-log(1 - z)/z` | `nan` |
  | `1; 2` | `exp(z)/z - 1/z` | `nan` |
  | `; 3/2` | `sinh(2*sqrt(z))/(2*sqrt(z))` | `nan` |
  | `; 1/2` | `cosh(2*sqrt(z))` | 1 |
  | `2; 1` | `(z + 1)*exp(z)` | 1 |

  It fails exactly for the expansions with a power of `z` in a denominator. With a literal 0 as argument, `hyperexpand` returns 1, by the early return in step 2.
- **Other sums.** `Sum(x**n/(n + 1), (n, 0, oo))`, `Sum(x**n/factorial(n + 1), (n, 0, oo))` and `Sum((-1)**n*x**(2*n)/factorial(2*n + 1), (n, 0, oo))` also give `nan` with `doit` then `subs(x, 0)`, and 1 the other way round. The last two return `exp(x)/x - 1/x` and `sin(x)/x` without any `Piecewise`, so neither the `Piecewise` nor its condition is needed for the failure. `Sum(x**n/n, (n, 1, oo))` works, because the prefactor `x` cancels the `1/x` and leaves `-log(1 - x)`.
- **Cancellation hides it.** In the reported example the outer `x` stays outside the `Piecewise` and the inner factor is not multiplied out, so nothing cancels. `simplify` of the result gives `atan(x) - x` in the first branch, and then `.subs(x, 0)` is 0. `expand` of the branch is not enough (`atan(x)/x - 1` is still `nan` at 0).
- **Assumptions do not matter.** The result is `nan` with `x` real, positive or nonzero as well (for the last two, 0 is not an allowed value anyway).
- **Not a recent regression.** Releases 1.10 and 1.14.0 return the same expression and the same `nan`.

The early return for a zero argument was a deliberate stopgap: in the review of PR #2327 a reviewer calls it "more of a hack / temporary fix", and the underlying problem is described there as "we just substitute into an expression (this obviously yields nans in bad cases)". It covers an argument that is zero when `hyperexpand` is called, not one that becomes zero later.

## Not checked

- Whether every formula in the `hyperexpand` table is affected; I tried nine parameter sets (the two not in the table, `1, 1, 1; 2, 2` and `1/2, 1/2; 3/2`, give `nan` too).
- Meijer G expansions, and integrals that reach `hyperexpand` through `meijerint`.
- Finite sums and sums from `-oo`, which use the same `_eval_sum_hyper` (lines 1406-1427).
- Releases before 1.10, and which commit first gave the `nan`.
- Points other than 0 where an expansion may be singular with a true guard, apart from the `z = 1` issues below.

# Related issues

I found no other issue that reports this bug or this cause, so `cause.json` is empty.

Considered and rejected:

- **#13133, #15838, #19852** (rational sums that evaluate to `nan`). The nearest relatives: also a `hyperexpand` formula used at a removable singularity. I traced their examples. They call `_hyperexpand` with `z = 1`, and `nan` comes out of `_hyperexpand` itself, when it substitutes 1 into terms that diverge separately (`r.subs(z0, z)`, line 1987). Here the argument is symbolic, the call returns a formula that is right for `z != 0`, and the point is 0. Supplying the value at 0 would not change those issues.
- **#8822** (closed). The infinite version of its sum calls `_hyperexpand` at `z = 1`, as above; my run hit its time limit before it returned a result.
- **#31288, item S11** and **#31017, item W12**. Wrong or lost finite parts at `z = 1`; same reason.
- **#31283, item H1**. It concerns the same early return for `z = 0`, but the opposite failure: `meijerg` with a literal 0 takes the early return and loses a prefactor. Its text says substituting 0 afterwards is correct for its examples.
- **#31287, the item on `_meijerint_definite_4`**. Closed forms that are `nan` or 0 at special parameter values allowed by the condition. The same kind of mistake, but from cancelling gamma poles in Slater sums, in other code and in the parameters, not the argument.
- **#30593, #29731**. A sum that is wrong at one parameter value, but from a division in `gosper.py`, as both reports say. For #30593 I checked: `gosper_sum` returns the wrong 0 itself, and `doit()` never calls `hyperexpand`.
- **#23156**. `Sum(1/gamma(x), (x, 0, a))` at `a = 0`: a summation limit, not the series argument, and the comments trace it to `0*lowergamma(0, 1)`.
- **#6802** (closed). The finite geometric sum formula at `x = 1`, a different formula in `summations.py`.
- **#18524**. `nan` from a float `0.0` base in a finite sum; a comment there reduces it to a sum with no symbolic argument.
- **#8414**. `evalf` of the unevaluated sum at `x = 0` fails in `hypsum`; `doit` is right.
- **#23970**. The value of `jn(0, x)` for negative `x`: a branch question.

The same behaviour was noticed once in a pull request, not an issue: in #11115, a comment says `hyperexpand(hyper([1], [S(3)/2], x**2)).diff(x, 1).subs(x, 0)` gives `nan` where the unexpanded function gives 0. It still does. PR #13451 (open) is about `nan` from `hyperexpand` at `|z| = 1`.

How I searched: a text search over all SymPy issues for sums or `hyper`/`hyperexpand` together with `nan`, `zoo` or a value at 0, and for a substitution of 0 together with `nan`; all lines in issues and pull requests that mention `hyperexpand` with `nan`, zero or a singularity; and all mentions of removable singularities. I read the titles of the hits and opened those that looked close.

Not searched: the mpmath tracker, the GitHub Discussions, and issues that show the problem only in a screenshot or without any of those words. In the long lists of defects (#31017, #31275 to #31294) I searched by keyword and did not read every item. The files of PRs #30679 and #30992, whose titles look related, are empty in this copy.
