The Meijer G antiderivative loses the sign of the integration variable during expansion. SymPy uses polar power simplification on a square root whose value on the real axis is `1/Abs(x)`, producing `1/x`. This accounts for all four failures, including both improper integrals.

## Where the sign changes

I traced the calls and returns on master `3de2294ddc` and recorded the arguments and results of `powdenest`. For `f = 1/(x*sqrt(x**2 - 1))`, `_rewrite1` separates `1/x` and gives a G-function with argument `x**2*exp_polar(-I*pi)`. In `sympy/integrals/meijerint.py`, `_meijerint_indefinite_1` (1709–10, 1736–40) computes

```python
fac_ = fac * C * x**(1 + c) / b
rho = (c + 1)/b
# ...
r = hyperexpand(r.subs(t, a*x**b), place=place)
# ...
res += powdenest(fac_*r, polar=True)
```

Here `c = -1`, `b = 2` and `fac_ = exp_polar(-I*pi/2)/(2*sqrt(pi))`. The argument to `hyperexpand` is

```python
-meijerg(((1/2,), (1,)), ((0, 0), ()), x**2*exp_polar(-I*pi))
```

Thus even before using any antiderivative identity we have a test of the expansion. Substituting either sign of 2 gives the very same input. Expanding symbolically and then substituting gives opposite values. Including `fac_`, the results at `-2` and `2` are respectively `pi/6` and `-pi/6`.

In `sympy/simplify/hyperexpand.py`, `_meijergexpand` uses the expansion in the reciprocal argument here. Its nested `do_slater` (2301–03) supplies a half-power multiplier to `_hyperexpand`. The relevant lines in call order are

```python
# do_slater
premult = (t/k)**bh
hyp = _hyperexpand(Hyper_Function(nap, nbq), harg, ops,
                   t, premult, bh, rewrite=None)
# _hyperexpand, 2059
return powdenest(r, polar=True).replace(hyper, hyperexpand_special)
# _meijergexpand, 2380
slater2 = powdenest(slater2.subs(t, 1/z0), polar=True)
```

At 2059 the multiplier contains `sqrt(x**(2*exp_polar(I*pi)))`. Projecting the exponent to the ordinary plane gives `sqrt(x**(-2))`. The actual call produces `I*HyperRep_asin1(exp_polar(2*I*pi)/x**2)/x`, with the signed reciprocal outside an even function. This is the first loss of parity. In `sympy/simplify/powsimp.py`, `powdenest` (623–25) does

```python
if polar:
    eq, rep = polarify(eq)
    return unpolarify(powdenest(unpolarify(eq, exponents_only=True)), rep)
```

`polarify` substitutes polar dummies for free symbols. Combining exponents on the logarithm surface retains the winding of the square, whereas the ordinary principal root of the already squared number must be positive at both real test points. The distinction matters even with `real=True`.

On the branch used for `|x| > 1`, `HyperRep_asin1._expr_small` in `sympy/functions/special/hyper.py:974` returns `asin(sqrt(z))/sqrt(z)`. Writing `s = sqrt(x**(-2))`, the scaled result entering line 1740 is now equivalent to `-asin(s)/(x*s)`. For generic `x` that line denests the remaining roots too, leaving `-asin(1/x)`. For real `x` it leaves `-Abs(x)*asin(1/Abs(x))/x`. Both have derivative `1/(Abs(x)*sqrt(x**2 - 1))`, the negative of the integrand for `x < -1`. The error cannot be an additive constant.

## How this reaches the limits

For both upper bounds, `-2` and `-sqrt(2)`, I logged `meijerint_definite` returning `None`. In `sympy/integrals/integrals.py`, `Integral.doit` (858–75) sets `meijerg1 = False` after that attempt but calls

```python
antideriv = self._eval_integral(
    function, xab[0], **eval_kwargs)
```

The original options still allow `Integral._eval_integral` (1339–47) to run `h = meijerint_indefinite(g, x)`. I saw the resulting Piecewise passed to `_eval_interval` (955). The same branch applies throughout each interval. Its limit at negative infinity is zero and its upper values are exactly the two erroneous positive answers. Forcing `meijerg=True` on the reported definite integral left it unevaluated. With `manual=True` it gave `-pi/6`.

The finite control takes a different path through the assumption check in `Integral.doit` (751–52)

```python
elif all(i.is_nonpositive for i in l) and not x.is_nonpositive:
    d = Dummy(negative=True)
```

I observed a negative dummy on `(-2, -sqrt(2))`. In contrast, `(-oo).is_nonpositive` is false even though `(-oo).is_extended_nonpositive` is true. With a negative symbol the multiplier already contains `-1/x` before 2059, and the outer branch becomes `asin(1/x)`. This also explains the two explicit negative-symbol controls.

## Isolation experiment

I wrapped the three calls above in memory. At each selected call I replaced the nested square root and its reciprocal, when present, with fresh dummies, ran the original polar denesting on the rest, then restored the roots with `unpolarify`. This let me follow the same factor through repeated simplifications.

* Shielding only 2059 restored the real-symbol derivative. For generic `x` the root then appeared at 2380. Shielding both calls still left it exposed at 1740. Skipping denesting only at 1740 also left the wrong sign, already present in the prefactor.
* Shielding all three gave `-asin(sqrt(x**(-2)))` on the generic outer branch, hence `asin(1/x)` on the negative interval. Both derivatives at `-2` became `-sqrt(3)/6`, and the improper integrals became `-pi/6` and `-pi/4`. I reran all six control inputs under the same instrumentation and their checked values stayed unchanged.

I did not establish the continuation on general complex paths or check the singular points. I used parity and differentiation to test the expansion. Direct numerical evaluation of the intermediate G on its cut gave a different magnitude from expanding after substitution. For example, dividing the unsigned G at argument `4*exp_polar(-I*pi)` by `2*I*sqrt(pi)` gave about 2.618 there and 0.524 at angle `-pi + 10**(-8)`. I did not investigate that separate numerical discrepancy.

## Related issues

I searched SymPy issue titles, bodies and comments for the radical, reciprocal inverse functions, issue references, polar denesting, negative-axis and branch errors, and reviewed the `integrals.meijerg` issue list. For antiderivatives I compared `F.diff(x)` with the original integrand after substitution. I repeated the root experiment for the corresponding half-powers, including roots of ratios of squares. The links below concern only the named examples.

### Duplicate examples

In each of these the same `1/(x*sqrt(x**2 - a**2))` gives the outer branch `-asin(a/x)/a` for positive scale. I saw the reciprocal square root denested at 2059. The derivative divided by the integrand was `-1` and became `1` with the roots shielded.

* **#10453**, comment 174288117, example 1. I integrated with generic `y`, then set `y = 1, x = -2`. The link is to the displayed antiderivative's sign, independent of the author's preference for `asec`.
* **#30236**, comment 5352598498. I integrated with positive `a`, then set `a = 1, x = -2`.
* **#30319**, item 5, first example. I used `a = sqrt(2)` and its reported point `x = -333/64`.

### Shared cause with different inputs

The following cases expose the same polar simplification of even powers. Several reach it only at the last call, so resolving the reciprocal multiplier alone would leave those examples open.

| Issue and input | Experiment and result |
|---|---|
| #10453 example 2 in the same comment, `1/sqrt(x**2 - y**2)`, and #23566, `1/sqrt(x**2 - 1)` with `meijerg=True` | At `x = -2` with `y = 1` the acosh branch gave the opposite derivative. Shielding `sqrt(x**2/y**2)` or `sqrt(x**2)` and its reciprocal at 1740 restored equality. |
| #30430, `1/sqrt((x - I)**2 - 1)` | With `meijerg=True` at `-2`, the derivative ratio changed from `-1` to `1` numerically when I shielded the same square root at 1740 before the shift was undone. |
| #30231, `sqrt(x**2 - 9)/x` | At `-4`, the ratio was 3.57143. Shielding the roots at 1740 retained `3*asin(3/sqrt(x**2))` and gave ratio 1. |
| #30236 opening example, `x**2/sqrt(a**2 - x**2)` | At `x = -3, a = 2` the ratio was 0.555556. Shielding the square root of `x**2/a**2` and its reciprocal at 1740 gave 1. |
| #30234, `1/(1 + sqrt(1 - x**2))` | With `meijerg=True` at `-2 + I/10`, the ratio was about `-1.07651 + 1.14897*I`. Shielding the roots of `x**2` at 1740 gave 1 numerically. |
| #30319 item 5, `sqrt(x**2 - 1)/x` and `x**2*cos(acsc(x))` | At `-333/64` both ratios changed from `-1` to `1`. The factors at 2059 reduce to `1/sqrt(x**(-2))` and `(x**2)**(-3/2)` before denesting. I repeated the comparison with `place=zoo` to hold the expansion at infinity fixed because masking can change which expansion wins. |
| #25052 comment 1540886537 and #25123, the same standalone G expansion | I ran `hyperexpand(Y)` for the listed G with argument `y**(-2)` and real `y`. At `-1` the result was `-0.615363` against `+0.615363` for the original G. Shielding the square root at 2059 alone retained `Abs(y)` in `(2*Abs(y) - sin(2*Abs(y)))/sqrt(pi)` and restored the positive value. The negative-assumption example already agrees. |

### Candidates excluded and limits of the search

* #11045 and #21426 mention the same integrand on `[1, 2]`. They report an interval-condition exception and a coefficient extraction exception respectively. I got `pi/3` there. Neither demonstrates this sign loss.
* #20982 and #22126 use different powers of `x`. Both now differentiate correctly at their negative or imaginary test points. On historical checkout `45d9eba3e5`, I reproduced the bad derivatives even with the polar denesting calls replaced by projection alone. The discarded expansion can contain a suspect power without causing the returned result. I could not import 1.7.1 here because it requires `distutils`.
* #29900's `sin(x**3)` with negative `x` still had derivative ratio `-1` at `-1` with the calls bypassed. #25786's Gaussian and the shifted sine squared related to #26566 gave positive results on master. I found no evidence tying those reports to this loss of a principal root.
* #31365's beta integral and the forced Meijer G example from #21549 in #30430 still returned `-5*pi/128` and `2/5` under the root experiment. The line-charge example in #30430 related to #2537 still failed at negative parameter, and the `erf(x**3)` derivative still failed at `I`. I did not establish this cause for those items or test every item in #30430.
* #25052's original absolute cosine example and #31760 concern interval evaluation across pieces or jumps. Here the derivative itself fails inside a single smooth interval. #28945 and #30374 report unevaluated integrals. The floating exponent in the opening #10453 example gave a hypergeometric expression unchanged by the last-call experiment.

I did not search mpmath, discussions or pull requests for matches, exhaust equivalent algebraic spellings, or run a full SymPy test suite.
