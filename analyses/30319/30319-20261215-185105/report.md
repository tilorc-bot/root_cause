# SymPy #30319 — causes of the integration errors

I found five causes in SymPy at `3de2294ddce790c550e4439ec7a61b4a0c094bfd`. The clean-tree run of `repro.py` gave 15 wrong results and 24 passes. The sections below account for all 15 by check label. I traced calls in the matching writable tree and made temporary, process-local substitutions to test the explanations. I used `PYTHONHASHSEED=1` for the whole-line integral because its running time varied substantially across seeds. In traces below I write `x` for the integration dummy.

## 1. A single period is used as the full sign chart

**Five failures** — `1 abs sine n=2`, `n=3`, `n=4`, `n=3 manual` and `n=2 over 3 arches`.

In `sympy/integrals/integrals.py`, `Integral.doit` uses a positive dummy for these bounds (749–750), rewrites the absolute value using a real dummy (799–801), and sends the piecewise result to interval evaluation (955). `Integral._eval_integral` at 1185 uses `return f.piecewise_integrate(x, **eval_kwargs)`. The default and manual methods both produced the following branch primitives.

```python
Piecewise((-cos(n*x)/n, sin(n*x) >= 0), (cos(n*x)/n, True))
```

In `sympy/functions/elementary/piecewise.py`, `Piecewise._intervals._solve_relational` (668) calls `rv = _solve_inequality(r, sym)`. In `sympy/solvers/inequalities.py`, `_solve_inequality` falls through to `rv = solve_univariate_inequality(ie, s)` (901). The latter documents its periodic restriction and applies it at 579–582.

```python
inf, sup = domain.inf, domain.sup
if sup - inf is S.Infinity:
    domain = Interval(0, period, False, True).intersect(_domain)
    _domain = domain
```

The caller treats this answer as exhaustive. In `Piecewise._eval_interval` (595, 604–612, 629), the first piece claims only the interval found by the solver. The unconditional piece then gets everything left.

```python
ok, abei = self._intervals(x)
# ...
done = [(lo, hi, -1)]
for k, p in enumerate(pieces):
    if p[:2] == (-oo, oo):
        # all undone intervals will get this key
        for j, (a, b, i) in enumerate(done):
            if i == -1:
                done[j] = a, b, k
```

I wrapped `_solve_inequality`, `_intervals` and `Expr._eval_interval`. For n = 3 the solver returned `x <= pi/3`. The recorded ranges were `(-oo, pi/3)` and the default `(-oo, oo)`. The first contribution was 2/3 and the second was zero from π/3 to 3π. All later positive arches use the negative branch. For n = 2 the contributions were 1 and 1 up to 2π. Two arches still work because only one sign change is needed.

As a control I kept the primitives and interval evaluator and supplied the first branch's actual ranges `[j*pi/n, (j+1)*pi/n]` for even j below the arch count in the returned interval list. The five results in label order became 4, 6, 8, 6 and 3.

## 2. Termwise inverse Mellin transforms use incompatible contours

**Two failures** — `2 Meijer sine ratio` and `2 Meijer sine ratio shorter interval`.

I logged `meijerint_definite` and wrapped the Mellin transform calls. In `sympy/integrals/meijerint.py` the finite bound b becomes a factor `Heaviside(b - x)` (1894). The successful candidate from `_guess_expansion` (1936) is `expand_mul(expand_trig(orig))`. It gives `4*cos(x) - 8*sin(x)**2*cos(x)` times that step. The error already occurs in `_rewrite_single(sin(x)**2*cos(x), x)` for positive x, before integration against the step. Expanding the returned G functions individually gave

```text
cos(x)/2 + (1 - cos(x))/4 + (1 - cos(3*x))/4
```

This exceeds `(cos(x) - cos(3*x))/4` by 1/2. The factor −8 makes the error −4b, exactly −2π and −π. The inner rewrite of `sin(x)**2` alone gave the correct `(1 - cos(2*x))/2`. The double-angle control needs only `2*cos(x)`.

The recursive path in `_rewrite_single` (1573–1575) calls

```python
F, strip, _ = mellin_transform(f, x, s, integrator=my_integrator,
                               simplify=False, needeval=True)
g = my_imt(F, s, x, strip)
```

I captured the strip (−2, 1). Write K(s) = `sqrt(pi)*2**s*gamma(s/2)/(2*gamma((1-s)/2))`, the cosine transform. The first term is K/2. The other two have a factor `gamma(-s/2)*gamma(1+s/2)/gamma(1-s/2)`, equal to `-gamma(s/2)` by recurrence. The total is K(s)(1 − 3⁻ˢ)/4. The pole at zero cancels only in the sum.

In `sympy/integrals/transforms.py`, `_inverse_mellin_transform` (768–773) passes the same strip to each summand.

```python
if g.is_Add:
    # do all terms separately
    ress = [_inverse_mellin_transform(G, s, x, strip, as_meijerg,
                                      noconds=False)
            for G in g.args]
```

The local function `left` in `_rewrite_gamma` (538–543) gives an indeterminate answer for a numerator pole strictly inside the strip.

```python
if (c >= b_) == True:
    return False
if (c <= a_) == True:
    return True
if is_numer:
    return None
```

The guard in `_rewrite_gamma` (682–686) accepts this answer because neither equality holds for `None`.

```python
if is_numer:
    if (a > 0 and (left(-b/a, is_numer) == False)) or \
       (a < 0 and (left(-b/a, is_numer) == True)):
        raise NotImplementedError(
            'Gammas partially over the strip.')
```

I traced `left` returning `None` at zero for one `gamma(s)` and two `gamma(-s)` factors after rescaling to (−1, 1/2). The first G representation places zero to the left of the contour and the other two place it to the right. Inverting the cosine terms on the negative side of zero subtracts the constant term of each cosine, since K has residue 1 there. With coefficients −1/4 this adds two constant quarters. In an isolated run I passed the algebraically identical K(s)(1 − 3⁻ˢ)/4 to the same inversion on the same strip. `simplify(expand_func(F - F2))` was zero. The inverse lost the extra 1/2 and the full calls returned `(4/3, True)` and `(4*sqrt(2)/3, True)`.

## 3 and 4. Interior poles inside arctangents escape the jump check

**Four failures** — `3 whole line`, `4 triple angle`, `4 triple angle manual` and `4 across the jump to one`.

I wrapped `_add_atan_floor_terms` and `Expr._eval_interval` during integration. The former (called in `sympy/integrals/integrals.py` at 889) left the primitives unchanged. Its `_atan_floor_correction` looks for `atan_arg.atoms(tan, cot)` (125). Neither input has those atoms. Line 954 evaluates `Add(*others)._eval_interval(x, a, b)`.

In `sympy/core/expr.py`, `Expr._eval_interval` starts with `value = B - A` (1038). Its candidates (1047–1051) and forward correction (1059–1060) are

```python
singularities = solveset(self.cancel().as_numer_denom()[1], x,
    domain=domain)
for logterm in self.atoms(log):
    singularities = singularities | solveset(logterm.args[0], x,
        domain=domain)
# ...
if (a < s) == (s < b) == True:
    value += -limit(self, x, s, "+") + limit(self, x, s, "-")
```

* **3** gave `-atan(cos(x)/(x**3 - 4*x))`. The outer denominator is 1 and there are no logs. The endpoint difference is zero. With `limit` I obtained −π/2 from the left and π/2 from the right at each of −2, 0, 2. The omitted contributions total −3π.
* **4** gave `x*atan((3*x-x**3)/(1-3*x**2)) - 3*log(x**2+1)/2` after combining the rational argument. The manual form has `log(2*x**2+2)` instead. Both outer denominators are 2 and neither log argument has a real zero. At c = 1/√3 the measured left limit minus right limit of each whole primitive was π/√3. This term is missing for upper limits 1 and √3. Ending at c uses a one-sided endpoint limit and passes.

For both cases I simplified the differentiated traced primitives minus the integrands to zero on the regular pieces. The interior denominators disappear from the candidate search because they are inside function arguments. Manual evaluation in case 3 left integrals unevaluated.

## 5. Polar power simplification loses the sign of the real variable

**Three failures** — the default derivatives at −333/64 in `5a reciprocal radical`, `5b radical` and `5c arccosecant`.

In `sympy/integrals/meijerint.py`, `_meijerint_indefinite_1` substitutes the original variable before expanding the G function (1736), then denests again (1740).

```python
r = hyperexpand(r.subs(t, a*x**b), place=place)
# ...
res += powdenest(fac_*r, polar=True)
```

The sign is already lost in the first call. In `sympy/simplify/hyperexpand.py`, `_meijergexpand.do_slater` (2297–2304) builds the prefactor and passes it into the hypergeometric expansion.

```python
premult = (t/k)**bh
hyp = _hyperexpand(Hyper_Function(nap, nbq), harg, ops,
                   t, premult, bh, rewrite=None)
```

`_hyperexpand` at 2059 returns `powdenest(r, polar=True).replace(hyper, hyperexpand_special)`. In `sympy/simplify/powsimp.py`, `powdenest` (623–625) uses

```python
if polar:
    eq, rep = polarify(eq)
    return unpolarify(powdenest(unpolarify(eq, exponents_only=True)), rep)
```

This combines exponents as on the logarithm surface. An ordinary square in the G argument has already discarded the sign of x. Treating x itself as polar when taking fractional powers of that square introduces a sign that the G function never had.

I logged the input and output of the inner `powdenest`. The following are the factors involving x, suppressing constant phases and writing the exponents `2*exp_polar(0)` and `2*exp_polar(I*pi)` as 2 and −2.

| Check | G argument at 1736 | Factor at 2059 | Returned factor | Principal real value |
|---|---|---|---|---|
| 5a | `x**2*exp_polar(-I*pi)/2` | `sqrt(x**(-2))` | `1/x` | `1/Abs(x)` |
| 5b | `x**2*exp_polar(-I*pi)` | `1/sqrt(x**(-2))` | `x` | `Abs(x)` |
| 5c | `exp_polar(I*pi)/x**2` | `1/(x**2)**(3/2)` | `1/x**3` | `1/Abs(x)**3` |

In 5c the spurious odd factor cancels the x³ in `fac_`, leaving an even primitive for an even integrand. In 5a and 5b the returned outer branches differentiate to the negatives of the integrands on the negative component. All three work at +333/64.

I repeated the integrations with just the call at 2059 evaluated on the negative real half-axis. For positive r the wrapper evaluated `powdenest(expr.subs(x, -r), polar=True).subs(r, -x)`. All three exact ratios `F.diff(x)/f` at −333/64 changed from −1 to +1. Separately, bypassing only the later call at 1740 left all three derivative errors unchanged at −3. The manual primitives pass on both components.

## 6. Inversion in the outer logarithmic branch reverses the side of the cut

**One failure** — `6 power log default real derivative at -2`.

In `sympy/integrals/meijerint.py`, `_create_lookup_table` (192–194) gives the logarithm as a sum of two G functions.

```python
def make_log3(subs):
    return make_log1(subs) + make_log2(subs)
addi(log(t)**n, make_log3, True)
```

I called `_rewrite1(log(x), x)` and expanded its two terms separately, including their coefficients. Inside the unit circle they give `log(x)` and zero. Outside they give zero and `-log(1/x)`. The same inversion occurs when expanding the integrated G functions at line 1736. In `sympy/simplify/hyperexpand.py`, `_meijergexpand` (2376–2380) uses the ordinary reciprocal for the expansion at infinity.

```python
slater2, cond2 = do_slater(tr(func.bm), tr(func.an), tr(func.bq), tr(func.ap),
                           t, 1/z0)
# ...
slater2 = powdenest(slater2.subs(t, 1/z0), polar=True)
```

For the second integrated G I traced `-4*log(t)/5` immediately before line 2380 and `-4*log(1/x)/5` afterwards. The outer primitive is `x**(5/4)*(-4*log(1/x)/5 - 16/25)`. At x = −r with r positive, the ordinary principal log of −1/r has imaginary part +π. Negating it gives −π, whereas `log(-r)` has +π. I differentiated along that real ray. At r = 2 the residual divided by `(-r)**(1/4)` was exactly −2πi. Replacing just `log(1/x)` by `-log(x)` in the returned formula for this comparison gave zero residual. The checks at −1/2 and +2 pass.

The reported unreachable branch is separate. I traced `res = piecewise_fold(res, evaluate=None)` (1768) combining the two expansions. One cross term pairs the conditions `Abs(x) < 1` and `1/Abs(x) < 1`. Its value is a constant, which `_clean` removes with `return Add._from_args(res.as_coeff_add(x)[1])` (1766). Line 1774 rebuilds `Piecewise(*newargs, evaluate=False)`. The zero branch survives but cannot be selected on the log domain.

## Related issues

I searched the offline SymPy issue titles, bodies and comments for references to #30319, absolute trigonometric functions, periodic inequalities, interval evaluation, discontinuous primitives, Mellin strip errors, hyperexpand, negative arguments and reciprocal logarithms. I also followed references from related issues and PRs, including #30432, #31570 and #31651. Only issues with a reproduced common failure are in `cause.json`.

### Periodic conditions

For the following runs I logged `_solve_inequality` and `Piecewise._intervals` as in item 1. The table identifies each integral by its integrand and bounds. I used the real-symbol assumptions from the reports where given. A positive dummy drops the redundant lower bound zero. With mixed bounds the solver retains the two nonnegative cosine ranges in [0, 2π), omitting the range just below zero. With a negative dummy those ranges disappear entirely.

| Issue | Run and observed result | Evidence in the interval list |
|---|---|---|
| #15402 | `Integral(Abs(sin(x)), (x, 0, 7*pi)).doit()` gave 2 | First branch ends at π, missing three more positive arches. |
| #17791 | `Abs(sin(x))` from 0 to 4 and to 4 + 2π both gave `3 + cos(4)` | Same cutoff π. The extra 2π should add 4, so the longer result is `7 + cos(4)`. |
| #18384, #29072 | `Abs(sin(x)*cos(x))` on [π, 2π] gave 0 and on [0, 2π] gave 1 | Both stop the first branch at π/2. They miss [π, 3π/2], giving a deficit of 1 each. |
| #20755 | For `U = stats.Uniform('U', -1, 1)`, `stats.E(Abs(cos(U)))` and `stats.E(Abs(1/cos(U)))` both gave 0 | The first `_intervals` call during piecewise integration (piecewise.py:451) omitted [−1, 0] from the positive cosine branch. This makes the halves cancel. |
| #21387 | `Abs(cos(t))*sin(t)` on [−π, π] gave 1 | The positive branch misses [−π/2, 0]. The actual integrand is odd. |
| #23223 | `Abs(cos(theta))` on [−π/2, π/2] gave 0 | Only [0, π/2] uses the positive sign within these bounds. |
| #25052, #27379 | `Abs(cos(x))` on [−π/2, 0] gave −1, as did #27379's `sqrt(cos(x)**2)` | The solver returned false for the nonnegative cosine condition, leaving just the default. |
| #25066 | `Abs(cos(x))` on [−1, 0] gave `-sin(1)` and `Abs(sin(x))` on [−2π, 0] gave 0 | Both conditions became false and only the negative branch remained. |
| #28400 | `Abs(sin(k*x))` on [0, 2π] gave 2, 4/3 and 1 for k = 2, 3 and 4 | The k = 2 trace is identical to item 1. A single cutoff π/k gives 4/k for positive integer k. |
| #31275 V83 | `Piecewise((-cos(x), sin(x) >= 0), (cos(x), True))._intervals(x)` gave only [0, π] plus the default | I also integrated that expression on [2π, 5π/2] and got 1 instead of −1. The indicator of the same condition on [0, 4π] gave π instead of 2π. |

### Other confirmed matches

* **#31287 G2, item 2.** I ran `_rewrite_single(1/((x+1)*(x+2)), x)` for positive x. The transform was `-2**s*gamma(s)*gamma(1-s)/2 - gamma(2-s)*gamma(s-1)` on (0, 2). The same `left` trace gave `None` for the two opposite numerator poles at 1. Expanding and summing the inverse terms gave an error of exactly `-1/x`. Integrating the original rational function times `sin(x)` from zero to infinity gave −1.34836769115327, low by π/2, consistent with integrating this error times `sin(x)`.
* **#31760, items 3 and 4.** With real x I integrated `exp(-1/x**2)/x**2` on [−1, 1]. The primitive `-sqrt(pi)*erf(1/x)/2` has outer denominator 2 and no logs. The unsplit result was `-sqrt(pi)*erf(1)`. Both splitting at zero and subtracting the one-sided limits showed a missing √π. I also got π/2 from `atan(1/x)._eval_interval(x, -S.One, S.One)`, missing the −π contribution at zero. I did not test the moving poles.
* **#25123 and the G example in #25052 comment 1540886537, item 5.** I ran `hyperexpand` on their `meijerg(((-S.Half,), (0,0,S.Half,1)), ((-S.Half,0,0), ()), z**(-2))` with real z. Line 2059 converted the square root of the square to z, giving `(2*z-sin(2*z))/sqrt(pi)`. At −1 this is −0.61536303. Substituting first gave +0.61536303, as did direct numerical evaluation of the G. The error is in the unrestricted real expansion. The separate shifted sine-squared integral in #25052 now gave the correct `a/2 - sin(2*a*k)/(4*k)`.
* **#30236 comment 5352598498, item 5a.** I integrated `1/(x*sqrt(x**2-a**2))` with positive a. The outer branch was `-asin(a/x)/a` and the derivative ratio at x = −3, a = 2 was −1. As in 5a, specializing to the negative half-axis before hyperexpansion gave +1. Specializing after expansion left −1. Setting a = √2 gives the reported integrand exactly.

### Candidates excluded and limits of the search

* **#14052** described the default expression being overwritten. Its [0, 2π] integral now gave 4 and the default cosine was preserved. **#14858** concerns symbolic radial integration with only [0, π] for the sine. **#15730** and **#30163** report unevaluated indefinite integrals. These reports did not establish any discarded periods.
* **#2354** gave the correct `2*sqrt(3)*pi/3` in my run. **#24004** still gave zero, but its `atan2` ambiguity is at the endpoints. **#16046** gave `-I*Ei(exp(I*x))` and a definite result of zero. Its argument crosses a branch cut at a finite value, with no pole inside the argument. **#30448** concerns specializing a parameter to zero. **#23846** concerns an endpoint and an exponential integral. I found no evidence of the interior argument poles of items 3 and 4 in these last two reports.
* **#24595** gave `DiracDelta(p + y)` for inversion of `exp(p*x)` with p positive. That is a support issue. **#6253** and **#18133** reported exceptions during transform processing. I found no evidence of opposite contour choices silently accepted in those examples. **#31287 T2** concerns scaling a Heaviside cutoff, separate from G2.
* **#30234** and the original `x**2/sqrt(a**2-x**2)` in **#30236** also lose signs. I bypassed only the outer denesting at meijerint.py:1740. Their derivative errors disappeared at −2 + i/10 and (−3, 2) respectively, unlike all three item 5 checks. **#22126** now gave `-sqrt(x**4+1)/(2*x**2)` with zero derivative error at i.
* **#5462** already has a prefactor `2/(sqrt(pi)*polar_lift(y)**3)` in the integrand rewrite. At x = 0 the G contributes √π/2, so y = −1 gives the wrong sign before the primitive expansion. **#2537** now gave `2*l/sqrt(1+l**2/a**2)` and **#10211** gave `2*(sqrt(1+w**2/b**2)-1)/b`, correct for positive parameters. I found no item 5 sign loss in the integration variable there.
* **#28485** reached the direct G formula at hyperexpand.py:2242 with two different polar arguments collapsing to the same erfc value. **#26525** reports singular parameter specialization. Neither established the fractional prefactor error at 2059. **#30404** gave zero, but inspection showed a shift to `sqrt(-x)*log(-x)` with an imaginary prefactor and a rotated G argument. Its interval uses the inner log branch. **#29792**, **#31287 I1** and **#31365** concern shifted radicals or products on a positive integration interval. I did not establish the item 5 or 6 mechanism for them.

I also screened **#20370** (symbolic parameter in a trigonometric denominator), **#18527** (an absolute value introduced by manual integration), **#30484** (a complex value for a definite integral on [1/5, 1/2]) and **#31283 H1–H5** (special points and hypergeometric formula branches). I did not reproduce a common failing step for these and left them out.

This was a targeted search of the SymPy tracker, including closed reports. I did not exhaustively test search hits, external links, PR branches, old versions or the mpmath tracker. I did not run the full test suite, characterize general complex continuation, evaluate the power-log primitive on the unit circle, or investigate the hash-dependent runtime. The negative-axis derivative checks concern variation along the real axis only.
