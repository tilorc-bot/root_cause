# A shifted Meijer G antiderivative is used on the wrong side of 1

All 12 failures have one cause. SymPy computes an antiderivative in a coordinate
`t = x - 1` using `t > 0`, then uses it throughout `0 < x < 1`, where `t < 0`.
The resulting derivative is the negative of the integrand. The error occurs
before evaluation at either endpoint and affects odd powers too.

## Where the sign changes

Line numbers refer to `3de2294ddc`. In `sympy/integrals/integrals.py`,
`Integral.doit` (747–761) assigns a sign from the original limits and
recurses with the replacement. The relevant lines are

```python
if all(i.is_nonnegative for i in l) and not x.is_nonnegative:
    d = Dummy(positive=True)
...
did = self.xreplace(reps).doit(**hints)
```

This explains why a real symbol on `[0, 1]` and an explicitly positive symbol
reach the same calculation. For these finite bounds `doit` calls
`_eval_integral` (874–875), which reaches `h = meijerint_indefinite(g, x)`
(1342). It evaluates the returned primitive between the limits at 954–956.

In `sympy/integrals/meijerint.py`, `meijerint_indefinite` (1668–1676)
uses the same symbol for the original and translated coordinates.

```python
for a in sorted(_find_splitting_points(f, x) | {S.Zero}, key=default_sort_key):
    res = _meijerint_indefinite_1(f.subs(x, x + a), x)
    if not res:
        continue
    res = res.subs(x, x - a)
    if _has(res, hyper, meijerg):
        results.append(res)
    else:
        return res
```

The substitution at `a = 1` already evaluates `sqrt(-t)` to `I*sqrt(t)`
for positive `t`. Substituting back carries no restriction `x > 1`.
For `u = 1 - x > 0`, the resulting factor is `I*sqrt(-u) = -sqrt(u)`.
More generally, replacing `(-t)**b` by `(-1)**b * t**b` and then setting
`t = -u` gives `exp(2*pi*I*b) * u**b` on principal branches. This multiplier
is `-1` for both `b = 1/2` and `b = 3/2`. The remaining integer powers of
`t` retain their own signs.

## Experiments

I ran all 21 checks against clean master with logging wrappers around
`integrals.meijerint_indefinite`, `meijerint._meijerint_indefinite_1`,
`_rewrite1` and `_split_mul`. In every failure the symbol was positive,
the unshifted helper returned `None`, and the shift by 1 succeeded. At zero
shift, splitting off powers of `x` leaves the product of two distinct bases
such as `sqrt(1-x)*(x-1)**2` for the single G rewrite. I called
`_rewrite_single` directly on that remainder and on
`(1-x)**(3/2)*(2*x-2)**2`. Both returned `None`. After translation
only one non-monomial factor remains, or just 1.

| Check group | Input to the successful helper, with its variable called `t` |
| --- | --- |
| Square, default, forced G and positive symbol | `I*t**(5/2)*sqrt(1+t)` |
| Squared derivative, same three calls | `-4*I*t**(7/2)*(1+t)**(3/2)` |
| Square times `(1-x)` | `-I*t**(7/2)*sqrt(1+t)` |
| Square times `x*(1-x)` | `-I*t**(7/2)*(1+t)**(3/2)` |
| Scaled square | `4*I*t**(5/2)*sqrt(1+t)` |
| Fourth and first powers | `I*t**(9/2)*sqrt(1+t)` and `I*t**(3/2)*sqrt(1+t)` |
| Square without `sqrt(x)` | `I*t**(5/2)` |

I differentiated each returned primitive before interval evaluation.
`F'(1/2)/f(1/2)` simplified to `-1` in all 12 cases. The last row gives a
short example. On this interval the primitive is `2*I*(x-1)**(7/2)/7`,
with values `2/7` at 0 and 0 at 1.

For the first two rows I also called the helper directly with the recorded
input `g` and positive `t`. For its output `G`, `simplify(G.diff(t) - g)`
gave zero in both cases. At `t = 1/2`, `g(t)/f(1+t)` was 1. At `t = -1/2`
it was `-1`, while `G'(t)/g(t)` was still 1. The one-sided limits of
`G(x-1)` at 0 and 1 were respectively `(5*pi/128, 0)` and `(7*pi/256, 0)`.
As a control I integrated `f(1-t)` with the same helper over positive
`t` from 0 to 1. With the reversed bounds accounted for, the results were
`5*pi/128` and `7*pi/256`.

The reversed square, rewritten derivative and weight alone succeeded at
shift zero. Omitting `sqrt(1-x)` still led to shift 1, but the input was
`t**2*sqrt(1+t)`, with no fractional power of `-t`. All four derivative
ratios were 1. Neither `manual=True` nor `meijerg=False` called the Meijer
antiderivative routine for the two reported examples.

### Separating substitution from power splitting

With a real symbol and a direct **indefinite** call the same branch error
can arise a step later. In the same file, `_meijerint_indefinite_1` calls
`_rewrite1` (1695), which calls `_split_mul` (1618). Its lines 458–461 read

```python
if t == (x,):
    po *= x**a.exp
    fac *= unpolarify(polarify(c**a.exp, subs=False))
    continue
```

Here the local `t` is a tuple of factors. With a real or negative symbol
`r`, the minimal shifted input retained `r**2*sqrt(-r)*sqrt(1+r)`.
At `r = -1/2` it gave `1/8`, but multiplying the returned triple
`(I, r**(5/2), sqrt(1+r))` gave `-1/8`. The derivative example gave the
same before/after values. A direct `meijerint_indefinite` call on the
real-symbol square also gave derivative ratio `-1` at the midpoint.
In the actual definite checks the input to `_split_mul` **already** contained
the phase factor. This distinction matters when attributing the error.

I did not test arbitrary complex paths, classify other exponents or audit
the general validity of the G-function identities. I did not run the full
SymPy suite or reproduce the reporter's Windows environment.

## Related issues

I searched the local SymPy issue titles, bodies and comments for sign and
branch errors, Meijer integration routines, shifted variables, beta integrals,
radicals with a linear argument and references to the candidate issues.
I counted cases where `meijerint_indefinite` takes a branch valid on one
side of a nonzero shift and uses it on the other. I logged helper inputs
and compared each back-substituted candidate with the selected primitive.

* **#26477.** I ran the definite integrals on master and the 1.12 tag.
  For `z**(x-0.5)*sqrt(1-z)` both selected shift 1 with `I*sqrt(t)`,
  giving `-pi/8` numerically at `x=1`. For the comment's exact half I
  also called the helper on the real-symbol forms. The unshifted and
  shifted endpoint differences were opposite, and the latter was selected.
  For the floating offset with symbolic `y`, 1.12 selected shift 1 and
  `_split_mul` separated `(-t)**(y-1)`, producing the extra phase
  `(-1)**y*exp(I*pi*y)` in the integral. Master selected shift zero for
  that case and gave the correct beta value.
* **#29751.** I integrated both examples on `[0,1]`. For
  `x**(1/3)*sqrt(1-x)` and `x**(-3/4)/sqrt(1-x)` with rational exponents,
  both candidates existed. The selected shift 1 used `I*sqrt(t)` and
  `-I/sqrt(t)`, respectively. Results were about `-0.458896` and
  `-5.244115` for positive integrands.
* **#29792.** For `sqrt(2-x)*sqrt(1/(2-x))` on `[0,1]`, shift zero
  failed. Substituting `x = t+2` with positive `t` produced the constant
  `-1` before integration, and the integral was `-1`. Repeating just the
  substitution with real `t` and evaluating at `-3/2` gave `1`.
* **#30404.** Both default and forced G integration of
  `sqrt(1-x)*log(1-x)` returned zero. Shift 1 gave `I*sqrt(t)*log(-t)`.
  In addition to the radical phase, a zero branch guarded by
  `(t < 1) & (1/t < 1)` is impossible for positive `t` but selected
  throughout `-1 < t < 0`. Replaying with real `t` gave guards on
  `Abs(t)` and no zero branch at `-1/2`, though the logarithm and radical
  still gave an incorrect complex derivative there.
* **#31287, I1.** I ran the five definite examples and the negative-symbol
  indefinite example. The first four reused a negative variable at shifts
  `-2, -3, -2, -2` where the translated coordinate was positive. Three
  results were negative and the cube-root integral was complex. Replaying
  `t*sqrt(t-1)` with negative versus real `t` changed the branch test from
  `t < -1` to `Abs(t) > 1` and the derivative ratio at `t=7/4` from
  `-1` to `1`. The indefinite example gave ratio `-1` at `n=-1/2`.
  The fifth used shift 2 and a positive variable for `-t*sqrt(-t-1)`.
  The primitive used `I*sqrt(t+1)` on the wrong side, with derivative
  ratio `-1` at `x=1/4` even when replayed with real `t`.

### Candidates excluded

* **#21549 and #30430.** Default integration of `x*sqrt(Abs(x))` now
  gives `-2/5`. The forced G example in #30430 gives `2/5` through
  `_split_mul` at shift zero on an actually negative variable. It shares
  the separate power-splitting hazard above, but the failing checks here
  already lost the sign during translation. I also traced #30430's
  `(b+x)**(-a)` example to shift zero with the scale `b`.
* **#23494, #30685 and #29900.** The float power of `1-x**2`, the cube
  of `1+sqrt(1-x**2)` and the negative-symbol `sin(n**3)` gave wrong
  results using shift zero. In **#30484** both nonzero shifts failed,
  leaving only the unshifted candidate.
* **#7098, #7337 and #22126.** On master the selected shift was zero.
  The first two now give `pi` and `2/5`. The third gives
  `-sqrt(1+x**4)/(2*x**2)`, whose derivative agrees at `x=I`.
  I could not execute the Python 2 source of 0.7.3 for #7098 on the
  installed Python 3.13, so I did not establish its historical cause.
* **#23069 and #23502.** These report unevaluated expressions. I observed
  unshifted primitives for the quartic times a radical and the related
  `2*z**2*(a-z)**(3/2)` form. **#11813, #14431 and #28945** report
  unevaluated integrals or an exception, with no evidence of this branch
  being returned. **#26525** tests `hyperexpand` directly on a supplied
  G function. **#31760** has a jump at zero. I verified that its primitive
  differentiates correctly away from zero and has limits `±sqrt(pi)/2`.
* I screened **#21166** and **#25052** for the absolute-value examples,
  **#25123** for the negative-symbol `hyperexpand` comparison and
  **#25786** for the Gaussian sign error. None of those examples shows a
  fractional power crossing a nonzero translation. **#31017 C12** reports
  a precision exception, and **#6369** compares values of primitives with
  different integration constants. I found no evidence of the shifted
  branch error in those reports.

I did not search mpmath, discussions or external links, run every example
in the multi-issue compilations, or investigate historical releases beyond
the version checks above. The search can miss differently worded reports.
