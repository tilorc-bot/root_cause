# Cause of #30593

`gosper_term` solves a linear system whose coefficients contain the parameter `n`, and gets a certificate `-k/n` that is valid only for `n != 0`. The condition is not recorded. `gosper_sum` then evaluates the certificate at the limits `0` and `n`, where the `n` in the denominator cancels, so the result is a plain `0` with no trace of the excluded value.

The one failing check, `symbolic sum evaluated at n=0`, has this one cause.

## Where

All line numbers are for master `3de2294ddc`.

**1. The condition arises and is dropped**, in `gosper_term`, `sympy/concrete/gosper.py:143-148`:

```python
solution = solve(H.coeffs(), coeffs)

if solution is None:
    return None    # 'f(n)' is *not* Gosper-summable

x = x.as_expr().subs(solution)
```

For `(-1)**k*binomial(n, k)` the system is `[-c0*n - 1]` and `solve` returns `{c0: -1/n}`. This is the generic solution. At `n = 0` the equation reads `-1 = 0` and has no solution. The function returns `-k/n` and says nothing about `n`.

**2. The visible pole disappears**, in `gosper_sum`, `gosper.py:216` and `227`:

```python
upper, lower = f*(g + 1), f*g
...
result = _safe_at(upper, b) - _safe_at(lower, a)
```

- At `k = n`, `g + 1 = 1 - n/n` becomes `0`.
- At `k = 0`, `g = -0/n` becomes `0`.

Both are automatic simplifications that hold only for `n != 0`. `_safe_at` does not help: it looks for a denominator that contains the summation variable `k`, and here the denominator is `n`. The `NaN` fallback does not run either, since nothing evaluates to `NaN`.

**3. The existing check for special parameter values cannot see it**, in `eval_sum_symbolic`, `sympy/concrete/summations.py:1300-1323`:

```python
r = gosper_sum(f, (i, a, b))

if isinstance(r, (Mul,Add)):
    ...
    non_limit = r.free_symbols - Tuple(*limits[1:]).free_symbols
    den = denom(together(r))
```

This code adds a `Piecewise` branch for a root of the denominator of the finished result. It is skipped here because `r` is `0`, which is neither `Mul` nor `Add`. It would not find `n = 0` in any case: `0` has no denominator left, and symbols that occur in the limits, such as `n`, are excluded.

The reporter's account of `gosper_term` is right. It mentions only the lower limit; the same loss happens at the upper limit through `n/n`.

## How I know

1. **Trace of `doit()`.** I wrapped `solve` and `gosper_sum`. The only calls were `solve([-c0*n - 1], (c0,)) -> {c0: -1/n}` and `gosper_sum(...) -> 0`, and that `0` is what `doit()` returned.
2. **The certificate is generically right.** With `g = -k/n`, `f(k+1)*g(k+1) - f(k)*g(k) - f(k)` simplifies to 0. The algebra is therefore fine for `n != 0`.
3. **The system fails at `n = 0`.** Substituting `n = 0` into the equation gives `-1`, and `solve` returns `[]`.
4. **Without Gosper the answer is right.** With `gosper_sum` replaced by a function returning `None`, `doit()` gives `0**n`, which is 1, 0, 0, 0 at `n = 0..3`.
5. **Blocking only conditional certificates has the same effect.** I made `gosper_term` return `None` only when a solved coefficient has a denominator containing a symbol. The result is again `0**n`.
6. **Changing only the upper limit shows the role of the cancellation.** With an independent upper limit `m`, the `n` stays in the denominator, the check in step 3 of the previous section works, and the result is right:

   `Piecewise((1, Eq(n, 0)), (-(-1)**m*(m - n)*binomial(n, m)/n, True))`

The behaviour is old. SymPy 1.14.0 also returns `0`. Commit `0f187e5244` (2011) introduced both the `solve` line and the test `gosper_sum((-1)**k*binomial(n, k), (k, 0, n)) == 0` in `test_gosper.py`, which asserts the generic value. The check in `eval_sum_symbolic` came in 2018 with #14132, for #14129.

## What I did not check

- Other summands in general. I ran only the issue's sum, the variants above and the examples of the issues below. The upper limits `n - 1` and `n + 1` also give wrong values at `n = 0` (-1 instead of 0, and 0 instead of 1); the issue does not report these.
- Non-integer or negative `n`.
- Whether other callers of `solve` in `sympy/concrete`, such as `telescopic`, lose conditions in the same way.
- SymPy versions other than 1.14.0 and master.

## Related issues

Listed in `cause.json`:

- **#29731**: the same bug with an extra factor `j`. The certificate is `-(j - 1)/(n - 1)`, and the value at `n = 1` is lost. Blocking conditional certificates makes the values at `n = 0..3` right.
- **#8077**: the same bug with factors `(n - k)**4` and `(n - k)**2`. The sum is expanded and `gosper_sum` returns `0` for each `(-1)**k*k**i*binomial(n, k)`. For `i = 1..4` this is wrong at every `n` from 1 to `i`. Blocking the certificates does not give a right answer here: the hypergeometric code that runs instead returns an expression with `zoo`. The evidence is therefore the term-by-term comparison.
- **#31288**, item S4 only: `Sum(k*r**(2*k), (k, 0, n))` is `nan` at `r = 1`. It shares step 1: the certificate has denominators `r**2 - 1` and `(r**2 - 1)**2`. It differs after that: the pole stays visible, and the check in `eval_sum_symbolic` handles only the first root, `r = -1`. This is a weaker link than the other two.

Considered and rejected:

- **#23156** (named by the reporter), `Sum(1/gamma(x), (x, 0, a))` wrong at `a = 0`: still wrong on master, but `gosper_term` returns `None` for it. The result comes from the hypergeometric code, so it is not a Gosper closed form.
- **#14129** (closed), `Sum(k*x**k, ...)` at `x = 1`: also a conditional certificate, but the pole stays visible, and #14132 fixed it. It gives right values on master.
- **#13902**, `Sum(binomial(2, k)*k**2, (k, 1, n))`: still wrong on master (2 instead of 6 for `n >= 2`), but `gosper_term` returns `None`.
- **#8016** (closed), `Sum(binomial(m, k)*binomial(m, n - k)*(-1)**k, (k, 0, n))`: `gosper_term` returns `None`.
- **#15838** (`nan` for a rational summand) and **#27786** (0 for a positive sum over all integers): no conditional certificate is involved. My runs of both were the same with such certificates blocked.
- **#12018** and **#25679**: a closed form is not found. Nothing wrong is returned.
- **#14142**, **#15458**, **#17784**, **#28892**, **#30652**: unnecessary convergence conditions on binomial sums, not a missing condition. Judged from the text.
- **#6033** (closed): `gosper_sum` returned `nan`, a visible failure at a limit. Judged from the text.
- **#19793**: a `TypeError` inside `gosper_normal`, before the system is solved. Judged from the text.
- **#19745**, **#19852**, **#20932**, **#23102**: non-integer limits, `nan` for an infinite sum, and numerical evaluation. Judged from the text.

PR #30747 (closed without merging) was written for #29731 and says that it also changes this sum, for the same reason.

### What I did not search

I listed every tracker item that mentions "gosper", the titles of open issues about sums or binomials, the titles of closed issues about sums that suggest a wrong result, and issues whose text has an alternating binomial sum. I read only those that looked relevant. I did not search the GitHub Discussions or mpmath's tracker, and I did not run every open issue about a wrong sum. #29673 (a wrong sum of binomial products) I read but did not run, so I cannot say whether it is related. In the long review issues I searched for sums and read only item S4 of #31288 in full. An issue that describes this bug without these words would have been missed.
