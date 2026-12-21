SymPy treats one period of a trigonometric inequality as a complete branch condition. Separately, polar power simplification in `hyperexpand` loses the sign information in a square root.

I ran all 20 checks at `3de2294ddce790c550e4439ec7a61b4a0c094bfd`. Six failures involve the inequality and two involve the Meijer G expansion. The experiments below used temporary instrumentation in separate Python processes.

## One period used outside its range

This accounts for all four failing **absolute cosine** checks, **Piecewise: negative quarter period** and **cosine inequality: negative x has a solution**.

### Where the negative interval goes

In `sympy/solvers/inequalities.py`, `solve_univariate_inequality` documents its restriction to one period (lines 482–484). For these inputs it computes the period of the expression in the inequality, restricts the domain **before** finding the zeros, then converts the solution set to a condition on the original symbol (lines 555, 579–582, 591 and 746).

```python
period = periodicity(e, gen)
...
if sup - inf is S.Infinity:
    domain = Interval(0, period, False, True).intersect(_domain)
    _domain = domain
...
solns = solvify(e, gen, domain)
...
return rv if not relational else rv.as_relational(_gen)
```

For `n = Symbol('n', negative=True)`, I called the solver with `relational=False`. For `cos(n) > 0` I got `[0, pi/2) U (3*pi/2, 2*pi)`. For the integral's `>= 0` I got `[0, pi/2] U [3*pi/2, 2*pi)`. Both are correct within the chosen period. Both sets gave `False` under `.as_relational(n)`, while passing a general real symbol gave two nonempty alternatives. In `sympy/sets/sets.py`, `Interval.as_relational` (1283–1287) constructs the lower bound directly.

```python
if self.left_open:
    left = self.start < x
else:
    left = self.start <= x
return And(left, right)
```

Each lower bound contradicts negativity. There is no remaining representative to translate, even though `cos(-pi/3) = 1/2`. In a separate run I added copies of the computed set shifted by `-2*pi` and `2*pi` just before line 746. The strict result then included `-pi/3`, and the original integral changed from -1 to 1.

### How that changes the integral

In `sympy/integrals/integrals.py`, `Integral.doit` selects a dummy from the limits (749–761), rewrites the absolute value (794–801), and evaluates the piecewise part of the primitive (955). `Integral._eval_integral` integrates the branches separately (1183–1185).

```python
elif all(i.is_nonpositive for i in l) and not x.is_nonpositive:
    d = Dummy(negative=True)
...
function = (function.xreplace({xab[0]: xr})
    .rewrite(Piecewise).xreplace({xr: xab[0]}))
...
evalued_pw = piecewise_fold(Add(*piecewises))._eval_interval(x, a, b)
```

I traced the primitive to `Piecewise((sin(x), cos(x) >= 0), (-sin(x), True))`, with the corresponding dummy in place of x. Both branch derivatives are correct. In `sympy/functions/elementary/piecewise.py`, `Piecewise._intervals` (664–670, 692–714, 797–801) gets its condition via `_solve_inequality`. The nonpolynomial fallback in `sympy/solvers/inequalities.py` (896–901) is `rv = solve_univariate_inequality(ie, s)`. No integration bounds are passed. The following lines in `_intervals` make the replacement global.

```python
rv = _solve_inequality(r, sym)
...
args = [i.xreplace(reps) for i in self.args]
...
if cond is S.false:
    continue
...
int_expr.append(
    (S.NegativeInfinity, S.Infinity, default, idefault))
```

`Piecewise._eval_interval` (595–635) clips those intervals to the requested range. The default takes every unassigned segment. The sum uses the primitive selected for each segment.

```python
ok, abei = self._intervals(x)
...
done[j: j + 1] = _clip(p, (a, b), k)
...
k = abei[i][-2]._eval_interval(x, a, b)
...
sum += k
```

I recorded `abei` and the selected segments in `done`. Then I supplied the same primitives with the first branch on the translates of `[-pi/2, pi/2]` meeting the test interval, leaving clipping and summation unchanged.

| Input | Primitive actually selected | Master | With those intervals |
|---|---|---|---|
| Absolute cosine on `[-pi/2, 0]` | Only the default survived, `-sin(x)` | -1 | 1 |
| `[-pi/3, -pi/6]` | Same, even away from zeros | `(1-sqrt(3))/2` | `(sqrt(3)-1)/2` |
| `[-pi/2, pi/2]` | `-sin(x)` left of zero, `sin(x)` right | 0 | 2 |
| `[2*pi, 5*pi/2]` | `-sin(x)` beyond the last returned interval | -1 | 1 |
| Direct `_eval_interval` on `[-pi/2, 0]` | First branch had no positive-length overlap, leaving `-sin(x)` | -1 | 1 |

The direct call uses an unrestricted symbol. The negative dummy explains the literal `False` in the first two integrals, but the one-period restriction suffices even without that assumption. The reflected interval lies in the first positive piece. On `[0, 2*pi]` the trace showed three pieces with increments 1, 2 and 1. Direct endpoint subtraction gives zero there because this branchwise primitive jumps at the switches.

## The square root in the Meijer G expansion

The two **hyperexpand: real symbol** failures are at -1 and -2. The G argument is `y**(-2)`, so each pair of opposite nonzero real inputs must agree. At magnitudes 1 and 2, direct 40-digit mpmath evaluation gave approximately 0.615363030534 and 2.683738418847. Master gives their negatives for negative substitutions into the expansion for real y.

In `sympy/simplify/hyperexpand.py`, `_meijergexpand` constructs the reciprocal-argument Slater expansion (2376–2380). I wrapped the module's `powdenest` and recorded its input and output at each call. The sign is already lost inside `_hyperexpand` (1973, 2057–2059).

```python
z = polarify(z, subs=False)
...
r = carryout_plan(formula, ops) + p
return powdenest(r, polar=True).replace(hyper, hyperexpand_special)
```

For real y, the input to line 2059 contained `sqrt(y**(2*exp_polar(0)))` in both the linear term and the argument of `sinh`. Projecting that input with `unpolarify(r)` gave `3*Abs(y)/2 - 3*sin(2*Abs(y))/4`. The actual call gave `3*y/2 - 3*sin(2*y)/4`. Line 2380 received this already odd expression multiplied by `4/(3*sqrt(pi))`. Bypassing only that last call left both failures intact.

The distinction is the treatment of ordinary free symbols. In `sympy/simplify/powsimp.py`, `powdenest` (528–529, 623–625) uses the logarithm's Riemann surface in polar mode.

```python
if polar:
    eq, rep = polarify(eq)
    return unpolarify(powdenest(unpolarify(eq, exponents_only=True)), rep)
```

This call to `polarify` uses its default substitution in `sympy/functions/elementary/complexes.py` (1468–1473).

```python
reps = {s: Dummy(s.name, polar=True) for s in eq.free_symbols}
eq = eq.subs(reps)
```

During substitution, `Pow._eval_power` in `sympy/core/power.py` (273–274, 346–347) permits the nested powers to combine without a branch factor.

```python
elif b.is_polar:  # e.g. exp_polar, besselj, var('p', polar=True)...
    s = 1
...
if s is not None:
    return s*Pow(b, e*expt)
```

I inspected the intermediate values. The root had already become `_y**exp_polar(0)` after `polarify`, then `_y` after the exponents were projected. Restoring y cannot recover the absolute value. With a negative symbol x, the input to line 2059 already had the sign for `sqrt(x**2) = -x` and no nested root. That expansion is correct on its domain.

In a controlled run I omitted only the free-symbol substitution inside `polarify` for the call from line 2059. The final result was `(2*Abs(y) - sin(2*Abs(y)))/sqrt(pi)`, agreeing at -1, -2 and 1. The same experiment confined to line 2380 left the odd result. This isolates the use of polar denesting on an ordinary symbol. The four sine-squared checks pass on master, including forced Meijer G integration. They are separate from directly expanding the G in the comment.

## Related issues

I searched the offline SymPy issue titles, bodies and comments for the cited numbers, absolute trigonometric integrands, periodic inequalities, `_intervals`, `solveset`, `hyperexpand`, polar powers and wrong signs in Meijer G integrals. I followed cross-references and inspected individual examples in larger reports. The comparisons below use master.

### Duplicates

For each integral below I recorded the branch intervals and repeated the calculation with the missing sign intervals supplied to `_intervals`. These are the same definite-integral bug. The default covers parts of other periods where the first branch applies. Each arrow shows the observed change.

| Issue | Calculation and evidence |
|---|---|
| #27379 | The exact opening integral and its `sqrt(cos(x)**2)` spelling both gave -1 → 1. |
| #25066 | Absolute cosine on `[-1,0]` gave `-sin(1)` → `sin(1)` and absolute sine on `[-2*pi,0]` gave 0 → 4. A collaborator also closed it as a duplicate of #25052. |
| #23223 | Absolute cosine across zero gave 0 → 2. Absolute sine from 0 to `3*pi` and `4*pi` gave 2 → 6 and 4 → 8. The sine-cosine product in the last example gave 1 → 2. |
| #15402, #17791 | For absolute sine only the first positive half-wave was selected. At `7*pi` I got 2 → 14. At `4 + 2*pi` I got `3 + cos(4)` → `7 + cos(4)`. The extra full turn adds 4, twice the increment proposed in #17791. |
| #18384, #29072 | For `Abs(sin(x)*cos(x))` the sign period is pi. On `[pi,2*pi]` I got 0 → 1, on its first half -1/2 → 1/2, and on `[0,2*pi]` 1 → 2. |
| #21387 | `sin(x)*Abs(cos(x))` on `[-pi,pi]` gave 1 → 0. The missing cosine interval left of zero broke odd symmetry. |
| #28400, #30319 item 1 | On `[0,2*pi]`, absolute sine at frequencies 2 and 3 gave 2 → 4 and 4/3 → 4. Absolute cosine at frequency 2 gave 2 → 4. Absolute sine at frequency 2 up to `3*pi/2` gave 1 → 3, and at frequency 3 up to `3*pi` gave 2/3 → 6, including with `manual=True`. |

**#25123** repeats the exact G parameters and assumptions from the comments. I reproduced both symbolic forms and the negative substitution discrepancy above. The real-symbol expansion is the faulty one. This is a duplicate of that part of #25052.

### Other effects of the one-period restriction

These share the interval loss but concern other operations or symptoms.

- **#10006 and #23223, indefinite integrals.** `Piecewise._eval_integral` calls `self._intervals(x)` at line 451. I differentiated the returned primitives of absolute sine and cosine. With the missing intervals supplied, the derivative at `5*pi/2` changed from -1 to 1 for sine, and at `-pi/3` from -1/2 to 1/2 for cosine.
- **#20755.** For a uniform variable on `[-1,1]`, I traced the same truncated cosine intervals in the density-weighted integrands. Supplying the missing interval changed the expectations of absolute cosine and its reciprocal from zero to 0.841471 and 1.226191. I exclude the separate pole exceptions and inverse cotangent example.
- **#26068.** For `sqrt(Abs(cos(2*x)))`, the default gave `sqrt(-cos(2*x))` throughout `[pi,2*pi]`. Supplying the sign intervals changed the numerical value of the resulting sum of integrals from `3.59 + 1.2*I` to 4.793.
- **#31275 V83.** I reproduced the test's single `[0,pi]` first branch for `sin(x) >= 0`. The explicit piecewise integral on `[2*pi,5*pi/2]` changed from 1 to -1, and the indicator integral on `[0,4*pi]` from pi to twice pi.

For the solver reports I logged the set at line 746 and repeated the adjacent-period experiment. In `sympy/solvers/solveset.py`, `_solveset` (1328–1335) calls `solve_univariate_inequality` with `relational=False` and returns that set. Each real-domain result below contained only the first period. Adding the two adjacent copies restored the indicated missing witness. These reports concern completeness of solution sets, a broader problem than evaluating a definite integral.

| Issue | Inequality passed to solveset | Missing witness |
|---|---|---|
| #10033, comment 362829395 | `sin(x) <= 0` | `-pi/2` |
| #10140 | `cos(x) < 0` | `-pi` |
| #13290, first example | `cos(x) < 1/2` | `-pi` |
| #18346, #27573 | `sin(x) > 0` | `5*pi/2` |
| #19997 | `sin(x) < cos(x)` | `-pi/2` |
| #20745, comment 758130795 | `cos(x) > 0` | `-pi/3` |

**#31286 I3** has an explicit finite domain. Lines 518–523 of `solve_univariate_inequality` intersect the recursive real-domain answer with that domain. For positive sine on `[2*pi,3*pi]` both APIs gave the empty set, then `(2*pi,3*pi)` with adjacent copies. The same experiment restored the second positive interval on `[0,4*pi]` and the negative-cosine interval `[-pi,-pi/2)` on `[-pi,0]`.

### Other effects of polar denesting

These reports concern derivatives of algebraic antiderivatives. I observed the same polar substitution combining nested powers of ordinary variables. There is an additional caller in `sympy/integrals/meijerint.py`, `_meijerint_indefinite_1` (1736–1740).

```python
r = hyperexpand(r.subs(t, a*x**b), place=place)
...
res += powdenest(fac_*r, polar=True)
```

I computed `F.diff(x) - f` for each returned primitive F. For the following cases, suppressing the free-symbol substitution only at the line 1740 call reduced each residual to zero within numerical precision. I saw `sqrt(x**2)` become x, or the corresponding scaled expression lose its sign, inside inverse trigonometric or hyperbolic functions.

| Issue | Input and evaluation point | Original residual |
|---|---|---|
| #23566, forced Meijer G | `1/sqrt(x**2-1)` at -2 | -1.15470 |
| #30231 | `sqrt(x**2-9)/x` at -4 | -1.70084 |
| #30234, forced Meijer G | `1/(1+sqrt(1-x**2))` at `-2+I/10` | `-0.0765132 + 1.14897*I` |
| #30236, opening example | `x**2/sqrt(a**2-x**2)` at x = -3, a = 2 | `1.78885*I` |
| #31275 V119 | `x**2*sqrt(5-x**2)` at -3 | `3.125*I` |
| #30430 shifted radical, #31275 V122 | `1/sqrt((x-I)**2-1)` at -2, forced and default | `-0.804496 + 0.497206*I` |

For **#30236**'s second example, `1/(x*sqrt(x**2-a**2))` at x = -3 and positive a set to 2 gave a residual of 0.298142. **#30319 item 5** gave 0.0834058, 1.95959 and -48.9898 at -5 for its three integrands in order. The last call alone did not account for these. At line 2059 I traced reciprocal square roots and a power `(x**2)**(3/2)` losing their branch information in the expansion itself. Omitting the substitution at 2059, 2379, 2380 and 1740 together gave zero residuals for all four, with evaluated primitives. These are shared causes because the callers and the required domains differ from the standalone G example.

### Candidates excluded and limits

- #14052 concerned replacement of the default itself. I got the correct default `cos(x)` and 4 on the first full period, also the interval mentioned in #6227. #13207 returned the correct period pi. #20449's rounded Max example gave 1.767546394 on its first period. #20370 gave zero but its primitive branches on the parameter and contains logarithms of expressions in `tan(x/2)`, with no periodic inequality in x.
- #14858 left a multiple integral unevaluated. #27234 and the symbolic phase example in #23223 left unevaluated piecewise integrals. #21858 raised `NotImplementedError` for periodic `as_set`. #24127 concerns differentiation and limits at a nonperiodic switch. #16046 reports a complex exponential integral, and its product comment describes an unevaluated integral.
- #9642 and #9721 reported unbounded intervals containing invalid points. I got bounded first-period answers, accepted in the closing discussion of #9721. #10047 returned all reals. #14566 discusses representation of unions. I found no evidence tying #10033's floating endpoint or #13290's Boolean conversion to the lost periods.
- #26566, #25786 and #25949 now gave the correct signs for the shifted sine square, Gaussian and shifted cosh. I did not infer a present failure from their historical connection to Meijer G integration. #22126's derivative agreed at I. #4492 originally reported an unevaluated integral.
- #23494, #30404, #30685 and #31365 still failed with the polar symbol substitution suppressed at all four calls. In #30430 the derivative of the primitive of `erf(x**3)` still disagreed at I. For the line charge and nested radical, the factor `1/polar_lift(a)**3` was already present before the final call. I could not attribute those parameter signs, the shifted power or the forced integral of `x*sqrt(Abs(x))` to the same loss of a square root.
- #26525's parameter specialization and #31283 H2's lower gamma example did not show the nested-root loss in the trace. #31287 G5 concerns lifting a coefficient before expansion. #31017 W12 concerns the choice of a value at a discontinuity. #31699 restricts an auxiliary variable when solving an equation.
- I did not search private links, attachments, external sites, discussions or the mpmath tracker. I did not rerun every historical version, reconstruct all old failure paths, test arbitrary symbolic frequencies or classify complex branches globally. The finite interval and polar experiments establish effects at the stated inputs only. I did not run the full SymPy suite.
