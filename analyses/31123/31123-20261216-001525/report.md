`LogLogisticDistribution.expectation` uses the first moment of the distribution for every expression it receives. That single error accounts for all 11 failures, including the `nan` for a finite logarithmic expectation.

## Where the expression is lost

On master at `3de2294ddc`, `SingleContinuousPSpace.compute_expectation` in `sympy/stats/crv.py` (lines 501–506) replaces the random symbol with an ordinary symbol and passes the whole expression to the distribution.

```python
expr = _sympify(expr)
expr = expr.xreplace({rv: rv.symbol for rv in rvs})

x = self.value.symbol
try:
    return self.distribution.expectation(expr, x, evaluate=evaluate, **kwargs)
```

In `sympy/stats/crv_types.py` (lines 2634–2636), the entire override in `LogLogisticDistribution` is

```python
def expectation(self, expr, var, **kwargs):
    a, b = self.args
    return Piecewise((S.NaN, b <= 1), (pi*a/(b*sin(pi/b)), True))
```

Only the scale `a` and shape `b` enter the result. Both the cutoff and the formula belong to the mean. Under the substitution `t = (x/a)**b`, the density becomes `dt/(1+t)**2`. Its positive moments are `a**k * B(1+k/b, 1-k/b)` for `0 < k < b`, with a divergent integral for `k >= b`. Setting `k = 1` gives the formula above. The measure is invariant under `t -> 1/t`, so the integrable `log(t)` has mean zero and `E(log(X)) = log(a)` even at shape one.

## What reached the method

I ran the recorded script against the clean tree with an in-memory wrapper that logged `expr`, `var`, the distribution parameters and the original return value. Write `m = 2*sqrt(3)*pi/9` for the mean of X (scale 1, shape 3) and `n = sqrt(2)*pi/2` for the mean of Y (scale 2, shape 4). Z has scale and shape 1.

| Checks | Expressions received | Returned | Expected |
| --- | --- | --- | --- |
| Powers of X | `X**2`, `X**3`, `X**4` | `m` for each | `2*m`, `oo`, `oo` |
| Second moment of Y | `Y**2` | `n` | `2*pi` |
| Logarithms | `log(X)`, `log(Y)`, `log(Z)` | `m`, `n`, `nan` | `0`, `log(2)`, `0` |
| Linearity | `2*X`, direct distribution call with `x + 1` | `m` for both | `2*m`, `m + 1` |
| Variances, second call | `(X - m)**2`, `(Y - n)**2` | `m`, `n` | `2*m - m**2`, `2*pi - n**2` |

The two passing checks both sent only `X` to the override. For `E(X + 1)`, `Expectation.doit` in `sympy/stats/symbolic_probability.py` (lines 278–281) evaluates the summands separately.

```python
if expr.is_Add:  # We know that E is Linear
    return Add(*[self.func(arg, condition).doit(**hints)
            if not isinstance(arg, Expectation) else self.func(arg, condition)
                 for arg in expr.args])
```

The constant survives outside the distribution call. A direct call on `x + 1` bypasses that split. The product `2*X` also goes through intact.

For each variance, `variance` and `cmoment` in `sympy/stats/rv_interface.py` (lines 81 and 244) evaluate the second central moment. In `sympy/stats/symbolic_probability.py` (lines 691–693), `CentralMoment._eval_rewrite_as_Expectation` constructs it with

```python
mu = Expectation(X, condition, **kwargs)
return Moment(X, n, mu, condition, **kwargs).rewrite(Expectation)
```

The trace showed a correct first call for the mean, then a second call for the centered square. The second call returned the mean again. Neither variance used the separately tested raw second moment.

## Isolation experiments

I repeated the trace with the wrapper returning the marker integer `137` whenever `expr != var`, leaving the original result for `expr == var`. All 11 failing checks returned exactly `137`, including both variances and the shape-one logarithm. Both controls still passed. This isolates the result to the override even when the public API makes multiple calls.

I also called `SingleContinuousDistribution.expectation` directly with the same distribution object and symbol for X. It gave `2*m` for both the square and twice the variable, zero for the logarithm, `m + 1` for the shifted variable and `oo` for the third and fourth powers. This comparison holds the density fixed while changing which method evaluates the expression.

In a separate process I routed both calls from `variance(X)` through the base method. It computed `m`, then raised `PolynomialDivisionFailed` during rational integration of the centered square (`log_to_atan` in `sympy/integrals/rationaltools.py`, line 316). This reproduces the issue's observation about bypassing the override. The original override returns before any such integration, so this exception explains none of the recorded failures. I did not investigate the polynomial division further, test conditional expectations or examine symbolic parameter cases.

## Related issues

I found no other issue with evidence of the same cause. I searched the local SymPy and mpmath issue bodies and comments for variants of `LogLogistic`, `Fisk`, references to this issue and the associated pull requests, and fragments of the formula and numerical results. I also screened titles and stats examples involving expectations, moments and variance.

Two other issues named the distribution.

- **#16856** requests a way to supply closed forms for raw moments. Its example concerns difficulty simplifying the mean during development. The request predates the addition of this override in commit `9b16059e8ee`. The mean itself passes here.
- **#31294 C5** reports a CDF outside the support. With `LogLogisticDistribution.expectation` instrumented to raise on every call, `cdf(LogLogistic('X', 1, 2))(-1)` still returned `1/2` without calling it. That example uses `LogLogisticDistribution._cdf` at lines 2626–2628. The same instrumentation raised immediately for `E(X**2)` in #31123.

I used the same call detector for the following symptom matches. None invoked the override.

- **#31294 R1** raised `NotImplementedError` for the Student-t mean while evaluating its moment generating function. **#31294 D1** and **#31438** concern divergent discrete moments. The shared Zeta example gave `oo` through `ZetaDistribution.expectation` on master.
- **#30782** gave a mean of `-11` and variance of `-990` for QuadraticU. **#30783** gave a Gompertz mean near `-0.36133`. Both used the generic continuous expectation method with distribution-specific moment generating functions.
- **#2959** concerns a scaled quadratic in a normal variable, and **#19364** concerns the sine of a normal variable. Both used the generic continuous method. The former returned an expression equivalent to zero and the latter gave `exp(-9/2)*sin(2)`.

I also ruled out **#19132** by checking the class of its inputs. The three variables are instances of the ordinary logistic law (`LogisticDistribution`). I did not run the maximum integral. I did not exhaustively reproduce the umbrella issues, search discussions or external links, or inspect historical versions of those examples. Reports that omit the distribution name and use different notation could escape these searches.
