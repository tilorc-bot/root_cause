`Piecewise._intervals` treats a sign test solved over one period as a complete description of where each branch applies. For `Abs(sin(x))` this makes definite integration use the primitive of `-sin(x)` everywhere after π, even between 2π and 3π where sine is positive. All four failing checks lose area this way.

## From the absolute value to the wrong interval

I traced master at `3de2294ddc`. I use `u` below for the dummy variable. All seven checks have nonnegative endpoints. In `sympy/integrals/integrals.py`, `Integral.doit` (749–761) makes the integration variable positive for these bounds. It then rewrites the absolute value using a real variable (794–801).

```python
if all(i.is_nonnegative for i in l) and not x.is_nonnegative:
    d = Dummy(positive=True)
```

```python
xr = Dummy("xr", real=True)
function = (function.xreplace({xab[0]: xr})
    .rewrite(Piecewise).xreplace({xr: xab[0]}))
```

The trace showed `Piecewise((sin(u), sin(u) >= 0), (-sin(u), True))`. For a definite integral, `doit` calls `Integral._eval_integral` (807–813, 1184–1185), then evaluates the branches over the bounds (955).

```python
if isinstance(f, Piecewise):
    return f.piecewise_integrate(x, **eval_kwargs)
```

```python
evalued_pw = piecewise_fold(Add(*piecewises))._eval_interval(x, a, b)
```

The intermediate result was `Piecewise((-cos(u), sin(u) >= 0), (cos(u), True))`. Both primitives differentiate correctly on their respective open pieces. The calculation depends on knowing **every** interval where each applies.

In `sympy/functions/elementary/piecewise.py`, `Piecewise._eval_interval` asks for the branch ranges with `ok, abei = self._intervals(x)` (595). Neither bound is passed. In `Piecewise._intervals`, the nested `_solve_relational` calls `rv = _solve_inequality(r, sym)` (668). Lines 695–703 replace the original condition with that result.

```python
for r in keys:
    ok, s = _solve_relational(r)
    if ok != True:
        return False, ok
    reps[r] = s
# process args individually so if any evaluate, their position
# in the original Piecewise will be known
args = [i.xreplace(reps) for i in self.args]
```

For this nonpolynomial inequality, `_solve_inequality` in `sympy/solvers/inequalities.py` reaches `rv = solve_univariate_inequality(ie, s)` (901). The latter documents the one-period restriction (482–484). It computes `period = periodicity(e, gen)` (555) and restricts the infinite domain (579–582).

```python
inf, sup = domain.inf, domain.sup
if sup - inf is S.Infinity:
    domain = Interval(0, period, False, True).intersect(_domain)
    _domain = domain
```

I logged the domain changing from `Reals` to `Interval.Ropen(0, 2*pi)`. The period here is that of **sine**, 2π. The answer was `u <= pi` for positive `u`. For an unconstrained symbol, calling the same primitive's `_intervals(x)` directly gave `(True, [(0, pi, -cos(x), 0), (-oo, oo, cos(x), 1)])`. In the actual integral it gave `(True, [(-oo, pi, -cos(u), 0), (-oo, oo, cos(u), 1)])`. Neither includes the next positive lobe. At 5π/2 the original condition is true and its replacement is false.

Back in `Piecewise._eval_interval` (603–618), the first range is clipped to the requested interval. The default takes every unassigned span. Lines 629–634 then accumulate a separate endpoint difference for each span.

```python
if p[:2] == (-oo, oo):
    # all undone intervals will get this key
    for j, (a, b, i) in enumerate(done):
        if i == -1:
            done[j] = a, b, k
    break  # nothing else to consider
```

```python
k = abei[i][-2]._eval_interval(x, a, b)
```

## Experiments on the checks

I used a Python line trace to inspect `done` and the summands `k`. For the reported upper bound `b = 4 + 2*pi`, the trace showed `[(0, pi, 0), (pi, b, 1)]`. The terms were 2 and `cos(4) + 1`. Starting at 4 gave just `[(4, b, 1)]` and the difference `cos(b) - cos(4) = 0`. Stopping at `5*pi/2` gave terms 2 and 1. Thus SymPy actually splits at π, but misses the switch back at 2π and the end of that positive lobe at 3π.

To isolate that omission I temporarily wrapped `_solve_inequality` in memory. For `sin(u) >= 0` only, I returned the original answer OR `((u >= 2*pi) & (u <= 3*pi))`. This supplies the one missing positive interval relevant to these checks. I reran the same seven definite integrals, leaving the branch primitives, clipping and summation unchanged.

| Bounds | Master | With the extra interval |
|---|---|---|
| 0 to 4 | `3 + cos(4)` | `3 + cos(4)` |
| π to 4 | `1 + cos(4)` | `1 + cos(4)` |
| 0 to 4 + 2π | `3 + cos(4)` | `7 + cos(4)` |
| 4 to 4 + 2π | 0 | 4 |
| 0 to 4 + π | `3 - cos(4)` | `5 + cos(4)` |
| 0 to 2π | 4 | 4 |
| 0 to 5π/2 | 3 | 5 |

Each discrepancy is twice the integral of sine over the part of the missing lobe traversed, since the sign is reversed. Both intervals ending at 4 + 2π traverse the whole lobe and lose 4. The other two lose `2*(1 + cos(4))` and 2 respectively. This also explains why the three shorter checks work. Independent mpmath quadrature split at multiples of π gave approximately 2.34635638, 4.34635638 and 6.34635638 for upper bounds 4, 4 + π and 4 + 2π.

## Related issues

I searched SymPy issue titles, bodies and comments for references to #17791, #15402 and the matches I found, as well as combinations of integration, absolute values, square roots of squares, trigonometric sign tests, `Piecewise`, periodic inequalities and the solver names. I checked the issue type in the tracker index. My comparisons below are on master.

### Duplicate definite integrals

For each row I ran the indicated definite integral and logged `_solve_inequality` and `Piecewise._intervals`. I then repeated it with a temporary wrapper around `_intervals` that supplied the positive ranges covering the integration bounds, keeping the original expressions and default. For instance, for `sin(n*x)` these were intervals from `2*k*pi/n` to `(2*k+1)*pi/n`. Arrows show the original result and the result with those ranges. I class these as duplicates because each is an absolute trigonometric factor in a definite integral, with the wrong sign assigned outside the solver's first period.

| Issue | Input and observation |
|---|---|
| #15402 | `Abs(sin(x))` from 0 to 7π gave 2 → 14. Again the first branch stopped at π. This independently confirms the duplicate link in #17791. |
| #18384, #29072 | `Abs(sin(x)*cos(x))` on [π, 2π] gave 0 → 1 and on [0, 2π] gave 1 → 2. The test reduced to `u <= pi/2`, missing [π, 3π/2]. That quarter-turn alone gave −1/2. The product is `sin(2*x)/2`. |
| #21387 | `Abs(cos(t))*sin(t)` on [−π, π] gave 1 → 0. The cosine ranges start at zero, missing [−π/2, 0]. The issue's explicit intervals gave 0 directly, as expected by oddness. |
| #23223 | `Abs(cos(t))` on [−π/2, π/2] gave 0 → 2, with the same missing negative half. For the sine examples in comment 1062980223, bounds π and 2π worked, while 3π gave 2 → 6 and 4π gave 4 → 8. I also got 1 → 2 for the product in comment 2351794126 using a real symbol. |
| #25052, #27379 | `Abs(cos(x))` on [−π/2, 0] gave −1 → 1. The `sqrt(cos(x)**2)` spelling in #27379 did too. With a negative dummy the first-period condition simplified to `False`, leaving only `-sin(u)` as primitive. |
| #25066 | The same `False` occurred for both negative ranges. Absolute cosine on [−1, 0] gave `-sin(1)` → `sin(1)` and absolute sine on [−2π, 0] gave 0 → 4. |
| #27050 | The substitution produced `sqrt(cos(u)**2)*cos(u)/(1 + sin(u)**2)`. The default result on [−π/2, π/2] simplified to 0. Repeating the comparison with `heurisch=False` gave 0 → `sqrt(2)*pi - pi`. Cosine is nonnegative throughout, yet the original first branch covered only the right half. |
| #28400 | On [0, 2π], absolute sine at frequencies 2 and 3 gave 2 → 4 and 4/3 → 4. Absolute cosine at frequency 2 gave 2 → 4. The shorter sine example at frequency 2 ending at 3π/2 gave 1 → 3. The solver retained only the first period of the scaled argument. |
| #30319, item 1 | `Abs(sin(n*x))` from 0 to `n*pi` gave 2 → 4 for n = 2 and 2/3 → 6 for n = 3. The latter also gave 2/3 → 6 with `manual=True`. The sine ranges stopped at π/2 and π/3 respectively. |

### Other symptoms of the same loss of intervals

- **#20755** concerns expectations. With `U = stats.Uniform('U', -1, 1)`, I ran `stats.E(Abs(cos(U)))` and `stats.E(Abs(1/cos(U)))`. Both gave 0. Here `Piecewise._eval_integral` called `_intervals` while building an inner primitive (piecewise.py, 451), losing the negative half before the outer evaluation. Supplying [−π/2, π/2] for the positive cosine branch gave `sin(1)` and `log((1 + sin(1))/(1 - sin(1)))/2` respectively, the integrals of cosine and secant on [0, 1] by symmetry.
- **#26068** shows a complex contribution in a sum of unevaluated integrals. For `sqrt(Abs(cos(2*x)))` on [0, 2π], the cosine ranges stopped at π. I got a term integrating `sqrt(-cos(2*x))` over all of [π, 2π], imaginary near both ends. With repeated ranges, that term covered only [5π/4, 7π/4] in the second period. The mistake is already visible before numerical evaluation.
- **#31275 V83** concerns the expected value in `test__intervals` (sympy/functions/elementary/tests/test_piecewise.py, 1197–1199). I reproduced its exact two tuples for the unconstrained symbol above. Integrating the explicit indicator of `sin(x) >= 0` from 0 to 4π gave π → 2π. Integrating the displayed piecewise cosine itself from 2π to 5π/2 gave 1 → −1. These tests reach the same condition replacement without any absolute value rewrite.

The following issues expose the same domain truncation as incomplete sets. They have different callers from integration. I traced each to the assignment at inequalities.py:581. In `sympy/solvers/solveset.py`, `_solveset` (1328–1335) returns the result of `solve_univariate_inequality` for a relational. Like the integrator, it takes the one-period answer as covering a larger domain. These links concern that shared loss of solutions, independently of how a caller represents the answer.

- **#18346 and #27573** both use `solveset(sin(x) > 0, x, S.Reals)`. I got (0, π), excluding 5π/2.
- **#10140 and #13290** use `cos(x) < 0` and `cos(x) < S.Half` respectively. Running `solveset` over the reals gave (π/2, 3π/2) and (π/3, 5π/3). Both omit −π.
- **#19997** gave [0, π/4) ∪ (5π/4, 2π) for `sin(x) < cos(x)` over the reals. It omits −π/2. In all these traces the domain became [0, 2π).
- **#31286 I3** passes a finite domain. Lines 518–523 of `solve_univariate_inequality` first recurse over the reals and then intersect the truncated result with that domain. With `relational=False`, I got the empty set for positive sine on [2π, 3π] and negative cosine on [−π, 0], and only (0, π) for positive sine on [0, 4π]. The first also gave the empty set via `solveset`. This is the same missing period followed by an extra intersection.

### Candidates excluded

- **#14052** reported the default changing from `cos(x)` to `-cos(x)`. The directly inspected tuples retain `cos(x)` today and its [0, 2π] example gives 4. That historical failure concerned the expression stored for the default.
- **#15457**, mentioned in #15402, uses the nonperiodic condition from `exp(Abs(x - 2))`. Substituting 1 and 3 into the symbolic-bounds result and using those bounds directly both gave `2*E - 2`. **#14858** reports trouble evaluating a multiple integral whose sine angle runs only from 0 to π. **#15730**, **#19738** and **#20117** concern indefinite integrals involving square roots. I found no reported wrong assignment of a repeated interval in those examples.
- **#16046** still gave 0 for the exponential integral even with `Piecewise._intervals` set to raise if called. Comment 588385680 uses the input of #18384 but reports an unevaluated integral, with no evidence that a truncated partition produced that result.
- **#20449** uses a floating-point `Max` with a sign test of period 2π on [0, 2π]. The run with the coefficients evaluated numerically hit my 52-second limit. There is no missing later period within those bounds, and I did not establish why the reporter obtained zero.
- **#20872** repeats the tangent exception in #20755. I traced it to substituting a pole into the condition in `Piecewise._eval_integral` (496), raising an invalid comparison with `zoo`. I excluded the other examples of #20755 from the link too. I established the lost negative half for the two cosine expectations only.
- **#27234** and the shifted cosine in **#23223** (comment 1062997410) have symbolic shifts. I saw `_intervals` return `(False, False)` and the integrals stay unevaluated. The sine-squared example in **#25052** (comment 1540886537, **#25123**) concerns Meijer G evaluation and has no periodic branch condition.
- **#9642** and **#9721** reported spurious unbounded ranges for tangent or cosine. The current inequality solver returned bounded first-period sets, including (0, π/2) for positive tangent. **#10047** concerned an always-true inequality, and I got `Reals` for `sin(x) < 2`. **#10033** concerns endpoint strictness and a wrong range within one period. I got an open interval for `sin(x) > 0.709`. Its question about extending the solver's documented range does not show a caller using that range as exhaustive. **#14566** discusses set representation. I did not attribute these reports to the integration failure.

### Limits of the investigation

I traced the cause on master only. The interval substitutions were finite experiments covering the tested bounds. I did not test arbitrary symbolic frequencies, complex or infinite bounds, or other integration algorithms systematically. I searched the local SymPy issue text, without checking attachments, external links, pull request history, discussions or the mpmath tracker. I did not run the full SymPy suite or investigate unrelated items in multi-example reports.
