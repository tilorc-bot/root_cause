# Cause of issue 30784: `LogitNormal` cdf outside (0, 1)

`LogitNormalDistribution._cdf` returns the formula that holds only for `0 < x < 1`, with no condition on `x`, and nothing that calls it applies the distribution's support. Outside the support the formula takes the log of a negative number, so the "probability" is complex. Both failing checks (`x = 2` and `x = -1`) have this one cause.

## Where

`sympy/stats/crv_types.py`, class `LogitNormalDistribution` (lines 2707-2725):

```python
    set = Interval.open(0, 1)
    ...
    def _logit(self, x):
        return log(x / (1 - x))
    ...
    def _cdf(self, x):
        mu, s = self.mu, self.s
        return (S.One/2)*(1 + erf((self._logit(x) - mu)/(sqrt(2*s**2))))
```

`SingleContinuousDistribution.cdf` in `sympy/stats/crv.py` (lines 206-212) returns that result as it is:

```python
        if len(kwargs) == 0:
            cdf = self._cdf(x)
            if cdf is not None:
                return cdf
        return self.compute_cdf(**kwargs)(x)
```

## What goes wrong

1. `cdf(X)` calls `distribution.cdf(z)` with a real dummy `z`. Because `_cdf` exists, its expression becomes the body of the returned `Lambda`.
2. The generic `compute_cdf`, which integrates the density and returns 0 to the left of the support, is not used.
3. So each explicit `_cdf` has to give 0 below and 1 above the support itself. `Uniform` and `Kumaraswamy` do this with a `Piecewise`; `LogitNormal` does not.
4. For `x < 0` or `x > 1`, `x/(1 - x)` is negative, and `log` returns its principal value with imaginary part `pi`. `erf` of that complex number is correct as a function value, but it is not a probability.

The `_cdf` has had no condition since the distribution was added (commit a1436eb22a, December 2020, #20607). `test_logitnormal` compares the cdf with the bare formula at a symbolic `x`, and has no point outside the support.

## How I know

All runs used `X = LogitNormal('X', 1, 2)` on commit 3de2294ddc.

| Experiment | Result |
|---|---|
| Recorded calls to `_cdf` and `compute_cdf` during `cdf(X)` | One call to `_cdf`; none to `compute_cdf`. The `Lambda` body is exactly what `_cdf` returned. |
| Called `_cdf` directly at 2 and -1 | The same complex values as the failing checks, so later steps do not introduce the error. |
| Evaluated `_logit` | Imaginary part 0 at 1/4, 1/2, 3/4; imaginary part `pi` at -1, 2, 3. |
| Counted reads of the class's `set` | None during `cdf(X)` or `cdf(X)(2)`. Reading `X.pspace.domain.set` afterwards was counted, so the counter works. |
| In a throwaway copy, made only `_cdf` return 0 for `x <= 0` and 1 for `x >= 1` | All four checks in `repro.py` pass. |

The last experiment shows that the missing condition is sufficient to explain both failures; `log`, `erf` and the `Lambda` need no change for the checks to pass.

## The same omission in other distributions

I evaluated the cdf one unit outside each finite end of the support, for the distributions that have their own `_cdf` and a bounded side. Seven others are also wrong below their support:

| Distribution | `cdf(-1)`, should be 0 |
|---|---|
| `Rayleigh('R', 1)` | 0.3935 |
| `Maxwell('M', 1)` | -0.1987 |
| `Gompertz('G', 1, 1)` | -0.8816 |
| `LogLogistic('LL', 1, 2)` | 0.5 |
| `Levy('L', 0, 1)` | 1.0 - 0.9534\*I |
| `LogCauchy('LC', 0, 1)` | 1.0 + 0.1050\*I |
| `GaussianInverse('G', 1, 1)` | 4.1945 - 1.8866\*I |

Each has its own `_cdf` with no condition. As a second experiment I made the shared `SingleContinuousDistribution.cdf` apply `self.set`. With no change to any `_cdf`, `cdf(-1)` became 0 for `LogitNormal` and for the first six in the table; I did not run `GaussianInverse` in that experiment.

`LogitNormal` is the only one of these that is also wrong above its support, because it is the only one with a finite upper end.

## Related issues

**Listed as a candidate**

- #31294, item C5 only: the seven distributions in the table above. It is a list of 81 separate defects, and the other items are not covered by this cause.

**Considered and rejected**

- #31294, the note under C5 that `cdf(Beta('X', 2, 3))(2)` is 8: `Beta` has no `_cdf`. The value comes from `compute_cdf`, which guards only the left end. The symptom is similar but the code is different.
- #31294, item R4 (cdf of a transformed variable): `ContinuousPSpace.compute_cdf` integrates from the wrong left bound; no `_cdf` is involved.
- #13788 and #11258 (closed, cdf of `Uniform`): wrong or varying results from integrating the density, before `Uniform` had a `_cdf`.
- #13830, #16446 and #16448 (closed): requests to add explicit cdfs. They asked for methods that now lack the condition, but do not report wrong values outside the support.
- #20400: density and cdf of powers of a `Uniform` variable fail in the change of variables.
- #26470: the declared support of `MultivariateBeta` is itself wrong. Here the declared support is right and is not used.
- #18611: repeated arguments to `DiscreteUniform`; a finite distribution, with different code.
- #30783: the `Gompertz` moment generating function has a sign error; no cdf is involved.
- #31123: `LogLogistic.expectation` ignores the expression it is given; no cdf is involved.

**How I searched.** I ran text searches over all issues and pull requests in the tracker copy for: "logit-normal" and its spellings; a `cdf(...)` called at a negative number; "cdf" or "support" in the title; the names of six of the seven distributions in the table (not `GaussianInverse`); and "cdf" near words such as "outside", "negative" or "below".

**Not searched.** The mpmath tracker, the tracker's discussions, and reports that describe the symptom without these words. Of #31294 I read C5 and the parts that mention cdfs, not all 81 items. The files of #30787 and #31062, which #31294 names as pull requests for this issue, are empty in the copy.

## What I did not check

- Parameters other than `mu = 1`, `s = 2`, and symbolic parameters.
- The full `sympy/stats` test suite with the condition added. `test_logitnormal` compares with the bare formula, so I expect it to be affected.
- Other functions that may use the cdf, such as `quantile`, `median` and `sample`.
- The density, which has the same trait: `density(X)(2)` is about -0.3287 - 0.0808\*I. The issue does not report it, and I did not look into whether it is intended.
- The endpoints: `cdf(X)(0)` and `cdf(X)(1)` give `erf(zoo)/2 + 1/2`, because `_logit` is `zoo` there. The issue's examples do not include them.
