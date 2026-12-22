`Piecewise._intervals` treats a trigonometric inequality solved over one period as a complete description of a branch on the real line. In #18384 this drops the positive branch on the third quadrant, so SymPy integrates the negative of the requested function there.

## From the integrand to the wrong interval

All line numbers and experiments refer to SymPy master `3de2294ddce7`. Write `p = sin(x)*cos(x)` and `A = sin(x)**2/2`. For the finite real limits here, `Integral.doit` in `sympy/integrals/integrals.py` (794–813) rewrites the absolute value using `Abs._eval_rewrite_as_Piecewise` in `sympy/functions/elementary/complexes.py` (700–702).

```python
if arg.is_extended_real:
    return Piecewise((arg, arg >= 0), (-arg, True))
```

For definite integrals, `Integral._eval_integral` in `integrals.py` (1183–1185) integrates each branch separately. Then `Integral.doit` (955) evaluates the resulting piecewise expression over the limits.

```python
if isinstance(f, Piecewise):
    return f.piecewise_integrate(x, **eval_kwargs)
# ...
evalued_pw = piecewise_fold(Add(*piecewises))._eval_interval(x, a, b)
```

I recorded function returns and frame locals with `sys.setprofile` while evaluating the definite integrals. The branchwise primitive was `Piecewise((A, p >= 0), (-A, True))`. Both formulas differentiate correctly on their respective open pieces. The problem appears when deciding where to use each formula.

In `sympy/functions/elementary/piecewise.py`, `Piecewise._intervals` calls its local `_solve_relational` and substitutes the returned condition (664–670, 696–703).

```python
rv = _solve_inequality(r, sym)
# ...
reps[r] = s
# ...
args = [i.xreplace(reps) for i in self.args]
```

For both `p >= 0` and `sin(2*x) >= 0`, `_solve_inequality` in `sympy/solvers/inequalities.py` (896–901) reaches `rv = solve_univariate_inequality(ie, s)`. This uses the default real domain. The solver documents its one-period restriction at lines 482–484. In `solve_univariate_inequality` (554–555, 579–582) the trace showed `period = pi` for the **signed** expression.

```python
e = expr.lhs - expr.rhs
period = periodicity(e, gen)
# ...
inf, sup = domain.inf, domain.sup
if sup - inf is S.Infinity:
    domain = Interval(0, period, False, True).intersect(_domain)
    _domain = domain
```

For a real symbol I got `(0 <= x) & (x <= pi/2)` from `_solve_inequality(p >= 0, x)`. At `5*pi/4` that is false although `p = 1/2`. In the actual definite calls with nonnegative endpoints, `Integral.doit` (749–761) uses a positive dummy. The lower bound simplifies away, so the recorded relation was just `x <= pi/2`. Either way the next positive interval is absent.

`Piecewise._eval_interval` (595–629) gets the intervals without the integration limits. It clips them to the requested range, assigns the default to all still unassigned pieces and sums the changes in the selected primitives.

```python
ok, abei = self._intervals(x)
# ...
done = [(lo, hi, -1)]
# ...
if p[:2] == (-oo, oo):
    # all undone intervals will get this key
    for j, (a, b, i) in enumerate(done):
        if i == -1:
            done[j] = a, b, k
    break  # nothing else to consider
# ...
k = abei[i][-2]._eval_interval(x, a, b)
```

## Checks and isolation

The trace for `[pi, 2*pi]` had `abei = [(-oo, pi/2, A, 0), (-oo, oo, -A, 1)]` and `done = [(pi, 2*pi, 1)]`. This single branch choice accounts for all five failures.

| Check | Primitive used on the indicated range | Returned | Correct |
| --- | --- | --- | --- |
| Integral.doit from pi to 2pi | `-A` throughout | 0 | 1 |
| third quadrant | `-A` from pi to 3pi/2 | -1/2 | 1/2 |
| inside third quadrant | `-A` from 7pi/6 to 4pi/3 | -1/4 | 1/4 |
| from 0 to 2pi | `A` to pi/2, then `-A` all the way to 2pi | 1 | 2 |
| double angle from pi to 2pi | `cos(2*x)/4` throughout | 0 | 1 |

On the third quadrant `A` increases from 0 to 1/2, and on the shorter interval from 1/8 to 3/8. Even that shorter interval, with no zero or discontinuity inside it, gets the wrong sign. The first two quadrants are covered correctly, and the default happens to be right on the fourth. The signed control bypassed this branch selection.

I also called `abs(p).rewrite(Piecewise).piecewise_integrate(x)._eval_interval(x, pi, 2*pi)` directly with real `x` and got 0. In a separate process I temporarily substituted `((0 <= x) & (x <= pi/2)) | ((pi <= x) & (x <= 3*pi/2))` for just the two inequality results above. This describes the relevant positive pieces through `2*pi`, ignoring isolated endpoints. The direct call gave 1 and the unchanged `repro.py` passed all ten checks. Neither the branch primitives nor the interval summation changed. I did not test general symbolic limits, complex contours or older releases.

## Related issues

I searched SymPy issue titles, bodies and comments for absolute values, signs, square roots of squares, trigonometric conditions, periodic integration, `Piecewise`, `_intervals` and references to matching issues. I counted a match when the same substitution in `_intervals` loses a required branch. Below, ranges denote calls to `integrate(f, (x, a, b))` or the corresponding `Integral.doit()`. I checked the solver results and branch selections as above, with a separate `_intervals` wrapper for #27050.

### Later periods

- **#29072** and **#23223** (comment 2351794126). I ran the absolute product on `[0, 2*pi]` with both a plain and a real symbol. Both gave 1 instead of 2, with just the split at `pi/2`.
- **#15402**, **#17791** and **#23223**. For `Abs(sin(x))` starting at 0 the positive branch ended at `pi` and never recurred. Upper bounds `7*pi`, `3*pi` and `4*pi` gave 2, 2 and 4 instead of 14, 6 and 8. In #17791 both 4 and `4 + 2*pi` gave `3 + cos(4)`. The extra full turn adds 4, so the latter should be `7 + cos(4)`.
- **#28400** and **#30319** (example 1). For `Abs(sin(n*x))` only the first positive lobe through `pi/n` survived. From 0 to `2*pi` I got 2 and 4/3 for frequencies 2 and 3 instead of 4 each. Frequency 3 to `3*pi` gave 2/3 instead of 6, and frequency 2 to `3*pi/2` gave 1 instead of 3. In #28400's `Abs(cos(2*x))` example to `2*pi`, the positive pieces stopped at `pi`, giving 2 instead of 4.
- **#26068**. Integrating `sqrt(Abs(cos(2*x)))` produced a sum containing `Integral(sqrt(-cos(2*x)), (x, pi, 2*pi))`. Only the positive pieces in `[0, pi)` survived. On `[-10, 10]` the same negative branch covered both outer ranges. It gives imaginary values wherever the cosine is positive there.
- **#31275 V83**. Calling `Piecewise((-cos(x), sin(x) >= 0), (cos(x), True))._intervals(x)` returned success with only `[0, pi]` and the default. Integrating this function from `2*pi` to `5*pi/2` gave 1 instead of -1. Integrating the corresponding 1/0 indicator from 0 to `4*pi` gave `pi` instead of `2*pi`.
- **#10006** (comment 1843359121). For real `x`, `integrate(Abs(sin(x)), x)` uses `Piecewise._eval_integral` (line 451 calls the same `_intervals`). Its last branch is `cos(x) + 4` for all `x > pi`. I differentiated it at `5*pi/2` and got -1 instead of 1.

### Negative arguments

For real `x` the solver gave only `[0, pi/2]` and `[3*pi/2, 2*pi)` for `cos(x) >= 0`. With wholly nonpositive endpoints the negative dummy from `Integral.doit` made that condition simplify to false.

- **#25052** and **#27379**. Both `Abs(cos(x))` and `sqrt(cos(x)**2)` on `[-pi/2, 0]` used only `-sin(x)` as primitive, giving -1 instead of 1.
- **#25066**. The same default gave `-sin(1)` instead of `sin(1)` on `[-1, 0]`. For `Abs(sin(x))` on `[-2*pi, 0]` the sine condition also reduced to false, giving 0 instead of 4.
- **#23223**. On `[-pi/2, pi/2]` the negative half cancelled the positive half, giving 0 instead of 2 for `Abs(cos(x))`. The indefinite result also differentiated to `-sqrt(2)/2` at `-pi/4`.
- **#21387**. For `sin(t)*Abs(cos(t))` on `[-pi, pi]` the default covered all of `[-pi, 0]`, giving 1. The issue's explicit intervals gave 0, as required by oddness.
- **#27050**. I repeated the substitution and simplification, obtaining `sqrt(cos(u)**2)*cos(u)/(1 + sin(u)**2)`. On `[-pi/2, pi/2]` the first branch started at 0 and the integral was 0. The integrand is even and positive inside. I checked by differentiation and endpoint limits that `sqrt(2)*atan(sqrt(2)*tan(u)) - u` gives a difference of `(sqrt(2)-1)*pi`. I did not investigate the runtime.
- **#20755**. For `U = stats.Uniform('U', -1, 1)`, `stats.E` gave 0 for both `Abs(cos(U))` and `Abs(1/cos(U))`. The nested integration used the same incomplete cosine intervals when building the inner primitive. Extending the first cosine interval back to `-pi/2` in the temporary experiment gave `sin(1)` and approximately 1.22619 respectively, consistent with integrating the positive cosine and secant on `[0, 1]`.

### Exclusions and scope

- **#16046**. The linked exponential integral gave 0 via `-I*Ei(exp(I*x))` without a piecewise interval call. A comment repeats #18384's input but asks about an unevaluated result. I did not count that repost as a separate wrong-result report.
- **#14052** concerned a replaced default. The default is intact here. Its `Abs(sin(x))` integral over `[0, 2*pi]` gave 4, also covering the example mentioned in **#6227**. **#23025** discusses numerical evaluation, and its symbolic example to 4 gave the correct `3 + cos(4)`.
- **#15730** with its unassumed symbol and **#27234** with a symbolic phase left integrals unevaluated, as did the shifted cosine from **#23223**. **#14858** has an unresolved radial parameter and the sine stays nonnegative throughout its angular range. **#20449** spans one period of its condition. I stopped the floating-point example after 25 seconds without establishing a missing interval.
- The tangent example in **#20872** and the tangent, secant and cosecant exceptions in **#20755** raised a comparison error involving `zoo`. I found no evidence that omitting repeated intervals caused those exceptions. Its `acot` example had no detected period. The squared sine in **#25052** and **#26566** concerns a separate sign problem without a periodic branch condition.
- **#9721**, **#10033**, **#18346**, **#19997** and **#27573** concern inequality results themselves. **#31286 I3** intersects a restricted solution with an explicit domain inside the solver (lines 518–523), a path absent here. **#13207** and **#22935** concern period selection. Here the signed period is correct.
- **#24127** concerns differentiation and limits, **#25656** has contradictory linear bounds, and **#15457** and **#21166** have a single nonperiodic breakpoint. **#26999** reports an unevaluated transform in generated code. None establishes loss of repeated integration intervals.
- **#5677** and **#19738** concern unevaluated or slow indefinite square-root integrals. In **#18527** the unexpected absolute value appears in the output of manual integration. **#20370** concerns a parameter-dependent reciprocal with no absolute value or periodic sign test in the input. I found no evidence of this branch error in those reports.

I did not search mpmath, discussions, external links or attachments, or exhaustively check transformations that introduce periodic conditions indirectly. I did not test every example in multi-part issues or trace unrelated search hits.
