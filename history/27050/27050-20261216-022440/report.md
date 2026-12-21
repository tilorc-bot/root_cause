# SymPy 27050

The sine substitution gives zero because `Piecewise._intervals` treats one period of `cos(u) >= 0` as the entire solution. The negative half of the integral gets the wrong sign. Evaluating the original integral directly exposes a separate error in `Expr._eval_interval`, which counts a jump in a complex logarithm as part of the integral. The default call also spends most of its time doing arithmetic with radical coefficients in the expression domain `EX`.

I ran the checks and the diagnostic experiments on SymPy `3de2294ddce790c550e4439ec7a61b4a0c094bfd`. The line numbers below refer to that tree. I used temporary Python wrappers to record calls, intermediate values and timings, and to vary one input to a calculation at a time.

## The transformed integral

The sign error affects `full interval: doit before simplify with heurisch=False`, `full interval: manual=True followed by simplify`, `half intervals: left with heurisch=False`, and the full and left checks under `without denominator`. It also explains the value obtained when the default call is allowed to finish.

Write `p = pi/2` and `h = cos(u)**2/(1 + sin(u)**2)`. The integrand is exactly `h` throughout `[-p,p]`, because cosine is nonnegative there. With `t = tan(u)`, the differential is `(2/(1 + 2*t**2) - 1/(1 + t**2)) dt`. The integral is therefore `pi*(sqrt(2) - 1)`, with equal halves. Without the denominator the integral is that of cosine squared, namely `pi/2`.

### Where the intervals come from

In `sympy/integrals/integrals.py`, `Integral.doit` chooses a dummy according to the bounds (749–761), then rewrites absolute values and folds the result (794–806).

```python
if all(i.is_nonnegative for i in l) and not x.is_nonnegative:
    d = Dummy(positive=True)
elif all(i.is_nonpositive for i in l) and not x.is_nonpositive:
    d = Dummy(negative=True)
elif all(i.is_real for i in l) and not x.is_real:
    d = Dummy(real=True)
# ...
did = self.xreplace(reps).doit(**hints)
# ...
function = (function.xreplace({xab[0]: xr})
    .rewrite(Piecewise).xreplace({xr: xab[0]}))
```

I observed `sqrt(cos(u)**2)` become `Abs(cos(u))` with the real dummy. After folding I got `Piecewise((h, cos(u) >= 0), (-h, True))`. This still has the right sign on both halves. The branch primitives retain this condition. The ordinary path through `Integral._eval_integral` (1183–1185) calls `f.piecewise_integrate(x, **eval_kwargs)`. With `manual=True` the manual integrator gets first try (1161–1165). Both paths reach line 955 in `Integral.doit`.

```python
evalued_pw = piecewise_fold(Add(*piecewises))._eval_interval(x, a, b)
```

In `sympy/functions/elementary/piecewise.py`, `Piecewise._intervals` solves each relation in its nested `_solve_relational` and replaces it throughout the branches (664–670, 695–703).

```python
rv = _solve_inequality(r, sym)
# ...
reps[r] = s
# ...
args = [i.xreplace(reps) for i in self.args]
```

For this nonpolynomial relation, `_solve_inequality` in `sympy/solvers/inequalities.py` calls `solve_univariate_inequality(ie, s)` (896–901). That function documents its one-period restriction at 482–484 and applies it at 555, 579–582.

```python
period = periodicity(e, gen)
# ...
if sup - inf is S.Infinity:
    domain = Interval(0, period, False, True).intersect(_domain)
    _domain = domain
```

I called `_solve_inequality(cos(d) >= 0, d)` with the three dummy assumptions. For a real dummy the result was `[0,p] U [3*p,4*p)`. For a negative dummy it was `False`. For a positive dummy the first condition was just `d <= p`. The missing translate of the second interval is `[-p,0)`. For example, `-pi/4` satisfies the original inequality and fails the replacement.

`Piecewise._eval_interval` (595–635) clips the returned ranges to the integration bounds and assigns every leftover segment to the default branch. It has no information here about the period.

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

### Evidence from the definite evaluation

I traced `done` and the contributions at line 629. For both `heurisch=False` and `manual=True` I got `[(-pi/2, 0, 2), (0, pi/2, 0)]`. Index 2 is the all-real fallback in the list of three ranges. The contributions were −0.650645142284286 and +0.650645142284286. Their sum was already zero before the final simplification. On the left alone only the fallback survived. Without the denominator the contributions were `-pi/4` and `pi/4`. The right half alone uses the correct branch.

As an isolation experiment I kept the computed branch primitives and supplied `[-p,p]` as the first branch's range followed by the original fallback at the return of `_intervals`. Both explicit methods gave `sqrt(2)*pi - pi`, the left half gave half that value, and the denominator-free checks gave `pi/2` and `pi/4`. With default integration the two primitives gave opposite increments on the left, and changing only the range gave 1.30129028456857 for the whole interval. The controls integrating `h` directly also succeed. The missing lower limits described in the 2024 comments did not occur in the two current option examples.

## The original integral

This accounts for `original integral: symbolic evaluation` and `original integral: right half`. The left half and direct quadrature are correct.

I wrapped `heurisch_wrapper`, `manualintegrate` and `Expr._eval_interval`. For `f = sqrt(1 - x**2)/(1 + x**2)`, the first returned `None`. The manual fallback in `Integral._eval_integral` (1349–1352, 1369–1371) produced the primitive passed to `Add(*others)._eval_interval(x, a, b)` at line 954. I checked equality to `manualintegrate(f, x)` after renaming the dummy on all three intervals.

`integral_steps(f, x)` showed the substitution from `euler_substitution_rule._general_euler_step` in `sympy/integrals/manualintegrate.py` (2815–2824), then a reciprocal substitution.

```python
sqrt_c0 = sqrt(c0)
# ...
u_func = sqrt(base0) + sqrt_c0*x
return URule(integrand, x, u, u_func, substep)
```

Here `c0 = -1`, so write `w = sqrt(1 - x**2) + I*x`. The returned primitive `F` contains the term

```python
-I*sqrt(2)/2 * log(1/w - 1 - sqrt(2))
```

For real `x` in the interval, `1/w = sqrt(1 - x**2) - I*x`. The log argument crosses the negative real axis at `-sqrt(2)` as `x` passes through zero from left to right. Its argument angle drops from `pi` to `-pi`. The log jumps by `-2*pi*I`, hence `F(0+) - F(0-) = -pi*sqrt(2)`. The other four log arguments are positive at zero. I got zero from `simplify(F.diff(x) - f)`, which tests the local derivative. At `x = -10**-12, 0, 10**-12` the real parts of `F` were approximately 2.22144146908, 2.22144146908 and −2.22144146908. All three imaginary parts were −1.24645048028.

In `sympy/core/expr.py`, `Expr._eval_interval` takes finite endpoint substitutions at face value (1009–1024). It starts with the endpoint difference and looks for zeros of the overall denominator and of log arguments (1038–1064).

```python
C = self.subs(x, c)
if C.has(S.NaN, S.Infinity, S.NegativeInfinity,
         S.ComplexInfinity, AccumBounds):
    if (a < b) != False:
        C = limit(self, x, c, "+" if left else "-")
# ...
value = B - A
# ...
singularities = solveset(self.cancel().as_numer_denom()[1], x,
    domain=domain)
for logterm in self.atoms(log):
    singularities = singularities | solveset(logterm.args[0], x,
        domain=domain)
# ...
if (a < s) == (s < b) == True:
    value += -limit(self, x, s, "+") + limit(self, x, s, "-")
```

I repeated all six zero searches on each interval and obtained six empty sets each time. On `[-1,1]` the nonzero cut crossing is invisible to this scan. The endpoint difference includes the jump and gives `pi*(sqrt(2)-1) - pi*sqrt(2) = -pi`. On `[0,1]` the finite principal value `F(0)` agrees with the left limit, so subtracting it instead of the right limit incurs the same error. This also explains why `[-1,0]` works. Adding back the independently derived jump magnitude to the two wrong values gave 1.30129028456857 and 0.650645142284286, matching quadrature.

## Why the default check times out

The 42-second limit applies to `full interval: default integrate followed by simplify`. When I ran the reported call separately during triage it finished in about 99 seconds. A separate timed run took 57.94 seconds, returning exact zero. This is finite work with substantial timing variation.

`Piecewise.piecewise_integrate` in `sympy/functions/elementary/piecewise.py:337` calls the integrator separately for each branch.

```python
return self.func(*[(integrate(e, x, **kwargs), c) for e, c in self.args])
```

After the sign is factored out, I recorded two calls to `heurisch_wrapper` on the identical `h`, lasting 28.52 and 29.01 seconds. Inside `heurisch._integrate` in `sympy/integrals/heurisch.py:769–783`, the expensive system uses the following operations.

```python
ground, _ = construct_domain(non_syms, field=True)
coeff_ring = PolyRing(poly_coeffs, ground)
# ...
ring = PolyRing(V, coeff_ring)
# ...
numer = ring.from_expr(raw_numer)
# ...
solution = solve_lin_sys(numer.coeffs(), coeff_ring, _raw=False)
```

The radicals include `sqrt(3 ± 2*sqrt(2))`, which equal `sqrt(2) ± 1` with corresponding signs. The ground domain was `EX`, the documented default for irrational algebraic coefficients (`sympy/polys/constructor.py:435–443`). Arithmetic repeatedly calls `ExpressionDomain.Expression.simplify` in `sympy/polys/domains/expressiondomain.py:55–56`, for instance from multiplication at line 117.

```python
return f.__class__(ex.cancel().expand(**eflags))
```

* Sampling the Python stack every 20 ms of CPU time gave 1,619 of 2,877 samples in `from_expr`, 1,211 in `solve_lin_sys` and 2,498 with `cancel` on the stack across phases. Each expensive system had 328 equations and 63 ring generators. The two solves took 11.93 and 12.43 seconds, almost entirely in `matrix.rref()` in `sympy/polys/solvers.py:351`, `_solve_lin_sys_component`.
* In the separate interval experiment I timed `PolyRing.from_expr` and the expression arithmetic directly. Each of the two large conversions called `Expression.simplify` 11,212 times. These calls took 13.74 of 15.93 seconds and 13.89 of 16.10 seconds respectively.
* As a timing control I reran the calculation with a wrapper selecting `QQ<sqrt(2)>` for the same algebraic coefficients. The whole run took 2.02 seconds, with the same incomplete intervals and the same zero. The interval experiment above changed the answer while retaining the expensive default arithmetic.

## Related issues

I searched the offline SymPy issue titles, bodies and comments for absolute values of trigonometric functions, square roots of squares, periodic inequalities, `_intervals`, the original radical fraction, Euler substitution, discontinuous primitives, logarithmic cuts, `heurisch`, `EX` and the trigonometric denominators. I also followed issue references. I classified matches by the failing operation in a specific example. A duplicate of the original-variable checks need not involve the sine substitution.

### Duplicates involving periodic signs

I ran the following definite integrals with `integrate` or `Integral.doit()`, logged `Piecewise._intervals`, then repeated them with the actual nonnegative ranges of the trigonometric factor on the integration interval supplied to the same branch primitives. In every row the first run omitted a negative translate or a later period and used the opposite sign there. These are the same absolute-value integration bug, including where an additional factor changes the final value.

| Issue | Integrand and bounds | Master | With the actual ranges |
| --- | --- | --- | --- |
| #23223 | `Abs(cos(x))`, `[-p,p]`, real symbol | 0 | 2 |
| #25052 and #27379 | `Abs(cos(x))`, `[-p,0]`. I also ran #27379's `sqrt(cos(x)**2)`. | −1 | 1 |
| #25066 | `Abs(cos(x))` on `[-1,0]` and `Abs(sin(x))` on `[-2*pi,0]` | `-sin(1)`, 0 | `sin(1)`, 4 |
| #21387 | `Abs(cos(x))*sin(x)`, `[-pi,pi]` | 1 | 0 |
| #15402 | `Abs(sin(x))`, `[0,7*pi]` | 2 | 14 |
| #17791 | `Abs(sin(x))`, `[0,4+2*pi]` | `3+cos(4)` | `7+cos(4)` |
| #18384 and #29072 | `Abs(sin(x)*cos(x))` on `[pi,2*pi]` and `[0,2*pi]`, respectively | 0, 1 | 1, 2 |
| #28400 and #30319 example 1 | `Abs(sin(2*x))`, `[0,2*pi]` | 2 | 4 |
| #30319 example 1 | `Abs(sin(3*x))`, `[0,3*pi]` | `2/3` | 6 |

For example, for `sin(3*x) >= 0` with a positive dummy only the range up to `pi/3` survived. The five positive lobes start at `2*k*pi/3` for `k = 0,...,4`. For #17791 the extra `2*pi` adds 4 to the integral of the absolute sine, so the stated expectation of `5+cos(4)` is itself low by 2.

### Other uses of the same incomplete ranges

* **#20755** goes through a probability density and `Piecewise._eval_integral` (line 451) before definite evaluation. With `U = stats.Uniform('U', -1, 1)`, both `stats.E(Abs(cos(U)))` and `stats.E(Abs(1/cos(U)))` were zero. Extending just the first cosine interval from `[0,p]` to `[-p,p]` changed them to `sin(1)` and `(log(1+sin(1))-log(1-sin(1)))/2`. The expectation and nested piecewise evaluation make this a wider use of the same code.
* **#26068** places the absolute value under another square root. I ran `integrate(sqrt(Abs(cos(2*x))), (x,0,2*pi)).evalf(6)`. The positive ranges ended at `pi`, leaving `sqrt(-cos(2*x))` over the entire second half. The result was approximately `3.59 + 1.2*I`. Supplying all positive ranges gave 4.79256 with negligible imaginary residue. The symptom here is complex quadrature of wrongly partitioned unevaluated integrals.
* **#31275 V83** concerns the contract of `_intervals` itself and explicit piecewise functions. I reproduced the single `[0,pi]` range for `sin(x) >= 0` with an unrestricted symbol. Integrating its indicator on `[0,4*pi]` gave `pi`, and integrating `Piecewise((-cos(x), sin(x)>=0), (cos(x), True))` on `[2*pi,5*pi/2]` gave 1. Including `[2*pi,3*pi]` gave `2*pi` and −1. This also happens without any absolute-value rewrite.

### Branch cuts in the original-variable checks

* **#30447 and the two examples of #30743** duplicate the direct integral failure. I ran `integrate(f, (x,-S.Half,S.Half), manual=True)`. The interval evaluator received the same `F` and returned −3.55340212275 versus 0.88948081541 by quadrature, again low by `pi*sqrt(2)`. For #30743's `1/((1+x**2)*sqrt(1-x**2))` on the same bounds I got −1.25310228578 versus 0.96833918330. The same substitution produced `-I*sqrt(2)/4 * log(w**(-2) - 3 - 2*sqrt(2))` as the term crossing the cut. The zero searches were empty and the deficit was `pi*sqrt(2)/2`. I limited the link to these examples.
* **#16046** has the same missed interior cut crossing for another special function. For `integrate(exp(exp(I*x)), (x,0,2*pi))` I intercepted `-I*Ei(exp(I*x))` in `Expr._eval_interval`. The scan was empty, both endpoints agreed and the answer was zero. At `pi ± 10**-9` the real part fell from approximately `pi` to `-pi` as the argument crossed the negative real axis at −1. This explains the missing `2*pi` without an Euler substitution.
* **#24004 and #31017 W5** share the finite endpoint substitution error of the right half. I logged the substituted primitive and sampled a fraction `10**-9` of the path inside each endpoint. For #24004, integrating `sin(x)*atan2(sin(x),cos(x))` over `[-pi,pi]` gave 0. The primitive was `pi` at both ends but approached `-pi` just inside the lower end. For #31017, `log(z)/z**2` from `-I` to `-1` gave an upper primitive value `1+I*pi` approached as `1-I*pi`. For `acoth(z)` from 0 to 1 the lower value was `-I*pi/2` approached as `I*pi/2`. These finite principal values all bypassed the limit in `_eval_endpoint`. The functions and paths differ from the real radical integral.

### Shared performance cause

These reports involve the same expensive conversion of trigonometric coefficient systems in `heurisch`. They do not depend on the absolute-value sign error. Timings are observations on this machine.

* **#8623** concerns the very same branch integrand `h` on `[0,pi]`. I reproduced the slowness discussed in the comments. Of 43.39 seconds, 35.53 were inside `Expression.simplify`, including 11,212 calls during one large conversion. Both this integral and the double-angle form now give 1.30129028457. I excluded the historical wrong value from the link.
* **#25746** and **#30309, second example** reached `EX` with the same `sqrt(3 ± 2*sqrt(2))` coefficients. I ran the definite integral of `sin(4*t)/(2-cos(2*t)**2)` from `pi/2` to `pi` and the indefinite integral of `1/(sin(x)**4+2*sin(x)**2+1)`. In 18-second probes, 605 of 734 and 744 of 807 CPU samples respectively were in `from_expr`. With the algebraic-field timing control they completed in 4.37 and 3.44 seconds.
* **#14311** and **#30309, first example** have more complicated coefficients. I ran the indefinite integrals of `1/(sin(x)**4+cos(x)**4)` and `1/(1+sin(x)**4)`. In separate 15-second probes the last `EX` conversions were still running after 13.13 and 12.88 seconds respectively, with 9.15 and 8.95 seconds inside `Expression.simplify` during those conversions alone. This establishes a shared cost, without establishing an infinite loop or ruling out further costs.

### Candidates excluded and limits of the search

* #14052 described replacement of the default expression. Its integral of `Abs(sin(x))` from 0 to `2*pi` now gave 4 with the correct fallback. #14858 uses sine only on `[0,pi]` and gave `4*pi*r**7/7` in my real-bound test. The rounded-coefficient `Max` example of #20449 gave 1.76754639 over its single period. #27234's indefinite `Abs(cos(x+y))` returned an unevaluated integral after the interval solver reported failure.
* #9721, #13290 and #19997 concern the inequality or set solver's output itself. The error here is consuming a restricted answer as a complete partition. #20755's `sec` exception persisted when I restored the negative cosine range. Its `tan` and `csc` examples and #20872's tangent example raised comparisons with `zoo`. I did not establish a missing period as the cause of those exceptions. The `acot` expectation remained unevaluated.
* #2354 and #13749 concern `1/(2+cos(x))` on `[0,2*pi]`, which gave `2*pi/sqrt(3)`. #20898 concerns floor terms in indefinite integrals. #30319 examples 3 and 4 and #31760's first example also had empty scans, but I traced poles inside `atan` or `erf` at the jumps. The logarithm here has a finite, nonzero argument throughout. I treated missed nested poles as a distinct failure. For #31017 W5's `csc` example the nonreal bounds skip the comparable-bounds scan altogether.
* #27231's shifted floating-point radical gave 1.68493853332 on master. #30685 gave `6-15*pi/8` with a nonperiodic quadratic condition and an already incorrect primitive as described there. #29751 returned a hypergeometric expression. I found no evidence of the Euler logarithm in those examples. #30220 discusses complex form even for locally correct primitives, and #31287's Euler example raises a polynomial error during integration.
* #19738's `sqrt(1-cos(x)**2)` returned unevaluated after rational-domain solves. #15730 and #30163 also concern obtaining indefinite integrals. #19651 spent my bounded run on a large system without establishing the expensive `EX` arithmetic. #24025 reports monomial enumeration earlier in the algorithm. #5428 discusses domain defaults in general. The domain choice alone does not demonstrate the costly integration workload. I found no evidence of that same bottleneck in the reports of slow sinc integration (#11856), unresolved matrix-exponential terms (#24952) or inconsistent floating-point complex arithmetic (#20034).
* I did not test older releases, arbitrary symbolic bounds or frequencies, every method combination, or the full SymPy suite. For the bounded performance probes I recorded the active operations at timeout. I did not establish how long those default calls would take to finish. I searched SymPy issue text and comments and checked the types of linked tracker items to exclude pull requests. I did not search mpmath, external links or image-only examples, or test every item of the multi-example reports.
