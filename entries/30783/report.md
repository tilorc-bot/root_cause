The closed-form moment generating function (MGF) stored for `Gompertz` has the wrong sign on the order of `expint`, so it returns M(-t) instead of M(t). `E` reads moments off that formula, so every odd moment comes out negated. Both failing checks have this one cause.

## Where

`sympy/stats/crv_types.py`, `GompertzDistribution._moment_generating_function`:

```python
def _moment_generating_function(self, t):
    eta, b = self.eta, self.b
    return eta * exp(eta) * expint(t/b, eta)
```

## What goes wrong

The density is `b*eta*exp(b*x)*exp(eta)*exp(-eta*exp(b*x))` on `[0, oo)`. With `u = exp(b*x)`, so that `exp(t*x) = u**(t/b)`:

    M(t) = E[exp(t*X)] = eta*exp(eta) * Integral(u**(t/b) * exp(-eta*u), (u, 1, oo))

SymPy documents `expint(nu, z)` as the integral of `exp(-z*u)/u**nu` over `[1, oo)`. The power is in the denominator, so the integral above is `expint(-t/b, eta)`. The stored `expint(t/b, eta)` is the integral with `u**(-t/b)`, which is `E[exp(-t*X)]`.

How each failing check gets there:

- **`MGF of Gompertz(1, 2) at t=0.5`**: `moment_generating_function` returns the stored formula directly.
- **`mean of Gompertz(1, 2)`**: `SingleContinuousDistribution.expectation` (`sympy/stats/crv.py`) does not integrate a polynomial against the density when a stored MGF exists. It uses the Taylor coefficients of the MGF at 0:

  ```python
  mgf = self._moment_generating_function(t)
  ...
  taylor = poly(series(mgf, t, 0, deg + 1).removeO(), t)
  ...
      result += p.coeff_monomial(var ** k) * taylor.coeff_monomial(t ** k) * factorial(k)
  ```

  The k-th coefficient of M(-t) is `(-1)**k` times the right one, so the mean is negated.

The controls pass for the same reason. M(0) does not depend on the sign of t, and the variance uses the second moment and the square of the mean.

## How I know

All experiments ran on master `3de2294ddc`. Reference values are mpmath quadratures of the density.

1. **Changing only the sign.** With `expint(t/b, eta)` replaced by `expint(-t/b, eta)` in a throwaway copy, and nothing else changed, all four checks in `repro.py` pass.
2. **The pattern of wrong moments**, for `Gompertz('X', 1, 2)`. Only the odd ones are wrong, and only in sign:

   | Quantity | Master | Method given -t | Quadrature |
   |---|---|---|---|
   | E[X] | -0.361329 | 0.361329 | 0.361329 |
   | E[X^2] | 0.210807 | 0.210807 | 0.210807 |
   | E[X^3] | -0.157127 | 0.157127 | 0.157127 |
   | M(1/2) | 0.842738 | 1.210685 | 1.210685 |

3. **The stored method is what gets used.** A trace on `_moment_generating_function` recorded one call for each of the four quantities on master.
4. **The derivation.** For (b, eta, t) = (1, 2, 0.5), (2, 3, -1) and (0.5, 1, 0.25), the integral in u, the quadrature over x and `expint(-t/b, eta)` agree to about 15 digits. `expint(+t/b, eta)` does not.
5. **The other parts are sound.** The density integrates to 1 and matches the documented formula at x = 0.7. `expint(-1/2, 2)` and `expint(1/2, 2)` match quadrature of their defining integral, and the derivative of `expint(t, 2)` in t at 0 matches mpmath. The fault is in the formula passed to `expint`, not in `expint`, its series or `expectation`.

## History

The line came in with commit `ec7bdb3c4f` ("precomputed moment generating functions", July 2018, PR #14922); the first final release with it is 1.3. Commit `605eb7a0ed` (May 2019) added a test asserting the same formula. `test_moment_generating_function` in `sympy/stats/tests/test_continuous_rv.py` therefore passes on the wrong result:

```python
mgf = moment_generating_function(Gompertz('x', a, b))(t)
assert mgf == b*exp(b)*expint(t/a, b)
```

The later assertion on `mgf.diff(t).subs(t, 1)` for `Gompertz('x', 1, 1)` expects `-e*meijerg(((), (1, 1)), ((0, 0, 0), ()), 1)`, which is negative. The true value is E[X*exp(X)] = +1.596347.

## Related issues

**Listed in `cause.json`:** #31275, an umbrella report of wrong test expectations. Its item V279 is this bug, seen through the two assertions above; its other items are not.

**Considered and rejected:**

- **#30782** (`QuadraticU` MGF and characteristic function). It is also a wrong stored formula that reaches `E` through the same Taylor step, and it was added in the same commit. The mistake is a different one in a different method: wrong polynomial coefficients and a wrong power of t. In the sweep below its values are not M(-t).
- **#31294** (umbrella review of `sympy/stats`). It mentions Gompertz only for the CDF outside the support. I searched its text for MGF items; those concern missing MGFs (R1), endpoint cases of `Triangular` (C6), roots outside the support, and divergent moments, not a sign.
- **#31438** (negative expectation of a `Zeta` variable; closed). The symptom is similar, but there the moment is infinite and an analytic continuation is returned.
- **#28892** (`Binomial` expectation). The result is correct but unsimplified.

**Search.** I searched the full text of the SymPy tracker copy for "gompertz", "moment generating function", `moment_generating_function` and `expint(t/` or `expint(-t/`. Among issues mentioning stats, I also searched for a negative or wrong-sign mean, expectation or moment. I read the matches above, some only in the relevant parts, and judged the other matches by title.

**The same slip elsewhere.** I compared the stored MGFs in `crv_types.py` with quadrature at t = -0.3 and 0.3, one parameter set each. Only `Gompertz` returned M(-t). `QuadraticU` was also wrong (#30782). `Pareto` matched at -0.3; at 0.3 its MGF diverges, so there is nothing to compare. `Laplace` and `ChiSquared` first differed by about 1e-4, which was error in my quadrature: finer integration agrees with their closed forms.

## Not checked

- MGFs in the discrete, finite and joint modules.
- Symbolic `b` and `eta` beyond the derivation above; the numbers cover a few parameter sets.
- Older releases were not run; the first affected release comes from the git tags.
- The mpmath tracker and SymPy's GitHub Discussions were not searched. The copy's file for PR #30785, which #31275 names as related, is empty, so I have not seen it.
