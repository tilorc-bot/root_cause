SymPy loses the repeated sign intervals in example 1, inverts Mellin transform terms on incompatible contours in 2, and misses jumps inside arctangents in 3 and 4. In 5 it simplifies fractional powers of squares as though the sign were known. In 6 it combines mutually exclusive conditions and separately uses a reciprocal logarithm on the wrong branch.

I traced the calls on master at `3de2294ddce7`, using Python call/return tracing and temporary wrappers in separate processes. The experiments below changed intermediate values in memory and kept the rest of the calculation intact. Line numbers refer to that revision. I write `x` for the integration dummy as well as for the original symbol.

## 1. A one-period inequality becomes a global branch condition

This accounts for the five failures with `n=2,3,4` over `n*pi`, three periods at `n=3`, and the manual call at `n=3`.

For finite real endpoints, `Integral.doit` in `sympy/integrals/integrals.py` (794–801) rewrites the absolute value using a real dummy. The relevant lines there and in `Integral._eval_integral` (1185) are

```python
function = (function.xreplace({xab[0]: xr})
    .rewrite(Piecewise).xreplace({xr: xab[0]}))
# ...
return f.piecewise_integrate(x, **eval_kwargs)
```

For both default and manual integration at `n=3` I saw the correct branch primitives
`Piecewise((-cos(3*x)/3, sin(3*x) >= 0), (cos(3*x)/3, True))`.
The error occurs when assigning their intervals. In `sympy/functions/elementary/piecewise.py`, `Piecewise._eval_interval` (595, 603–617, 629) gets intervals from `_intervals`, clips them against the bounds in order, and sums endpoint differences. The nested `_solve_relational` (668) asks for the inequality without the integration bounds.

```python
rv = _solve_inequality(r, sym)
# ... in _eval_interval
ok, abei = self._intervals(x)
# ...
done[j: j + 1] = _clip(p, (a, b), k)
# ...
k = abei[i][-2]._eval_interval(x, a, b)
```

In `sympy/solvers/inequalities.py`, `_solve_inequality` (901) calls `solve_univariate_inequality(ie, s)`. Its documented periodic restriction (483–484) is implemented at 555–582.

```python
period = periodicity(e, gen)
# ...
if sup - inf is S.Infinity:
    domain = Interval(0, period, False, True).intersect(_domain)
    _domain = domain
```

For n = 3 the solver used `[0, 2*pi/3)` and returned `x <= pi/3` for the positive dummy. No later step repeats that solution. I recorded `done = [(0, pi/3, 0), (pi/3, 3*pi, 1)]`. The contributions were `2/3` and zero. The first two lobes are assigned correctly, then the second sign extends indefinitely. This explains the passing one- and two-period checks. Over `n*pi` the result is `(3 + (-1)**(n**2))/n`, compared with `2*n` from all the lobes. In particular, the result for even n counts two periods of the absolute value.

I replaced just the returned interval list with alternating records on `[k*pi/n, (k+1)*pi/n]` for `0 <= k < n**2`, reusing the two computed primitives. The same evaluator returned 4, 6 and 8, and 6 for the manual call.

## 2. A constant enters the integrand during Mellin inversion

Both `meijerint_definite` failures have error `-4*b` for upper endpoint `b`. With SymPy debugging enabled I saw `_guess_expansion` and `_meijerint_definite_3` in `sympy/integrals/meijerint.py` (1935–1939, 1991–1999) expand the bounded integral into two terms, each multiplied by the cutoff `Heaviside(b-x)`. The trigonometric part is `4*cos(x) - 8*sin(x)**2*cos(x)`. The first term works. For the second, `_rewrite_single` (1572–1575) uses a recursive Mellin transform.

```python
F, strip, _ = mellin_transform(f, x, s, integrator=my_integrator,
                               simplify=False, needeval=True)
g = my_imt(F, s, x, strip)
```

I called `_rewrite_single` with positive x and expanded the returned G functions individually with their coefficients. For `sin(x)**2` I got `(1-cos(2*x))/2`. For `sin(x)**2*cos(x)` I got

```text
cos(x)/2  +  (1-cos(x))/4  +  (1-cos(3*x))/4
```

This exceeds `(cos(x)-cos(3*x))/4` by exactly 1/2, already before integration against the cutoff. The multiplier −8 accounts for both the extra −2π and the extra −π. The `sin(2*x)` control expands to just `2*cos(x)`.

The decisive split is in `sympy/integrals/transforms.py`, `_inverse_mellin_transform` (767–779).

```python
for g in [factor(F), expand_mul(F), expand(F)]:
    if g.is_Add:
        # do all terms separately
        ress = [_inverse_mellin_transform(G, s, x, strip, as_meijerg,
                                          noconds=False)
                for G in g.args]
```

The strip `(-2, 1)` belongs to the sum, which comes from `sin(x)**2*cos(x) = (cos(x)-cos(3*x))/4`. I captured the expanded terms and evaluated `limit(s*term, s, 0)`. Their residues are 1/2, −1/4 and −1/4. They cancel only in the sum. The term with residue 1/2 contains `gamma(s/2)`, the others `gamma(-s/2)*gamma(1+s/2)/gamma(1-s/2)`. These factors put the pole at zero on opposite sides of the respective G contours. In `_rewrite_gamma`, nested `left` (538–549) and the numerator gamma test (680–687) read

```python
if (c >= b_) == True:
    return False
if (c <= a_) == True:
    return True
if is_numer:
    return None
# ...
if (a > 0 and (left(-b/a, is_numer) == False)) or \
   (a < 0 and (left(-b/a, is_numer) == True)):
    raise NotImplementedError(
        'Gammas partially over the strip.')
```

I recorded three `None` returns at `c=0` inside the rescaled strip `(-1, 1/2)`. Neither comparison rejects them. Thus the cosine term is inverted to the right of zero and the two subtractions to its left, picking up the constants. As a control I intercepted this transform, applied `gammasimp` to each summand and inverted all three on the common substrip `(0, 1)`. Their expansion became `cos(x)/4 - cos(3*x)/4`. The full calls then gave `(4/3, True)` and `(4*sqrt(2)/3, True)`.

## 3 and 4. The interval evaluator cannot see a denominator inside atan

This covers the cubic and linear whole-line integrals and all three checks crossing the jump in example 4, including `manual=True`. I used `PYTHONHASHSEED=6` for the whole-line calls. In `sympy/integrals/integrals.py`, `Integral.doit` first calls `_add_atan_floor_terms` (889), then for these expressions executes line 954.

```python
evalued = Add(*others)._eval_interval(x, a, b)
```

The floor correction left the primitives unchanged. The helper returns early for a symbol without a real assumption (98–99), as in 3. Even for real x, `_atan_floor_correction` (122–127) looks for `atan_arg.atoms(tan, cot)` and returns `None` without such terms, as observed in 4. The remaining jump detection is in `Expr._eval_interval`, `sympy/core/expr.py` (1038–1060).

```python
value = B - A
# ...
singularities = solveset(self.cancel().as_numer_denom()[1], x,
    domain=domain)
for logterm in self.atoms(log):
    singularities = singularities | solveset(logterm.args[0], x,
        domain=domain)
# ... for each interior s, with increasing endpoints
value += -limit(self, x, s, "+") + limit(self, x, s, "-")
```

* **Example 3.** I traced `heurisch_wrapper` returning `-atan(cos(x)/p)` for both `p=x**3-4*x` and `p=x`. Away from the roots its derivative is the integrand. Both endpoint values are zero. The denominator queried by the evaluator is 1, so it finds no points. At each simple root r, the left limit minus the right limit is `pi*sign(cos(r)/p'(r))`. This is −π at each of −2, 0 and 2 for the cubic, and +π at 0 for the linear case.
* **Example 4.** The default primitive was algebraically `x*atan((3*x-x**3)/(1-3*x**2)) - 3*log(x**2+1)/2`. The manual version has `log(2*x**2+2)` instead. The evaluator queried 2 and the positive log argument in each case. Both solution sets were empty. At `a=1/sqrt(3)` the angle goes from π/2 to −π/2, so the omitted contribution is `pi*a` for either upper bound. When a is an endpoint the one-sided endpoint limits already account for it, explaining the two passing split checks.

I wrapped `solveset` only for these interval evaluations and unioned the indicated finite points into its empty result. Without changing the primitives or calculating the corrections in the wrapper, I got −3π and π in 3 and an increase of π/√3 in 4 for both methods and both upper bounds.

## 5. Polar simplification loses the sign in all three negative-point checks

The default primitives came from `_meijerint_indefinite_1` in `sympy/integrals/meijerint.py` (1736–1740).

```python
r = hyperexpand(r.subs(t, a*x**b), place=place)
# ...
res += powdenest(fac_*r, polar=True)
```

There is already a polar simplification **inside** the expansion. In `sympy/simplify/hyperexpand.py`, `_meijergexpand` builds expansions in the argument and its reciprocal via `do_slater` (2369–2380). In each of these three calls I saw it select the reciprocal expansion, `slater2` (2433–2439). The single-pole calculation in `do_slater` (2301–2304) uses a power prefactor and calls `_hyperexpand`, which ends at 2059 with

```python
return powdenest(r, polar=True).replace(hyper, hyperexpand_special)
```

In `sympy/simplify/powsimp.py`, `powdenest` (623–625) explicitly works on the logarithm's Riemann surface in this mode.

```python
if polar:
    eq, rep = polarify(eq)
    return unpolarify(powdenest(unpolarify(eq, exponents_only=True)), rep)
```

A square of a lifted x carries its winding. An ordinary positive real square inside a principal square root has lost that information. The result uses the former power law on both real rays, with only a magnitude test to select the branch. For ordinary x I confirmed that `powdenest(..., polar=True)` takes `sqrt(x**(-2))` to `1/x` and `(x**2)**(-3/2)` to `x**(-3)`. Their real values are `1/Abs(x)` and `1/Abs(x)**3`.

I logged the input and output of the polar calls. Omitting constants and writing the exponents after projection, the selected expansions behaved as follows.

| Integrand | Power factor after the inner call | Returned primitive on the tested outer intervals |
|---|---|---|
| `1/(x*sqrt(x**2-2))` | `sqrt(x**(-2))` became `1/x` | `-asin(sqrt(2)/x)/sqrt(2)` |
| `sqrt(x**2-1)/x` | `1/sqrt(x**(-2))` became `x` | `x*sqrt(1-1/x**2) + asin(1/x)` |
| `x**2*cos(acsc(x))` | `(x**2)**(-3/2)` became `1/x**3` | `(x**2-1)**(3/2)/3` |

In the first two, the outer call also turns the square root in the inverse sine into a reciprocal of x. In the third, the `1/x**3` already cancels the integrator's `x**3` prefactor. Differentiation gives even functions in the first two rows, although the integrands are odd. In the third row the derivative is `x*sqrt(x**2-1)` while the integrand is `Abs(x)*sqrt(x**2-1)`.

For an independent test I hid the square from these polar calls using a fresh symbol u. I represented `x**(2*exp_polar(0))` by u and `x**(2*exp_polar(I*pi))` by `1/u`, also masking ordinary squares, and restored `u = x**2` after the outer call. I cleared caches between runs. The exact ratios `F'/f` at `(-333/64, 333/64)` changed from `(-1, 1)` to `(1, 1)` for each input. Masking only at line 1740 left all three failures at −3. This distinguishes the earlier loss inside expansion from the later simplification. Masking can also change which expansion is shorter. The manual controls do not take this path.

## 6. Two independent effects of the logarithm representation

In `sympy/integrals/meijerint.py`, `_create_lookup_table` (177–194) represents a logarithm by adding the G functions for opposite sides of the unit threshold.

```python
def make_log3(subs):
    return make_log1(subs) + make_log2(subs)
addi(log(t)**n, make_log3, True)
```

**First branch reachability.** I captured the two expanded terms just before `_meijerint_indefinite_1` line 1768. Each has guards A = `Abs(x) < 1`, B = `1/Abs(x) < 1`, then a fallback. The sum of weighted terms is folded with `piecewise_fold(res, evaluate=None)`. In `sympy/functions/elementary/piecewise.py`, `piecewise_fold` (1161–1171) computes a Cartesian product.

```python
for ec in product(*[
        (i.args if isinstance(i, Piecewise) else
         [(i, true)]) for i in folded]):
    exprs, conds = zip(*ec)
    new_args.append((expr.func(*exprs), And(*conds)))

if evaluate is None:
    # don't return duplicate conditions, otherwise don't evaluate
    new_args = list(reversed([(e, c) for c, e in {
        c: e for e, c in reversed(new_args)}.items()]))
```

The mixed pairs generate the same conjunction A & B twice. Keeping the first expression for each guard but ordering by last occurrence puts that conjunction first. No inequality reasoning eliminates it. I observed the first value `-gamma(5/4)**2/gamma(9/4)**2`. In `meijerint.py` the nested `_clean` drops the constant via `return Add._from_args(res.as_coeff_add(x)[1])` (1766), giving zero. Line 1774 retains it with `res = Piecewise(*newargs, evaluate=False)`. Folding two weighted three-case expressions with the same guards and simple integer coefficients also produced A & B first.

**Derivative at −16, explicit and inferred variable.** Expanding the two G functions from `_rewrite_single(log(x), x)` directly, including their signs, gave `log(x)` inside the unit circle and `-log(1/x)` outside. This failure is present even before integrating the weighted terms. In `sympy/simplify/hyperexpand.py`, `_meijergexpand` (2376–2382, 2446) uses

```python
slater2 = powdenest(slater2.subs(t, 1/z0), polar=True)
if not isinstance(cond2, bool):
    cond2 = cond2.subs(t, 1/z)
# ...
r = Piecewise((slater1, cond1), (slater2, cond2), (func0(z0), True))
```

For the second integrated G function I traced `do_slater` returning a term `-4*log(t)/5 - 16/25` plus a power term that cancels in the sum. Substitution gives `-4*log(1/x)/5 - 16/25`, multiplied by `x**(5/4)`. The guard checks only the radius. For negative real x, the principal arguments of x and its reciprocal are **both** π. Thus the real-axis derivative differs from the input by `-2*pi*I*x**(1/4)` for x below −1. The positive points and −1/16 work. Removing just the first folded case in memory left the exact error `-4*(-1)**(3/4)*pi` at −16 unchanged.

## Related issues

I searched open and closed SymPy issue titles, labels, descriptions and comments in the local copy for the integrands, absolute values of trig functions, periodic inequalities, arctangent and error-function jumps, interval evaluation, Mellin strips, power denesting, radical primitives, reciprocal logs and cross-references. The comparisons below use master. A shared module alone was insufficient.

### Periodic branches

I ran the following definite integrals with a wrapper logging `Piecewise._intervals`. The first seven rows are duplicates of example 1. They ask for the area of an absolute trigonometric expression and use the same single-period solution beyond its domain. On wholly negative intervals the negative dummy can make the entire principal-period solution false.

| Issues | Input and output | Interval evidence |
|---|---|---|
| #28400 | `Abs(sin(2*x))` on `[0,2*pi]` gave 2 | Exact reported example, only one break at π/2. |
| #15402, #17791 | `Abs(sin(x))` up to `7*pi` and `4+2*pi` gave 2 and `3+cos(4)` | Only a break at π. Adding 2π to 4 adds 4 to the true integral. |
| #18384, #29072 | `Abs(sin(x)*cos(x))` on `[pi,2*pi]` and `[0,2*pi]` gave 0 and 1 | Positive branch ended at π/2. This is `Abs(sin(2*x))/2`. |
| #23223 | `Abs(cos(x))` on `[-pi/2,pi/2]` gave 0 | Positive intervals started at 0 and 3π/2, missing the negative half. |
| #21387 | `sin(x)*Abs(cos(x))` on `[-pi,pi]` gave 1 | Same cosine intervals, destroying odd cancellation. |
| #25052, #27379 | `Abs(cos(x))` and `sqrt(cos(x)**2)` on `[-pi/2,0]` gave −1 | Only the default primitive `-sin(x)` remained. |
| #25066 | Absolute cosine on `[-1,0]` gave `-sin(1)`, absolute sine on `[-2*pi,0]` gave 0 | Only the default branch survived in each. |

Three other reports share the interval error with a different symptom or a wider computation.

* **#20755.** For U uniform on `[-1,1]`, I ran `stats.E` on `Abs(cos(U))` and `Abs(1/cos(U))`. Both gave zero. The same cosine intervals occurred while integrating the density, assigning the negative of the positive integrand on the left. I exclude the separate tangent and secant exceptions.
* **#26068.** Integrating `sqrt(Abs(cos(2*x)))` from 0 to 2π gave a sum of integrals with `sqrt(-cos(2*x))` over the entire last interval `[pi,2*pi]`. The positive records ended at π/4 and π. Here the failure produces a complex integrand in an unevaluated piece.
* **#27050.** I ran the transformed integral of `sqrt(cos(x)**2)*cos(x)/(1+sin(x)**2)` over `[-pi/2,pi/2]`. It gave zero with the first cosine record starting at 0. The extra factor and the radical from substitution obscure the same false cancellation.

### Transform and interval evaluation

* **#24821** shares example 2's cause. I ran the intermediate `meijerint_indefinite(sin(x)**2*cos(x)/x**6, x)` identified in its comments. Multiplying the derivative error by `x**6` gave exactly 1/2. It used the same three residues, and the common-contour experiment above reduced that error to zero. The report concerns an improper integral of a cube with several other terms.
* **#31287, G2** also shares the cause. For positive y I ran `_rewrite_single(1/((y+1)*(y+2)), y)` and expanded its terms. At 1 their sum was −5/6 instead of 1/6. The same `left` check returned `None` twice at 1 inside `(0,2)`. Here the uncancelled contribution is `-1/y` for a rational input.
* **#31760** shares the cause of 3 and 4. For `exp(-1/x**2)/x**2` over `[-1,1]` I observed a denominator of 2 and an empty candidate set for the primitive involving `erf(1/x)`. Supplying 0 added the missing √π. For the direct `atan(1/x)._eval_interval(x,-S.One,S.One)` the denominator was 1 and supplying 0 changed π/2 to −π/2. The report also concerns other functions and moving poles, beyond the two fixed arctangent integrals here.

### Algebraic primitives and polar powers

For the comparisons below I computed `F = integrate(f, x)` (forcing `meijerg=True` where specified) and measured `F.diff(x)-f`. I also compared the calculation with `x**2` represented by a fresh symbol during the outer polar simplification at 1740, or from the input of `hyperexpand` through that simplification, restoring the square afterwards. This separates loss of a sign in the expansion from loss during assembly.

* **#18060 and the positive-a reciprocal radical in #30236** are duplicates of the first primitive in 5. The outer branch was `-asin(a/x)/a` with a = 1 or a positive symbol. The errors at `(x,a)=(-2,1),(-3,2)` were 0.577350 and 0.298142. Both persisted with only the outer call isolated and vanished when the square was isolated through expansion. I also obtained π/6 over `(-oo,-2]` in #18060, consistent with the wrong sign.
* **#30231** is a duplicate of the second primitive with the threshold changed from 1 to 3. At −4 the error for `sqrt(x**2-9)/x` was −1.700840. Here the selected expansion still contained `asin(3/sqrt(x**2))` and the outer call alone changed it to `asin(3/x)`. Isolating the square there gave zero error. This is the same family and the same wrong inverse-sine branch. Here the separate `sqrt(x**2-9)` term remains correct, so the error affects only part of the derivative.
* **#25123** shows the same inner loss in `hyperexpand` alone. For the issue's G function at `y**(-2)` with real y, I traced the square root becoming y at `_hyperexpand` line 2059. At −1 the G function evaluated to 0.615363 and its expansion to −0.615363. Expanding in `1/u` before setting `u=y**2` produced `(2*Abs(y)-sin(2*Abs(y)))/sqrt(pi)`. This concerns the expansion itself, independently of integration.

The following share the outer collapse of a square root into a signed argument. They concern other integrands, complex branches or incorrect test expectations. In each run, hiding the square at 1740 kept the root in the inverse hyperbolic cosine and reduced the listed derivative error to zero (within numerical precision for complex comparisons).

| Issue and part | Input and point | Original error |
|---|---|---|
| #30236, original report | `x**2/sqrt(a**2-x**2)`, unconstrained a, then `a=2, x=-3` | `1.788854*I` |
| #23566, forced Meijer G call | `1/sqrt(x**2-1)` at −2 | −1.154701 |
| #30234, forced Meijer G call | `1/(1+sqrt(1-x**2))` at `-2+I/10` | `-0.076513+1.148967*I` |
| #30430, shifted radical, and #31275 V122 | `1/sqrt((x-I)**2-1)` at −2, forced and default | `-0.804496+0.497206*I` |
| #31275 V119 | `x**2*sqrt(5-x**2)` at −3 | `3.125*I` |

### Folded logarithms

**#30404** shares the mixed-guard calculation of 6. I traced `integrate(sqrt(1-x)*log(1-x), (x,0,1))`. The shifted computation uses a positive dummy u, so the same folded zero branch has guard `(u < 1) & (1/u < 1)`. Back-substitution puts `u=x-1` there. The guard then holds throughout the open integration interval and the answer is zero. Removing only that mixed branch during folding changed the answer to `4/9 - 4*I*pi/3`, still incorrect. Thus the zero depends on the same branch, with an additional shift and branch problem absent from the reachability check in 6.

### Candidates excluded

* **#14052** concerns loss of the default interval. Its `Abs(sin(x))` test on `[0,2*pi]` now gave 4 with the default intact. **#14858** reports an unevaluated multiple integral with a parameter in the absolute value, and **#27234** a symbolic phase and a solver exception. Neither report established a wrong extension of a solved interval. **#19738** reports an indefinite integration hang.
* **#6278 and #13749** concern a tangent substitution. Their `1/(cos(x)+2)` over a full period now gave `2*pi/sqrt(3)`. **#20898** concerns floor terms introduced into indefinite integrals. **#24004** gave zero, but the primitive `sin(x)-cos(x)*atan2(sin(x),cos(x))` substituted to π at both endpoints. Its discrepancy is at the lower endpoint, with no interior argument pole. **#16046** describes continuation around a complex contour, also without the hidden rational pole of 3 or 4.
* **#24595** concerns a positive exponential shift in Laplace inversion. **#30484** describes a winding in a shifted G argument. I found no evidence of termwise inversion across cancelling poles in either. **#31017 W12** concerns the value at the unit boundary of a single G function.
* **#22126** now gave zero derivative error at `x=I`. **#23712** concerns Risch and manual results. **#10453** includes a similar radical in a comment, but the complaints are about a float coefficient and choice of representation. **#11045** reports an exception on a positive interval. **#29900** already fails before expansion. I evaluated the G representation from `_rewrite_single(sin(z**3), z)` with negative z at −1 and got +0.841471 instead of −0.841471. For the negative-parameter examples in **#30430** I observed a factor `1/polar_lift(a)**3` already in the initial radical rewrite, a separate parameter issue.
* **#14731** reports an exception handling an `And` in an older definite integral. **#30842** produces a similar impossible guard, but its reported derivative error of `I*pi` at 2 occurs on an active branch with positive shifted argument `x+2`. The reciprocal log identity is valid there. I found no evidence that either failure in 6 explains that derivative.

### Limits of the investigation

I checked the failing inputs and selected controls on this revision. I did not establish the range of hash seeds that finish the cubic, test general symbolic bounds or moving singularities, classify complex continuations of the G functions, or check the unit-circle fallback in 6. I did not run the full test suite or bisect releases. The tracker search was textual and targeted. I did not search mpmath, pull requests or discussions for further matches, run every variant in long reports, or investigate the other terms of #24821. The links apply only to the named parts.
