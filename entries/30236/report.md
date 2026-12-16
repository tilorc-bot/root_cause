# Where the square roots lose their signs

SymPy treats ordinary powers as polar powers in the Meijer G integration path. This changes the argument of `acosh` in the first integral and the sign of a factor multiplying the hypergeometric function in the second. The extra check with negative `a` fails earlier, when the integrand itself is converted to a G-function. All three errors occur before numerical evaluation.

I used master `3de2294ddc`. The clean run gave nine wrong derivatives and seven passing controls. I logged the output of `_rewrite1`, the two expansions in `_meijergexpand`, and the inputs and outputs of `powdenest` during `integrate`. For the intervention experiments below I intercepted selected calls in memory and evaluated `powdenest(unpolarify(e, exponents_only=True))` there. This lets exponents such as `2*exp_polar(I*pi)` become `-2` without treating every free symbol as polar. I compared derivatives after the remaining integration steps ran.

## Example 1 with a = 2

This accounts for the six-digit check at `-3`, the exact check at `-4` and the complex check at `-3+I`. All three use the branch with `Abs(x**2/a**2) > 1`. In `sympy/integrals/meijerint.py`, `_meijerint_indefinite_1` expands the integrated G-function and then recombines it with the substitution factor (1736–1740).

```python
r = hyperexpand(r.subs(t, a*x**b), place=place)

# now substitute back
# Note: we really do want the powers of x to combine.
res += powdenest(fac_*r, polar=True)
```

Here the local `a` in the code is a coefficient of the G argument. In the formulas below `a` denotes the user's parameter. The trace showed `place=0` and selection of the first Slater expansion. The square root comes from `HyperRep_asin1._expr_big` in `sympy/functions/special/hyper.py` (981–982).

```python
def _expr_big(cls, z, n):
    return S.NegativeOne**n*((S.Half - n)*pi/sqrt(z) + I*acosh(sqrt(z))/sqrt(z))
```

Writing `s = sqrt(x**2/a**2)`, the corresponding term entering line 1740, with positive parameter value and the prefactors multiplied out, is

```text
a*x/(2*s) * (pi/2 - I*acosh(s)).
```

Line 1740 replaces `s` by `x/a` throughout that term. In `sympy/simplify/powsimp.py`, `powdenest` (623–625) explicitly works on the logarithm's Riemann surface in this mode.

```python
if polar:
    eq, rep = polarify(eq)
    return unpolarify(powdenest(unpolarify(eq, exponents_only=True)), rep)
```

`polarify` substitutes polar dummies for the symbols (`sympy/functions/elementary/complexes.py`, 1471–1473). The root supplied by the inverse-function formula is an ordinary principal root. At all three points it equals `-x/a`. After the replacement, the pi term is constant and `_clean` drops it. The resulting outer branch is

```text
-I*a**2*acosh(x/a)/2 - I*a*x*sqrt(x**2/a**2 - 1)/2.
```

For real `x < -a` and `a > 0`, the derivative of `acosh(x/a)` is `-1/sqrt(x**2-a**2)`. Thus the returned derivative is `-I*sqrt(x**2-a**2)` where the integrand is `-I*x**2/sqrt(x**2-a**2)`. No additive constant accounts for this.

Intercepting **only line 1740** retained `s` and all three checks passed. At `-3` the derivative changed from `-I*sqrt(5)` to `-9*I/sqrt(5)`. At `-3+I` it changed from about `-1.26710-2.36760i` to `-0.56424-3.68092i`. A centered difference of the original primitive with real step `10**-12` also reproduced the incorrect derivatives at both points. The control at `3` has `s=x/a`. At `-1` the inner branch uses the even ratio `asin(s)/s`. Substituting 2 before integration or declaring the parameter positive bypassed this G expansion in the default call.

## Example 2 with x < -a

All five failures here share the same expansion, including the unrestricted symbol evaluated at 2, literal `sqrt(2)`, and forced `meijerg=True`. For positive `a` the integrated expression entering `hyperexpand`, including its external factor, was

```text
-exp_polar(-I*pi/2)/(2*sqrt(pi)*a)
    * meijerg(((1/2,), (1,)), ((0, 0), ()), x**2*exp_polar(-I*pi)/a**2).
```

This time `place=None`. The second Slater expansion won the weight comparison at `sympy/simplify/hyperexpand.py` 2433–2439 (46 operations versus 103 for positive `a`). It expands in the reciprocal argument. In `_meijergexpand.do_slater` (2301–2303) the half-power prefactor enters `_hyperexpand` along with the function.

```python
premult = (t/k)**bh
hyp = _hyperexpand(Hyper_Function(nap, nbq), harg, ops,
                   t, premult, bh, rewrite=None)
```

In `_hyperexpand` (2057–2059) and then `_meijergexpand` (2380) the relevant lines are

```python
r = carryout_plan(formula, ops) + p

return powdenest(r, polar=True).replace(hyper, hyperexpand_special)
```

```python
slater2 = powdenest(slater2.subs(t, 1/z0), polar=True)
```

At 2059 the trace contained `sqrt(x**(2*exp_polar(I*pi)))`, i.e. `u = sqrt(x**(-2))`. Suppressing the common phase and constant, the multiplier of `HyperRep_asin1` went from `a*u` to `a/x`. For a negative real x, `u = -1/x`. This changes an even function of x to an odd one even though the G argument depends only on `x**2`.

On `|x| > a`, `HyperRep_asin1._expr_small` (hyper.py 973–974) returns `asin(sqrt(z))/sqrt(z)`. With the external factors the expression should therefore be `-u*asin(a*u)/(a*u)`. The trace **before** 1740 already gave `-asin(a*u)/(a*x*u)` after projecting the constant phase. Denesting again gives `-asin(a/x)/a`. Its derivative is `1/(|x|*sqrt(x**2-a**2))`. Substituting `x=-sqrt(a**2+t**2)` for positive `t` gave exactly the negative of the integrand.

I checked each opportunity for the sign to disappear.

* Intercepting 1740 alone left all five failures. The even ratio on this branch cannot recover the missing sign. It also exposed a sign error in the normally passing `x=-1` control, where a second sign change in the `acosh` term had compensated for the first.
* Intercepting 2059 alone moved the conversion of `u` to `1/x` to 2380. Intercepting both moved it to 1740. I observed each conversion in the corresponding call.
* Intercepting all three retained `-asin(a*sqrt(x**(-2)))/a` for positive `a`. The symbolic interval check, the positive-parameter, literal and forced cases, and all controls passed. The unrestricted case gave the correct numerical derivative `-0.1490712` but the exact check still flagged a residual `exp_polar(0)` in `-exp_polar(0)/(3*sqrt(9-4*exp_polar(0)))`. That factor equals 1.

There is a separate caveat about testing the **unintegrated** G rewrite numerically. At `x=-3, a=2` its argument is `9*exp_polar(-I*pi)/4`. Direct `N` of the rewrite including its prefactor gave `+0.1490712`. Using argument phase `-pi+10**-9` gave `-0.1490712` to the displayed precision, in agreement with expanding the integrand symbolically before substitution. The opposite side gave the positive value. I did not diagnose numerical evaluation on that cut. The failing integration path never calls `N` on this intermediate G, and the sign change at 2059 is visible symbolically.

## Example 1 with x = -1 and a = -2

This failure survived both interventions. In `sympy/integrals/meijerint.py`, `_create_lookup_table` (93, 127–128) registers

```python
t = p*z**q
```

```python
add((b + t)**(-a), [1 - a], [], [0], [], t/b, b**(-a)/gamma(a),
    hint=Not(IsNonPositiveInteger(a)))
```

The pattern exponent is `1/2` and `b` matches the user's `a**2`. In `_rewrite_single` (1508–1510) the match is lifted structurally.

```python
for fro, to in subs.items():
    subs_[fro] = unpolarify(polarify(to, lift=True),
                            exponents_only=True)
```

I observed `polar_lift(a)**2` for that match. At `a=-2` it has argument `2*pi`, whereas the principal lift of 4 has argument zero. The table's prefactor in `_rewrite1` was `1/(sqrt(pi)*polar_lift(a))` with condition True. It contributes the wrong sign even at small x where the normalized binomial has no branch ambiguity.

I expanded the **integrand** returned by `_rewrite1` without integrating, multiplying the G by its returned factors. Projecting to ordinary values gave `x**2/(a*sqrt(1-x**2/a**2))` on the inner branch, hence `-1/sqrt(3)` instead of `1/sqrt(3)`. Repeating with an independent symbol `q` for `a**2` gave `sqrt(polar_lift(q))` in the denominator. At `q=4` both this rewrite and the derivative after forced G integration gave `1/sqrt(3)`.

## Related issues

I searched the SymPy issue index for integration, Meijer G, negative arguments, signs and branch errors, then searched bodies and comments for the radicals, reciprocal square arguments, `asin`, `acosh`, `hyperexpand`, `powdenest` and cross-references. I counted matches only when I could identify the offending transformation in the result. Line numbers below refer to the experiments above.

### Duplicates

* **#30319, item 5, first integral.** This is precisely example 2 with `a=sqrt(2)` before integration. I ran it at the linked issue's `x=-333/64`. The same reciprocal-root multiplier at 2059 produced a derivative of `+0.03838282` instead of `-0.03838282`. Keeping the root through all three calls restored the negative value.
* **#18060.** The comments identify exactly the same `-asin(1/x)` antiderivative on `x < -1` (example 2 with `a=1`). I reproduced both the positive derivative at `-2` and `integrate(1/(x*sqrt(x**2-1)), (x,-oo,-2)) == pi/6`. Keeping the reciprocal root through 2059, 2380 and 1740 gave `-pi/6`. The definite result follows directly from that same wrong primitive.
* **#23566, remaining Meijer G case.** For `integrate(1/sqrt(x**2-1), x, meijerg=True)`, the same outer `acosh` term as in example 1 loses `sqrt(x**2)` at 1740. At `x=-2` its derivative changed from `-1/sqrt(3)` to `1/sqrt(3)` when I intercepted that call alone. This confirms the MEMBER's observation in comment 1145517472. The older results from other integration methods are outside this match.

### Other reports sharing the cause

* **#10453, comment 174288117.** I ran both displayed integrals with unrestricted symbols and evaluated at `x=-3, y=2`. The first is example 2 verbatim after renaming the parameter. The three-call experiment changed its derivative from `+0.1490712` to `-0.1490712`. For `1/sqrt(x**2-y**2)`, intercepting 1740 alone changed `-0.4472136` to `+0.4472136`. I classified the comment separately from a duplicate because it asks for different inverse-function forms and does not identify the negative-axis failure. The original float coefficient complaint is unrelated.
* **#30231 and #30234.** Both lose a principal root at 1740, with different compositions. At `x=-4` for `sqrt(x**2-9)/x`, I observed `3*asin(3/x)` in the result. Intercepting 1740 left `3*asin(3/sqrt(x**2))` and changed the derivative from `-2.362278` to the integrand's `-0.661438`. For the forced G integral of `1/(1+sqrt(1-x**2))` at `-2+I/10`, retaining `x*acosh(sqrt(x**2))/sqrt(x**2)` changed the derivative from `0.186093+0.740956i` to the expected `0.262606-0.408012i`. The former involves a reciprocal inside `asin`, the latter a different table entry for a sum with a radical.
* **#30319, item 5, second and third integrals.** At `-333/64` I reproduced opposite-sign derivatives for `sqrt(x**2-1)/x` and `x**2*cos(acsc(x))`. At 2059 the respective factors `1/sqrt(x**(-2))` and `1/(x**2)**(3/2)` became `x` and `1/x**3`. With polar denesting suppressed at 2059, 2379–2380 and 1740 I got the correct derivatives `-0.981357` and `26.5678`. These involve other powers and the intervention also changed which expansion won, so I would only link these as sharing the cause.
* **#25123 and #25052, comment 1540886537.** I ran the direct `hyperexpand` comparison repeated in both. At real `y=-1` the original G with argument `y**(-2)` evaluated to `0.615363`, the expansion to `-0.615363`. Intercepting 2059 alone retained `Abs(y)` from `sqrt(y**2)` and restored the positive value. The negative-assumption variant was already correct there. These are expansion errors independent of integration. The original #25052 integral of `Abs(cos(x))` concerns trigonometric piecewise intervals. Its separate shifted sine-squared example gave the correct sign on master.
* **#30430.** I ran the two line-charge primitives at `x=1,a=-2` and the nested integral at `h=-1,w=1`. The same structural lift of a square as in the negative-parameter check produces a cubed polar factor in the denominator. Treating the square as an independent parameter gave derivatives `-8*sqrt(5)/25` and `-2*sqrt(5)/25` in place of their positives and changed `2-2*sqrt(2)` to `2*sqrt(2)-2`. For the shifted radical `1/sqrt((x-I)**2-1)`, the same denesting at 1740 takes place before undoing the shift. At `-2`, intercepting it gave `0.402248-0.248603i` in place of its negative. This report covers different exponents, nested limits and shifts.
* **#31275, V119 and V122.** These report incorrect test expectations. I differentiated the default result for `x**2*sqrt(5-x**2)` at `-3`. Intercepting 1740 kept the principal root in the `acosh` term and changed `21.125i` to the correct `18i`. For V122 I reproduced the #30430 shifted-radical result above with both default and forced G integration.
* **#28485 and #31287 G5/T7.** These share the structural lifting of a matched coefficient in `_rewrite_single` at 1509–1510. The extra full turn affects definite exponential integrals here. For #28485 I traced the match `-2*n*exp_polar(-I*pi)` with negative `n`. Lifting its factors gave `2*polar_lift(n)`, at `n=-1` a turn above the numeric match `2*exp_polar(-I*pi)`. Replaying just that match with the numeric phase and magnitude `-2*n` changed the whole-line Gaussian from `8.878186` to `4.818029` at `-1`, agreeing with completing the square. For G5, `_rewrite_single(exp(-I*n*x), x)` gave the G argument `x*exp_polar(I*pi/2)*polar_lift(n)`, a turn above the one obtained by substituting `n=-7/10` first. Replaying the latter phase with magnitude `-n` in the integral over `(0,oo)` with denominator `x+1` changed `4.54394+5.55078i` to the number-first `0.496201+0.745137i`. Lifting the matched product as a whole in the forward transform of `1/(1+x**2)` changed `pi*exp(-2*pi*n)` to `pi*exp(2*pi*n)`, as required by evenness. I did not test the inverse transform.

### Candidates excluded and limits

* **#20982 and #22126** give the correct derivatives on master at `-2` and `I`. I reproduced the older failures on SymPy 1.7.1 and 1.8. The selected reciprocal expansions already contained `sqrt(1-1/x**2)` and `-sqrt(1+x**(-4))/2` respectively before final denesting. Bypassing polar denesting throughout those expansions and the final step left the errors in place. The lost roots visible in the unused alternatives do not establish a match.
* **#2537, #2975, #11806 and #10211** originally concern symmetric limits or positive parameters. On 1.0 I reproduced the even-in-x forms of the first three primitives at positive scale and the same form for the shifted kernel of #10211 after centering it. They survived the denesting experiment. I found no evidence that their original symptoms require the negative-parameter error isolated in #30430. For the historical runs I used release sources in scratch with Python import compatibility shims.
* **#29900** already has `-u**3` before 2059 for negative `u` in the sine example. The G rewrite has argument `u**6/4`, and none of the observed denesting calls changed that sign. **#30685** still gave derivative `0.002405` instead of `6.497595` at `1/2` with the calls intercepted. **#29792** still gave `-1`. **#30484** changed value but remained wrong. I could not isolate a common root conversion for those last three.
* **#18136** gave a condition `y > 0` with `noconds=False` for real frequency, unlike the negative-symbol case of #31287. **#22787** concerns a different Fourier kernel and I did not establish a signed coefficient match. **#11045** reports an interval evaluation exception for positive x. **#10453**'s original decimal prefactor, **#23494**'s float exponent on a positive interval and **#23069**'s unevaluated endpoint expression provide no evidence of the sign loss here.
* I excluded the other **#30430** items. For `erf(x**3)` at `I` the lower-gamma expression still failed after the intervention. The shifted linear power has no squared scale and failed even with the final denesting intercepted. The absolute-value examples concern interval splitting or incomplete evaluation. I found no matching conversion in the reported **#31283** H1–H5 examples or **#31287** G1, which matches a different signed radical table entry.

I did not exhaustively review unrelated items in multi-example reports, search mpmath or discussions, or test every historical version. I did not check continuity at branch boundaries, singular points, or all complex sectors. These local derivative tests do not certify a global primitive. I ran no full SymPy test suite.
