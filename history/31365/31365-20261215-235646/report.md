`meijerint_indefinite` shifts the origin to 1 and uses a primitive valid for positive `t = x - 1` on an interval where `t` is negative. The shift turns `sqrt(1-x)` into `I*sqrt(t)`. At `t = x - 1 < 0` this is **minus** `sqrt(1-x)`. All 12 wrong answers in #31365 have this cause.

## Where the sign changes

Line numbers refer to SymPy `3de2294ddc`. In `sympy/integrals/integrals.py`, `Integral.doit` specializes a real integration variable on [0, 1] (749–750, 757–761, excerpts).

```python
if all(i.is_nonnegative for i in l) and not x.is_nonnegative:
    d = Dummy(positive=True)
...
if d:
    reps[x] = d
...
did = self.xreplace(reps).doit(**hints)
```

An explicitly positive symbol already has that assumption. For these finite bounds, `doit` calls `_eval_integral` (874–875). Both the default and `meijerg=True` reach this block in `Integral._eval_integral` (1339–1342).

```python
if meijerg is not False and h is None:
    # rewrite using G functions
    try:
        h = meijerint_indefinite(g, x)
```

The sign is already wrong before `doit` evaluates the primitive at the bounds (954–956). In `sympy/integrals/meijerint.py`, `meijerint_indefinite` tries translations suggested by linear subexpressions (1668–1676).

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

At `a = 1`, the same positive symbol stands for the new coordinate. The assumption is sound for the original open interval and false throughout the translated interval (−1, 0). During `f.subs`, SymPy can legitimately separate `(-t)**q` into `(-1)**q * t**q` for positive `t`. Substituting back does not undo that separation. For negative real `t`, the ratio of the separated expression to the original is `exp(2*pi*I*q)` on principal branches. This is −1 for both `q = 1/2` and `q = 3/2`. Integer powers of `x-1` leave this ratio unchanged.

## Experiments on master

I wrapped `_meijerint_indefinite_1` to log the translation, symbol assumptions, argument and return value while running the 20 computations in `repro.py`. In every failing case the attempt at zero returned `None` and the attempt at one succeeded. The following are the arguments at one, writing `t` for the positive variable. Exponents denote exact rationals.

| Checks with a wrong result | Argument already passed to the helper |
|---|---|
| minimal, default / positive x / meijerg=True | `I*t**(5/2)*sqrt(1+t)` |
| squared derivative, default / positive x / meijerg=True | `-4*I*t**(7/2)*(1+t)**(3/2)` |
| extra factor (1-x) | `-I*t**(7/2)*sqrt(1+t)` |
| extra factor x*(1-x) | `-I*t**(7/2)*(1+t)**(3/2)` |
| fourth power | `I*t**(9/2)*sqrt(1+t)` |
| scaled square | `4*I*t**(5/2)*sqrt(1+t)` |
| first power | `I*t**(3/2)*sqrt(1+t)` |
| omit sqrt(x) | `I*t**(5/2)` |

For the minimal and squared derivative examples I isolated the substitution without integrating. With positive `p`, `f.subs(x, p+1).subs(p, -S.Half) / f.subs(x, S.Half)` simplified to −1 in both cases. I also captured the actual primitive `F` returned to `_eval_integral`. For each example `F.diff(x)/f` evaluated to −1 at 1/2 and +1 at 3/2. In a separate control I used the coordinate `u = 1-x` and took the difference at 1 and 0 of `_meijerint_indefinite_1(f.subs(x, 1-u), u)` with positive `u`. This gave `5*pi/128` and `7*pi/256`, respectively.

The spelling of the square determines whether the shift is tried. At zero, `_split_mul` left `sqrt(1-x)*(x-1)**2` or `(1-x)**(3/2)*(2*x-2)**2` after removing the power of `x`. I called `_rewrite1` on both original expressions and got `None` each time. With the reversed square or combined derivative powers, the remainder was a single power of `1-x` (exponent 5/2 or 7/2). Both rewrites succeeded and the unshifted primitives were used.

Omitting `sqrt(1-x)` still triggered the shift but gave `t**2*sqrt(1+t)`, with no phase change. The `manual=True` and `meijerg=False` controls never called the helper. The simplification check gave zero.

### The same separation with a real symbol

I repeated the substitution with real and negative symbols. The ratio at 1/2 was now +1 before integration. But `_meijerint_indefinite_1` calls `_rewrite1` (1695), which uses `_split_mul` (1618). In `_split_mul` (454–461) the coefficient of a monomial is raised to the exponent separately.

```python
if a.is_Pow and x not in a.exp.free_symbols:
    c, t = a.base.as_coeff_mul(x)
    if t != (x,):
        c, t = expand_mul(a.base).as_coeff_mul(x)
    if t == (x,):
        po *= x**a.exp
        fac *= unpolarify(polarify(c**a.exp, subs=False))
        continue
```

For either assumption, `_split_mul(t**2*sqrt(-t)*sqrt(1+t), t)` returned `(I, t**(5/2), sqrt(1+t))`. Its product again has the opposite sign at −1/2. The derivative example similarly gave the second row of the table. Calling `meijerint_indefinite` directly on the real-symbol version without `sqrt(x)` gave `2*I*(x-1)**(7/2)/7` on `Abs(x-1) < 1`, with derivative ratio −1 at 1/2. This is a second way the same branch error arises. In the recorded definite checks the separation has already occurred on entry to the helper.

## Related issues

I searched SymPy issue titles, labels, bodies and comments for Meijer integration, the helper names, shifts, beta integrals, radical patterns and sign or branch errors. I traced the candidate integrals using the same helper and checked which primitive was used when several were available.

### Duplicates

- **#29751.** On [0, 1], `x**(1/3)*sqrt(1-x)` and the comment's `x**(-3/4)/sqrt(1-x)` with exact exponents gave approximately −0.458896 and −5.24411. Both had an unshifted candidate, but `next(ordered(results))` (1687) selected the shift by one. The factors were `I*sqrt(t)` and `-I/sqrt(t)`. Both negate the corresponding positive beta integrands.
- **#26477.** I ran the reported symbolic beta integrals with positive parameters. On master both `z**(x-0.5)*sqrt(1-z)` and the exact half version selected the same shifted square root. Substituting `x=1` in the results gave −π/8 instead of π/8. The general `(1-z)**(y-1)` example chose the unshifted candidate on master. On SymPy 1.12 it chose the shifted one, with `_split_mul` extracting `(-1)**(y-1)`. The resulting extra factor `(-1)**y*exp(I*pi*y)` is precisely the phase above, giving the same sign error at `y=3/2`.
- **#7098.** The reciprocal-root beta integral now gives π at shift zero. Calling the shift-one helper and substituting back gave `-2*I*asinh(sqrt(x-1))` and −π. I also ran commit `f3da6e2f33`, just before `185854820e` sorted the splitting points. Forcing the two possible orders of its set gave −π for [1, 0] and π for [0, 1]. In the former, `_split_mul` extracted `-I` from `1/sqrt(-t)`. This reproduces the historical sign reversal through the same shifted beta primitive.
- **#29792.** Integrating `sqrt(2-x)*sqrt(1/(2-x))` on [0, 1] gave −1. The shift by two turned the product into the constant −1 before the helper ran. It is +1 everywhere on the interval. This is the same sign reversal for a product of radicals evaluated on the wrong side of the translation.

### Shared causes

- **#30404.** I got zero for `sqrt(1-x)*log(1-x)` on [0, 1]. The same shift produced `I*sqrt(t)*log(-t)`. Here the inherited positivity also turned a branch condition into `(t < 1) & (1/t < 1)`. Impossible for positive `t`, it selects the zero primitive throughout (−1, 0). With a real symbol the condition retained absolute values and the derivative ratio at 1/2 became `-1 + 2*I*pi/log(2)`. The logarithm and branch selection make this more than a sign error.
- **#30430, forced Meijer G with Abs.** I got `2/5` instead of `-2/5` on [−1, 0]. This shares the `_split_mul` failure isolated above. The symbol is already negative and no translation is needed. The helper received `t*sqrt(-t)`, which split into `(I, t**(3/2), 1)`. I obtained the identical split from the real-symbol primitive of `(x-1)*sqrt(1-x)` shifted by one. Both derivatives had the opposite sign at `t=-1/2`. This relationship is specific to the power separation, independent of the positive dummy in the definite checks.
- **#31287, I1.** I ran all five definite examples and the negative-symbol primitive. Four real answers had reversed signs and the cube root gave approximately `-0.398 + 0.689*I`. For `sqrt(x+1)*(x+2)` on [−1/2, 0], the shift by −2 used a negative symbol for positive `t=x+2`. The returned condition became `x < -3`. Repeating the helper call with a real symbol gave `Abs(x+2) > 1` and changed the derivative ratio at −1/2 from −1 to +1. The positive-interval example used shift two and returned a primitive containing `I*sqrt(x-1)`, with derivative ratio −1 at 1/4. I1 covers the same misuse of a shifted coordinate more broadly, including branch conditions and nonreal answers.

### Candidates excluded

- **#21549** has the same input as the #30430 example, but on 1.8 the reported default failure persisted with `meijerg=False` and never called the helper. Master gave −2/5 by default. **#21166** was also a heurisch example (commit `fe3a757854`). Its remaining forced-method example in #30430 is unevaluated.
- **#25052** concerns a periodic piecewise condition. For the comment's shifted sine square and **#25949**'s cosh I tested the helper directly on 1.12. The derivatives were wrong even at a valid negative argument without translation, and both were correct on master. **#25123** and **#26525** concern standalone `hyperexpand` evaluations. The latter arose while exploring #26477 but tests a different transformation.
- **#23494**, **#29900** and **#30685** reproduced with unshifted arguments involving `1-x**2`, `sin(x**3)` and a power of a sum, respectively. None separates a half power of `-t` in the translation. **#30484** tried translations but the result contains the unshifted G functions with argument `exp_polar(-2*I*pi)/x**2` and `x**(-2)`.
- **#21711** did shift by one, but the helper received the correct even function `sqrt(1-t**2)`. The integral remained unevaluated, as did **#23069** at shift zero. **#30234** used an unshifted quadratic radical. The polynomial times radical examples on [−1, 1] in **#13816**, **#14782** and **#19427**, and the Gaussian in **#25786**, all gave the correct values on master at shift zero.
- **#22126** now returned `-sqrt(x**4+1)/(2*x**2)` at shift zero. **#23566**, the complex-shift example of **#30430** and the corresponding assertion in **#31275** concern the branches of `acosh` for a quadratic radical. The negative-scale `(b+x)**(-a)` example in #30430 succeeded at shift zero and separated a parameter inside a binomial. **#31760** concerns a jump at an interior pole of the argument of `erf`, whereas here the derivative is wrong inside a regular interval.

### Limits of the investigation

I did not test general complex paths, classify all exponents or run the full SymPy suite. I used scratch copies of the historical sources with Python compatibility shims for 1.8 and the 2013 checkout. The exact 0.7.3 tag required Python 2 conversion unavailable here, so the order experiment used the nearby Python 3 compatible commit above. I did not reproduce historical hash randomization. The search did not cover mpmath issues, external links, images or every example in the large surveys. I did not run every rejected report or trace unrelated failures to their own causes.
