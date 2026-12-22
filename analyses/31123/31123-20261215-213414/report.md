Eight wrong results come from `LogLogisticDistribution.expectation` returning the first moment for every expression it receives. The ninth failure, `generic variance`, bypasses that method. During rational integration, polynomial division retains a leading coefficient that is exactly zero and raises `PolynomialDivisionFailed`. The ordinary `variance(X)` call never reaches this division on master.

## Which expression reaches the distribution

Line numbers refer to SymPy `3de2294ddc`. In `sympy/stats/crv.py`, `SingleContinuousPSpace.compute_expectation` replaces the random variable by its ordinary symbol and passes on the expression (lines 502–506).

```python
expr = expr.xreplace({rv: rv.symbol for rv in rvs})

x = self.value.symbol
try:
    return self.distribution.expectation(expr, x, evaluate=evaluate, **kwargs)
```

Here is the entire method it calls in `sympy/stats/crv_types.py`, lines 2634–2636.

```python
def expectation(self, expr, var, **kwargs):
    a, b = self.args
    return Piecewise((S.NaN, b <= 1), (pi*a/(b*sin(pi/b)), True))
```

Both the existence test and the value depend only on scale and shape. For the density on lines 2622–2624, substituting `t = (x/a)**b` gives the measure `dt/(1+t)**2`. The raw moment is `a**k * B(1+k/b, 1-k/b)` for `-b < k < b`. The method implements just the case `k = 1`. Also, `t` and `1/t` have the same law, so the integrable log has mean `log(a)` even at shape 1.

I wrapped the method in memory to record its arguments and return value while calling the public functions. The powers, logarithms and multiplier all arrived intact. I then called `SingleContinuousDistribution.expectation(density(X), expr, x)` directly with the same ordinary symbols and densities, using the corresponding variables for Y and Z. Here `m = 2*sqrt(3)*pi/9`, and the scale and shape pairs for X, Y and Z are (1, 3), (2, 4) and (2, 1).

| Failing check | Expression seen by the override | Returned | Generic calculation |
|---|---|---|---|
| `E(X**2)` | `x**2` | `m` | `2*m` |
| `E(log(X))` | `log(x)` | `m` | `0` |
| `E(2*X)` | `2*x` | `m` | `2*m` |
| `variance(X)` | `x`, then `(x-m)**2` | `m` both times | Exception below. The moments give `2*m - m**2`. |
| Distribution expectation of `x + 1` | `x + 1` | `m` | `m + 1` |
| `E(X**3)` | `x**3` | `m` | `oo` |
| `E(Y**3)` | `y**3` | `sqrt(2)*pi/2` | `6*sqrt(2)*pi` |
| `E(log(Z))` | `log(z)` | `nan` | `log(3) - log(3/2) = log(2)` |

Two controls explain the scope. `E(X)` asks for exactly the implemented moment. For `E(X + 1)` the wrapper saw only `x`. In `sympy/stats/symbolic_probability.py:278–281`, `Expectation.doit` distributes over a top-level sum before dispatch.

```python
if expr.is_Add:  # We know that E is Linear
    return Add(*[self.func(arg, condition).doit(**hints)
            if not isinstance(arg, Expectation) else self.func(arg, condition)
                 for arg in expr.args])
```

This preserves the constant in the public call. The direct distribution call skips this step. For variance, `sympy/stats/rv_interface.py:81,244` delegates to `cmoment` and then `CentralMoment.doit`. I evaluated `CentralMoment(X, 2).rewrite(Expectation)` and got `Expectation((X - Expectation(X))**2)`, as constructed in `symbolic_probability.py:634–635,688–693`. The outer expression is a power, so it reaches the override as a single centered square.

## Why generic variance raises

I traced the base method separately and also reproduced the exception by removing the override in a disposable Python process. The moment generating function hook returned `None`. In `sympy/stats/crv.py:266–268`, `SingleContinuousDistribution.expectation` takes this branch.

```python
mgf = self._moment_generating_function(t)
if mgf is None:
    return integrate(expr * self.pdf(var), (var, self.set), **kwargs)
```

The generic second moment succeeds. With the centered square the integrand is `3*x**2*(x-m)**2/(1+x**3)**2` on `[0, oo)`. The traceback goes through `Integral._eval_integral`, `risch_integrate` and `ratint`. Calling `ratint` directly on this rational function also failed, independently of statistics and of evaluating the endpoints.

In `sympy/integrals/rationaltools.py:112,397–421`, `ratint` calls `log_to_real`. I observed a cubic auxiliary polynomial and a conjugate pair of roots represented by nested radicals. The complex root's real and imaginary parts enter the two polynomials below.

```python
A = Poly(a.xreplace({u: r_u, v: r_v}), x)
B = Poly(b.xreplace({u: r_u, v: r_v}), x)

AB = (A**2 + B**2).as_expr()

result += r_u*log(AB) + r_v*log_to_atan(A, B)
```

At `log_to_atan` line 316, `p, q = f.div(g)` divides a monic linear polynomial by a nonzero constant in the expression domain `EX`. In `sympy/polys/densearith.py:1641–1648`, `dup_ff_div` subtracts a multiple chosen to cancel the leading term.

```python
c = K.exquo(lc_r, lc_g)
j = dr - dg

q = dup_add_term(q, c, j, K)
h = dup_mul_term(g, c, j, K)
r = dup_sub(r, h, K)

_dr, dr = dr, dup_degree(r)
```

The linear term disappeared. At the next step I found `_dr == dr == dg == 0` in the exception frame. The leftover constant had 100 additive terms, `r[0].as_expr().is_zero` was `None`, and `bool(r[0])` was `True`. This is how a zero survives the subtraction.

* `ExpressionDomain.Expression.simplify` in `sympy/polys/domains/expressiondomain.py:55–56` uses `return f.__class__(ex.cancel().expand(**eflags))`. The radical forms still differ after this arithmetic. Its `__bool__` at lines 147–148 uses `return not f.ex.is_zero`, which treats an undecided result as truthy.
* `dup_sub` in `densearith.py:624` calls `dup_strip` on the coefficient differences. In `sympy/polys/densebasic.py:429–430`, `if not f or f[0]: return f` therefore keeps the constant. Since `EX.is_Exact` is true, the rounding branch does not apply. The guard in `densearith.py:1658–1659` fires.

```python
elif not (dr < _dr):
    raise PolynomialDivisionFailed(f, g, K)
```

**Exact check of the failed subtraction.** I saved the coefficients and the actual remainder from that frame. Let `u = 64*sqrt(3)*pi**3/243` and `w = 8*pi**3 - 81*sqrt(3)`. Both `u-8` and `w` are positive. I replaced `sqrt(expand((u-8)**2))` by `u-8` and `sqrt(expand(w**2))` by `w` using `xreplace`, then used `cancel` on the differences from the following values. All differences vanished.

| Frame value | Exact value |
|---|---|
| `lc_r` | `-1/2` |
| `lc_g` | `-sqrt(3)/2` |
| `c` | `sqrt(3)/3` |
| `h[0]` | `-1/2` |
| `r[0]` | `0` |

Dividing `Poly(x-S.Half, x, domain='EX')` by `Poly(-sqrt(3)/2, x, domain='EX')` returned quotient `(1-2*x)*sqrt(3)/3` and zero remainder. This isolates the failure to recognizing cancellation in the original representation. It also accounts for the long runtime. Sampling a direct `ratint` run every 0.2 seconds put 252 samples in the sign test under `dup_strip` at the subtraction above. The full generic expectation took about 51 seconds in one trace, close to the script's timeout.

## Related issues

I searched issue bodies and comments in both tracker copies for spelling variants of LogLogistic, Fisk, the issue and PR numbers, ignored expectation arguments, `PolynomialDivisionFailed`, its degree error text, `dup_ff_div`, `log_to_real`, `log_to_atan` and EX zero detection. I checked item types and read related PR discussions. I found no duplicate of the distribution error. **All links below concern only the generic variance check.**

### Shared failures

I counted a division failure when I could reproduce `dup_ff_div` retaining a zero leading coefficient after subtraction in `EX`. The callers vary. I also identified one report of the same expensive test inside `log_to_atan`.

* **#31286 R8.** I ran `rsolve(e8, y(n))` for the recurrence in R8 at its cited commit `2542c76f56`. The quotient in `rsolve_hyper:617` reached `dup_ff_div` with cubic radicals in `EX`. The degree stayed at 3, the leading difference had `is_zero == None`, and `simplify` returned zero. On master the same recurrence returned a two-constant solution.
* **#31287 H6.** I sampled `ratint` on both `1/(x**3-x**2-1)` and `(3*x**3-3*x-2)/(4*x**2*(-2*x**3+2*x**2+2))` on master for up to 21 seconds each. Both reached the same linear-by-constant division in `log_to_atan` over `EX`. In each run 100 samples at 0.2-second intervals were in the sign test under `dup_strip` during subtraction, here inside minimal-polynomial computation. The shared symptom is the delay testing a radical remainder. I did not establish an eventual exception in H6.

For the historical cases below I used SymPy 1.4 in a separate worktree with Python 3.13 compatibility aliases for removed imports. I ran the public examples where indicated and otherwise replayed the two coefficient lists from each traceback with `dup_ff_div(f, g, EX)`. Every row raised at the unchanged-degree guard in `densearith.py:1453`. In 1.4 the EX truth test used structural inequality with zero. The shared failure is the retained mathematical zero in the division loop. The exact simplification and truth tests have changed since then.

| Issue and part | Experiment and evidence |
|---|---|
| #12305, division during Sturm root counting | Replayed the quadratic and linear radical coefficient lists. Degree stayed 2 even though the remaining leading expression's `is_zero` was true. The older traceback reaches division through `count_roots`. |
| #13491, inverse transform of the sum | Replayed the constant containing cube roots divided by `EX(1)`. Degree stayed 0. Expanding the leftover coefficient gave zero. |
| #17841, rational derivative | Ran `integrate(diff(1/(x**2+x+I), x), x)`. Degree stayed 1. The divisor expands to 1 and the leading difference expands to zero. Master returned the original rational function. |
| #14371, third example only | Ran `apart(x**2/(x+2+1j)**2, x, full=True)`. Degree stayed 2. The leading difference expanded to zero. I reproduced this too with the exact divisor `-((-7+24*I)*(7+24*I))/625` in EX. |
| #12870, #14481, #16200, #18447, recorded `test_partial_simp` failures | Replayed the linear dividends with leading coefficients 625, 2500, 625, 2500 respectively. The corresponding conjugate products use pairs (105, 208), (279, 440), (75, 308), (29, 420). Each divisor expands to 1. Each degree stayed 1 and each leading difference expanded to zero. |

### Candidates excluded

* #16856 describes difficulty obtaining a simple mean and asks for an nth-moment interface. On master the symbolic mean matched the piecewise expression in `sympy/stats/tests/test_continuous_rv.py:905`. #31294 C5 tests the CDF outside the support, a different method. #16848, #30219, #31143 and #31300 are pull requests.
* #2884, #7864, #11142, #11542, #11795, #12879, #16646, #18386 and the real-decimal examples of #14371 involve inexact arithmetic with no evidence of this EX cancellation failure. #31289 D3–D4 concern multivariate division or pseudo-division over RR. #8067 gives no usable division trace.
* #15726 and #23605 locate slow work in root counting, without a demonstrated retained EX zero. #21760 concerns high-degree division over QQ. #20427 and the linked #17990 describe an unstripped zero around `clear_denoms` and `primitive`. #24347 concerns zero detection in linear solving. None establishes this division step.
* #5414 and #5981 report division by zero, #5771 and #5817 domain unification errors, #17483 a root classification error, #20226 numerical root convergence, #26787 sign determination in an algebraic field and #27458 a zero divisor. #12131 concerns the form of a RootSum. #13460, #25896, #28186, #28596 and #28657 concern missing or incorrect integral terms or parameter cases. I found no corresponding failed EX subtraction in those reports.
* #14293 uses “reduce degree” about factoring a resultant for root identification. #4555 and #22006 mention function or exception names in lint or documentation lists. None reports this failure.

### Limits

I tested the listed unconditional expectations and the symbolic mean. I did not test sampling, conditioning, other backends or the full suite. I did not recreate the randomized test runs, exhaustively search discussions or external links, or test every tracker example. For #12305 the historical division was reproducible in isolation. The 65-second limit on a batch of master comparisons expired during that integral, so I did not establish its final result. Runtime and the exact point of a timeout can vary.
