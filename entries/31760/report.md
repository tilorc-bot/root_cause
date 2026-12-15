# SymPy #31760 — Definite integrals across a pole in a function argument

On master `3de2294ddc`, **32 of the 33 failures occur in interval evaluation**. A primitive can have the right derivative on each open subinterval and still give a wrong endpoint difference across the union. With symbolic inputs, the returned difference also commits to endpoint values or a direction before the interval is known. **Sine left half** fails earlier, in the Meijer G representation of the integrand.

I ran `repro.py` with a Python profile hook recording the arguments, locals and return values of `Expr._eval_interval`, the limits it called and the output of `_add_atan_floor_terms`. I then isolated individual decisions with temporary, process-local probes. Line numbers below refer to that master commit.

## Interior jumps with fixed data — 13 checks

In `sympy/integrals/integrals.py`, `Integral.doit` passes ordinary antiderivative terms together to interval evaluation (lines 954–956).

```python
evalued = Add(*others)._eval_interval(x, a, b)
evalued_pw = piecewise_fold(Add(*piecewises))._eval_interval(x, a, b)
function = uneval + evalued + evalued_pw
```

For the Gaussian the trace showed `F = -sqrt(pi)*erf(1/x)/2`. Differentiation gives the integrand for nonzero real x. Splitting at zero gives
`[F(0-) - F(-1)] + [F(1) - F(0+)]`. The two inner values are `sqrt(pi)/2` and `-sqrt(pi)/2`, respectively. The observed answer is exactly the outer difference `-sqrt(pi)*erf(1)`.

In `sympy/core/expr.py`, `Expr._eval_interval` initializes `value = B - A` (1038). For comparable bounds (1040), its entire search for interior points is at 1047–1051.

```python
singularities = solveset(self.cancel().as_numer_denom()[1], x,
    domain=domain)
for logterm in self.atoms(log):
    singularities = singularities | solveset(logterm.args[0], x,
        domain=domain)
```

The denominator of the **whole** Gaussian primitive is 2. The denominator x occurs only inside `erf`. There are no logs. The trace showed `singularities = EmptySet`, so the following code inside the loop never ran (1057–1062).

```python
if not s.is_comparable:
    continue
if (a < s) == (s < b) == True:
    value += -limit(self, x, s, "+") + limit(self, x, s, "-")
elif (b < s) == (s < a) == True:
    value += limit(self, x, s, "+") - limit(self, x, s, "-")
```

**Experiment.** I intercepted only the `solveset` call at 1047 for each primitive, supplying a singleton with the known interior point. I left endpoint evaluation, logarithm tests, limits and arithmetic unchanged. The public Gaussian call then returned `sqrt(pi) - sqrt(pi)*erf(1)`. The table gives the change in the result of running the interval evaluator on the traced primitives. Each change exactly accounts for the corresponding discrepancy.

| Failing check(s) | Point | Change |
|---|---|---|
| Gaussian, Gaussian asymmetric | 0 | +√π |
| Gaussian reversed | 0 | −√π |
| Sine integral (primitive `-Si(1/x)`) | 0 | +π |
| Tanh derivative, tanh interval | 0 | −2 |
| erf interval, Erf rational argument | 0 | −2 |
| erfc interval | 0 | +2 |
| Si interval, atan interval | 0 | −π |
| Erf plus tanh | 0 | −4 |
| 30319 example 4 | 1/√3 | +π/√3 |

The mixed primitive has two jumps at the same point. In the subtraction control the jumps cancel. Supplying zero changed neither that result nor those for `erf(1/x)**2` and `erf(1/x**2)`, which have equal limits. With zero as a Gaussian endpoint, the trace showed the correct one-sided limit, and supplying zero again had no effect. Integrating the derivative of `atan(1/x)` used the continuous primitive `-atan(x)`, explaining the passing public call.

## Symbolic inputs — 19 checks

**Interior after substitution (10).** These are Gaussian real shift 0 and one half, Gaussian unconstrained shift zero, Tanh derivative real shift zero, all five `interval shift zero` checks and Erf plus tanh shift zero. For both real a and unrestricted z the trace again showed an empty set and an unconditional endpoint difference. Setting a to 0 or 1/2 afterwards omits exactly the same jump as in the fixed case. The difference works for shifts ±2 and for the Gaussian at z = i because there is no pole on the path.

There is a second obstacle here. Even solving `x-a` on the interval gives `Intersection({a}, Interval(-1, 1))`, with membership undecided. When I supplied just `{a}` or `{z}` to the loop, the result stayed unchanged. Both symbols have `is_comparable == False` and hit 1057–1058. Specializing the Gaussian primitive first and supplying `{1/2}` instead changed the result by √π. A real assumption alone establishes no ordering relative to the endpoints.

**Pole at an endpoint after substitution (7).** These are Gaussian real shift −1 and 1 and the five `interval shift one` checks. The nested `_eval_endpoint` in the same method (1014–1020) runs before the interior scan.

```python
C = self.subs(x, c)
if C.has(S.NaN, S.Infinity, S.NegativeInfinity,
         S.ComplexInfinity, AccumBounds):
    if (a < b) != False:
        C = limit(self, x, c, "+" if left else "-")
    else:
        C = limit(self, x, c, "-" if left else "+")
```

For example, `erf(1/(1-a))` contains none of those markers. The expression survives as is. Later `.subs(a, 1)` produces `erf(zoo)` without another call to the interval evaluator. I compared substituting ±1 before and after interval evaluation for all five functions and the scaled Gaussian primitive. Early substitution gave the correct inward limits, including `sqrt(pi)*erfc(1/2)/2` for either Gaussian endpoint. Late substitution left a function of `zoo` or, for tanh, `nan`. These points are outside the strict interior tests at 1059 and 1061.

**Si from zero to symbolic bound −1 and 0 (2).** With lower bound 0 and upper bound a, the equality guard `if a == b:` (1026–1027, using the method's local names) does not return zero before substitution. The relation `0 < a` is undecided, yet `(0 < a) != False` evaluates to Python `True`. I traced a right-hand limit of π/2 at zero and the return value `Si(1/a) - pi/2`. For a = −1 the required approach is from the left, giving −π/2 at zero. For a = 0 the endpoints coincide but late substitution gives `Si(zoo) - pi/2`. Passing −1, 0 and 1 directly gave `pi/2 - Si(1)`, 0 and `Si(1) - pi/2`. Only the last agrees with late substitution.

## Sine left half — 1 check

In `sympy/integrals/integrals.py`, `Integral.doit` (751–752, 761) specializes the variable on [−1, 0].

```python
elif all(i.is_nonpositive for i in l) and not x.is_nonpositive:
    d = Dummy(negative=True)
```

It repeats the calculation with `did = self.xreplace(reps).doit(**hints)`. This sign assumption is valid in the open interval. For the resulting negative variable n, `Integral._eval_integral` reaches `h = meijerint_indefinite(g, x)` (1342). The trace showed `+Si(1/n)` already at the return from `_meijerint_indefinite_1`. Its derivative is **minus** the integrand. Interval evaluation correctly used the left limit −π/2 for this wrong primitive.

In `sympy/integrals/meijerint.py`, `_meijerint_indefinite_1` calls `gs = _rewrite1(f, x)` (1695). That separates the factor `1/n` and calls `_rewrite_single` on the sine (1618–1619). The entry in `_create_lookup_table` (93, 170) is

```python
t = p*z**q
# ...
add(sin(t), [], [], [S.Half], [0], t**2/4, sqrt(pi))
```

The default condition in `add` is true (95). The match for `sin(1/n)` has p = 1 and q = −1. The code lifts the matched parameters (1507–1511) and substitutes the variable with `g = g.subs(subs).subs(z, x)` (1527). Squaring loses the sign of the variable. For real t the resulting G expression on the positive axis represents `sin(sqrt(t**2)) = sin(Abs(t))`. The returned representation, with condition True, is

```python
sqrt(pi)*meijerg(((), ()), ((S.Half,), (0,)), 1/(4*n**2))
```

I evaluated this **before integration or hyperexpansion** at n = −1. It gives +0.841470985 versus −0.841470985 for the sine. `hyperexpand` of the representation gives `-sin(1/n)` for negative n and the correct sine for positive n. Thus the mismatch is present at the lookup stage. With `meijerg=False` or `manual=True` I obtained `-Si(1/n)` and the correct left half. In a separate run I negated only the returned sine coefficient for this negative argument. That changed the default left half to `pi/2 - Si(1)`, leaving the full interval at `-2*Si(1)`. The full interval also failed with `manual=True`, consistent with its independent jump error.

## Related issues

I searched the SymPy tracker titles, bodies and comments for the issue numbers, `_eval_interval`, reciprocal arguments, jumps and discontinuous primitives, symbolic bounds, negative variables, sine powers and Meijer G sign errors. I counted a match when the same operation lost the same information. A wrong sign or a call to the same integrator alone was insufficient.

### Confirmed overlaps

- **#30319, example 3.** I ran the reported integral over the whole real line. The default call, `meijerg=False` and `heurisch=True` each passed `-atan(cos(x)/(x**3-4*x))` to interval evaluation and returned 0. Subtracting the integrand from the derivative simplified to 0. The outer denominator is 1 and the scan returned the empty set. At each of −2, 0 and 2 the left and right limits were −π/2 and π/2. Supplying those three points to the same loop gave −3π. The numerator contains a cosine, but the missed poles are again inside the argument.
- **#30319, example 4.** I integrated `atan((3*x-x**3)/(1-3*x**2))` from 0 to √3, both normally and manually. Both returned values equivalent to `-3*log(2)`. The default primitive is x times that angle minus `3*log(x**2+1)/2`. Its derivative checked out, the denominator is 2, and the log argument has no real zero. At 1/√3 the angle goes from π/2 to −π/2. Supplying this point alone in the public call produced `sqrt(3)*pi/3 - 3*log(4)/2`. In both examples the earlier atan handling in `Integral.doit` (889) leaves the pole intact. In `sympy/integrals/integrals.py`, `_atan_floor_correction` (125–127) starts with `parts = [i for i in ordered(atan_arg.atoms(tan, cot)) if i.has(x)]` and returns `None` for empty parts. Neither argument contains tan or cot.
- **#20370, the logarithmic branch for symbolic positive p (called a in #20370).** I got 0 for `integrate(1/(1+p*cos(x)), (x,0,2*pi))`, also after setting p to 1/2. I captured its logarithmic primitive and set p to 1/2 **in that primitive**. The log arguments become `tan(x/2) ± sqrt(3)*I`. Neither has a real zero. Both have a pole at π invisible in the outer denominator 3. The derivative matched the integrand. The primitive had limits 0 and `-4*sqrt(3)*pi/3` there. The unmodified evaluator gave 0 and supplying π gave `4*sqrt(3)*pi/3`. The unspecialized calculation has an additional complication. Iterating the symbolic union raised `TypeError` on a `ConditionSet`, caught at 1063–1064. Adding π alone to that union still gave 0. Replaying with just the known candidate π gave the correct value at p = 1/2. I count only the missed pole in the argument.
- **#29900, negative x and `sin(x**3)`.** I ran the indefinite integral and differentiated it. At −1 the derivative was +0.841470985 and the input −0.841470985. The same sine lookup returned the G function above with argument `x**6/4`, again with the wrong sign already at −1. It expanded to `-sin(x**3)`. Negating only that lookup coefficient made the derivative agree at −0.5, −1, −1.7 and −2. This overlaps only with Sine left half.

### Cases excluded

| Issues | Evidence and distinction |
|---|---|
| #30447, #30448, #16046 | I traced the manual radical integral, the manual exponential integral at b = 0, and the nested exponential respectively. Their primitives contain complex logs or `Ei(exp(I*x))`. Arguments cross branch cuts at finite nonzero values. There is no pole in the argument at the jump. |
| #24004, #31758 | #24004 gave 0 with finite principal `atan2` values at both fixed endpoints. #31758 gave the wrong left limit for `exp(atan(1/x))` even outside integration, whereas the bare atan left limit was correct. |
| #26778 | For `1/x` on [−t,t], line 1040 skips the entire scan with symbolic bounds. I got `log(t)-log(-t)`, then −iπ at t = 1. With fixed bounds the log zero is detected and the result is `nan`. Neither a hidden pole nor an endpoint direction decision explains that example. |
| #4215, #9270, #12133, #11079, #5409 | The reciprocal-square examples and the secant-square integral now returned infinity. The denominators are exposed. #5409 gave `nan` with both endpoints detected, a divergent case. |
| #2354, #6278, #13749, #11165, #13112 | On master the reported cosine and sine period integrals gave `2*pi/sqrt(3)` and the squared-sine example gave π/4. The traced cosine primitive already contained a floor term. |
| #25052, #25066, #23223, #15402, #30319 example 1 | Periodic sign regions of absolute values use Piecewise. I traced the wrong sine branch in #25052 and only two pieces over the full interval in #30319 example 1. The shifted sine-square examples in a #25052 comment and in #26566 gave the correct signs here. |
| #25123, #29792, #31287 I1 and G5 | The negative-variable G expansion in #25123 matched its numerical G value at −1. Its real-symbol expansion failed there. #29792 reached the shifted Meijer routine with integrand −1. I1 describes a shift that invalidates the sign assumption and G5 a complex exponential coefficient. None uses the failing sine lookup. |
| #18060, #30319 example 5, #30430, #31365 | These concern radical or other special-function branches. I saw the `-asin(1/x)` branch in #18060, a different `erf` table entry for #30430 at i, and a radical/asinh primitive for #31365. No common failing sine rule or interior argument pole was established. |
| #22033, #25786, #23846, #27050 | #22033 and #25786 now gave π/32 and a positive Gaussian integral respectively. For #23846 I got a TypeError with symbolic upper bound and an unevaluated negative half. For #27050 I traced two opposite primitives on [−π/2, 0] and [0, π/2] giving 0 in total. Their `tan(x/2)` arguments have no pole there. |

### Limits of the investigation

I checked the recorded cases and selected related examples on this master only. I did not test proposed patches, bisect regressions, run the full SymPy suite or classify all complex branches, arbitrary moving poles or divergent integrals. I did not search mpmath, discussions or unmirrored material. I did not execute every search hit, historical version, variant or example in the multi-issue reports.
