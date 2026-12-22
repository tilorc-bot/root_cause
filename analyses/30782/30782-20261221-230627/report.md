# QuadraticU: both hand-written transforms are wrong formulas

The closed forms in `QuadraticUDistribution._moment_generating_function` and `QuadraticUDistribution._characteristic_function` are not the integrals of `exp(t*x)*pdf` and `exp(I*t*x)*pdf`. SymPy returns these formulas unchecked, and `E`, `variance` and `moment` are computed from the first one, so they are wrong too. The density is correct.

There are two causes, one per method. Each can be repaired without affecting the other's checks.

## Cause 1: the moment generating function (MGF)

Checks: `E of QuadraticU(1, 3)`, `variance of QuadraticU(1, 3)`, `second moment of QuadraticU(1, 3)`, `MGF of QuadraticU(1, 3) at 0.3`.

`sympy/stats/crv_types.py`, lines 3638-3641:

```python
def _moment_generating_function(self, t):
    a, b = self.a, self.b
    return -3 * (exp(a*t) * (4  + (a**2 + 2*a*(-2 + b) + b**2) * t) \
    - exp(b*t) * (4 + (-4*b + (a + b)**2) * t)) / ((a-b)**3 * t**2)
```

Integrating `12/(b-a)**3*(x-(a+b)/2)**2*exp(t*x)` over `[a, b]` gives, with `d = a - b`:

| | Master | Integral |
|---|---|---|
| Denominator | `d**3*t**2` | `d**3*t**3` |
| Factor of `exp(a*t)` | `-3*(4 + ((a+b)**2 - 4*a)*t)` | `3*(8 - 4*d*t + d**2*t**2)` |
| Factor of `exp(b*t)` | `3*(4 + ((a+b)**2 - 4*b)*t)` | `-3*(8 + 4*d*t + d**2*t**2)` |

The power of `t`, the constants and the polynomials all differ. Master's factors contain `(a+b)**2`, which depends on where the interval lies and not only on its width, so shifting the distribution does not multiply the MGF by `exp(h*t)` as it must.

The error reaches the moments through `SingleContinuousDistribution.expectation` in `sympy/stats/crv.py` (lines 266-273):

```python
mgf = self._moment_generating_function(t)
...
taylor = poly(series(mgf, t, 0, deg + 1).removeO(), t)
...
    result += p.coeff_monomial(var ** k) * taylor.coeff_monomial(t ** k) * factorial(k)
```

This code reads the moments off the Taylor coefficients at `t = 0`. Master's formula has finite coefficients there, so nothing raises. They are just wrong. For `(a, b) = (1, 3)`:

- The constant term, which must be 1, is `-3*(a+b)*(a+b-2)/(a-b)**2 = -6`.
- The coefficient of `t` is -11, which is the reported mean.
- The second moment is -22, so the variance comes out as `-22 - 2*(-11)*(-11) + (-11)**2*(-6) = -990`, exactly the reported value.

## Cause 2: the characteristic function (CF)

Check: `characteristic function of QuadraticU(1, 3) at 1`.

Same file, lines 3643-3646:

```python
def _characteristic_function(self, t):
    a, b = self.a, self.b
    return -3*I*(exp(I*a*t*exp(I*b*t)) * (4*I - (-4*b + (a+b)**2)*t)) \
            / ((a-b)**3 * t**2)
```

It has two defects:

- **Garbled structure.** The result needs two terms, one with `exp(I*a*t)` and one with `exp(I*b*t)`. Here there is one term, with the second exponential nested inside the exponent of the first. The polynomial that belongs with `exp(I*a*t)` is missing.
- **The same wrong polynomials as cause 1.** Writing the two terms out separately gives exactly master's MGF at `I*t`, which is still wrong.

`E`, `variance` and `moment` do not use this method.

## Why the tests did not catch it

`sympy/stats/tests/test_continuous_rv.py` asserts the wrong output: lines 257 and 323, and lines 1235, 1236 and 1238 in `test_quadratic_u`. For `QuadraticU(1, 2)`:

| Quantity | Asserted | Quadrature of the density |
|---|---|---|
| MGF at 1 | -37.442 | 4.82285 |
| MGF at 2 | -168.107 | 26.4793 |
| Derivative of the MGF at 1 | -54.787 | 7.92673 |
| CF at 1 | -4.9096 + 0.8487i | 0.0655 + 0.9238i |

An MGF is an expectation of a positive quantity, so the negative values are impossible.

## History

- The nested exponential first appears in `149eeb80b2` (2018-01-14), from the time of PR #13929, where the author said they were struggling to test the formulas.
- `ba2a94a186` (2018-01-18, "Only add CF's that can be tested") removed it.
- `ec7bdb3c4f` (2018-07-14, "precomputed moment generating functions") brought it back and added the wrong MGF. PR #14922 is the matching pull request by title and date.
- `01aab5b20b` (2020-02-15, "increase code coverage") only re-wrapped the two formulas, and added the test that asserts the wrong CF value.

## How this was established

1. **Replacing one method at a time** at runtime, then running `repro.py`:

   | Replaced with the exact integral | Result |
   |---|---|
   | Nothing | 5 checks fail |
   | MGF only | the 4 checks of cause 1 pass, the CF check still fails |
   | CF only | the CF check passes, the 4 checks of cause 1 still fail |
   | Both | all checks pass |

   `expectation` and the series code were untouched, so they are not at fault for these inputs.
2. **Symbolic integration.** The replacement MGF minus the integral of `exp(t*x)*pdf`, for symbolic real `a`, `b` and positive `t`, simplifies to 0.
3. **Series at `t = 0`** for symbolic `a`, `b`. The replacement starts `1 + (a+b)/2*t + (2*a**2 + a*b + 2*b**2)/10*t**2`, as it should. Master's gives the coefficients quoted above.
4. **Shift test.** Going from `(1, 3)` to `(2, 4)` and dividing by `exp(t)` should give a ratio of 1. At `t = 1` the replacement gives 1 and master gives 3.371.
5. **Restoring the CF's structure.** At `t = 0.7` for `(1, 3)`, the CF with separate exponentials equals master's MGF at `I*t` (-1.5951 - 5.3283i). The true value is 0.1457 + 0.8448i.

## Not checked

- Where the formulas were originally taken from.
- Behaviour at exactly `t = 0`, where these closed forms have a removable singularity.
- Complex or unordered parameters.
- The test suite was not run with the methods replaced. The assertions listed above would have to fail.

## Related issues

**Listed as a candidate**

- #31275, item V281 only: it reports the `QuadraticU` test assertions that pin these two formulas. The other items there are unrelated, except V279, covered under #30783.

**Considered and rejected**

- #30783 (`Gompertz` MGF): the same symptom through the same `expectation` code, but the error is a sign in a different formula. With the `QuadraticU` MGF replaced, `E(Gompertz('X', 1, 2))` is still -0.3613 (quadrature: +0.3613). #31275 V279 is that bug.
- #31123 (`LogLogistic` expectation): that class overrides `expectation` and ignores its argument. No MGF is involved.
- #31294 (81 defects in `sympy.stats`): it does not mention `QuadraticU`. Its R1 is about MGF methods that raise, and C6 about `Triangular` with the mode at an endpoint.
- #31438 (negative `Zeta` expectation): a divergent moment of a discrete distribution.
- #30784 (`LogitNormal` cdf): a cdf outside its support.
- #23414 (a function to test distributions): a request, not this bug.

**Other hand-written transforms.** I compared most of the other closed forms in `crv_types.py` with quadrature at one parameter set and `t = 1/5`, looking for a shared error. Those that gave a usable comparison agreed (`Pareto`'s MGF at `t = -1/5`, since it diverges for positive `t`). `Gompertz`, `Gumbel` and `Moyal` timed out (`Gompertz` was tested through its mean, above), `UniformSum` could not be evaluated this way, and `Cauchy` and `Levy` CFs differed slightly (by up to about 0.007), which I attribute to quadrature of their heavy tails but did not confirm. `Benini`, `FDistribution`, `GammaInverse`, `LogCauchy` and `LogNormal` were not tried.

**Search limits.** I searched the full text of the SymPy tracker copy for `QuadraticU`, `quadratic_u`, "U-quadratic", "moment generating", "characteristic function" and "mgf", and read through the titles of issues about statistics. The discussions and the mpmath tracker were searched only for `QuadraticU` and "U-quadratic", with no hits. I did not read every hit in full. Pull requests that mention this issue are blank in the copy.
