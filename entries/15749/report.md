SymPy makes two different errors on the logarithmic integral in the comments. For the expanded partial fractions it uses the wrong boundary value of a dilogarithm. For the original quotient it evaluates two pieces of the antiderivative separately at zero, losing the cancellation of their divergent logarithms.

I traced master at `3de2294ddc` with wrappers around the integration routines and inspected the local variables in `_meijergexpand`. The three trigonometric examples in the issue body all finished locally with the documented unevaluated result. All four failing checks concern the comments.

## Expanded partial fractions, denominator x + 1 and interior interval

Write `Li2(t) = polylog(2, t)`. The expanded integrand is

    log(x)/(2*x - 2) - log(x)/(2*x + 2)

I integrated the two unscaled terms separately on [0, 1]. The denominator `x - 1` gave the correct π²/6. The denominator `x + 1` gave −π²/12 + 2πi log(2). That second term accounts for the entire error of −πi log(2) after multiplication by −1/2.

### Where the branch changes

In `sympy/integrals/integrals.py`, `Integral._eval_integral` calls `h = meijerint_indefinite(g, x)` (1342). In `sympy/integrals/meijerint.py`, `meijerint_indefinite` shifts the variable and later shifts it back (1668–1672).

```python
res = _meijerint_indefinite_1(f.subs(x, x + a), x)
if not res:
    continue
res = res.subs(x, x - a)
```

For the plus denominator I observed `a = -1`, giving `log(y - 1)/y` with `y = x + 1`. The logarithm rule in `_create_lookup_table` (195–197) is

```python
addi(log(t + a),
     constant(log(a)) + [(S.One, meijerg([1, 1], [], [1], [0], t/a))],
     True)
```

Calling `_rewrite1(log(y-1)/y, y)` showed a constant contribution of iπ divided by y and a G-function with argument `y*exp_polar(-I*pi)`. For y > 1 this represents iπ plus the **lower** boundary value of log(1 − y), whose imaginary part is −π. These signs agree with the real integrand. After integrating the G-function, `_meijerint_indefinite_1` calls (1736)

```python
r = hyperexpand(r.subs(t, a*x**b), place=place)
```

The call I recorded had `place=None` and input

```python
G = meijerg([1, 1, 1], [], [1], [0, 0], y*exp_polar(-I*pi))
```

In `sympy/simplify/hyperexpand.py`, `_meijergexpand.do_slater` initially restricts the expansion at zero to `abs(z) < 1` (2274–2275). At 2297–2298 it forms

```python
k = polar_lift(S.NegativeOne**(len(ap) - len(bm)))
harg = k*zfinal
```

Here the two polar factors cancel. I saw `harg = y` and `hyp = -polylog(2, y)`. This is valid inside the unit disk. The enclosing `_meijergexpand` then drops the domain tests on the strength of analytic continuation (2385–2396, excerpt).

```python
if m.delta > 0 or \
    (m.delta == 0 and len(m.ap) == len(m.bq) and
        (re(m.nu) < -1) is not S.false and polar_lift(z0) == polar_lift(1)):
    # ...
    if cond1 is not False:
        cond1 = True
    if cond2 is not False:
        cond2 = True
```

I observed `delta = 1`. Both tests became true, and the weights for the expansions at zero and infinity were respectively `(0, 0, 2)` and `(0, 0, 15)`. Lines 2435–2437 select the shorter expression.

```python
if min(w1, w2) <= (0, 1, oo):
    if w1 < w2:
        return slater1
```

Analytic continuation through the open sector does not identify the two boundary values on the cut. Approaching the G argument at angle −π from inside the sector makes `harg` approach y from **above**. At real y > 1, SymPy's `Li2(y)` takes the value from **below**. The error is already present in `hyperexpand(G)`, before subsequent cleanup in the integrator.

### Independent tests

* At y = 2, `hyperexpand(G)` gave −2.4674011 **+** 2.1775861i. With `place=zoo`, the other expansion gave −2.4674011 **−** 2.1775861i. I evaluated the same G in mpmath at radii 2 and 1/2 and angles ±(π − 10⁻¹⁵) with 35 digits. At radius 2 the negative angle gave the latter value and the positive angle the former. At 1/2 both agreed with −0.58224053 to the displayed precision.
* The returned primitive is `I*pi*log(y) - Li2(y)`. Differentiating and applying `expand_func` gave `(I*pi + log(1-y))/y`. For y > 1 the excess derivative is 2πi/y. Thus the expanded integral on [a, b] has excess −πi log((1+b)/(1+a)). On [1/3, 1/2] this predicts −0.3700263195356i, exactly the observed imaginary part to 13 digits.
* In a diagnostic run confined to y > 1 and its limit at 1, I substituted the opposite boundary value for just this G expansion, subtracting `2*I*pi*log(y)` from `-Li2(y)`. The plus denominator then gave −π²/12, the expanded integral gave π²/8 and the interior interval gave 0.17770418846189 with zero imaginary part to numerical precision.

## Original quotient

For `log(x)/(x**2 - 1)` the direct Meijer G attempt returned no primitive. I recorded `manualintegrate` returning the integration-by-parts expression

    log(x)*(log(x-1) - log(x+1))/2
    - Integral(log(x-1)/x, x)/2 + Integral(log(x+1)/x, x)/2

`Integral._eval_integral` retries the remaining integrals with `arg.doit(**new_eval_kwargs)` (integrals.py, 1351–1369). Here the same G expansion has argument magnitude **x < 1** throughout the open interval. Its dilogarithm is correct there. The returned primitive has an ordinary part A and a `Piecewise` term with active branch B on (0, 1).

    A = log(x)*(log(x-1) - log(x+1))/2 - Li2(x*exp_polar(I*pi))/2
    B = Li2(x)/2 - I*pi*log(x)/2

Since `log(x-1) = log(1-x) + I*pi`, the singular imaginary terms cancel identically. The combined primitive tends to zero at 0 and π²/8 at 1. But `Integral.doit` groups terms by type (946–950) and takes two separate interval differences (954–956).

```python
elif any(isinstance(g, Piecewise)
         for g in Mul.make_args(f)):
    piecewises.append(piecewise_fold(f))
else:
    others.append(f)
```

```python
evalued = Add(*others)._eval_interval(x, a, b)
evalued_pw = piecewise_fold(Add(*piecewises))._eval_interval(x, a, b)
function = uneval + evalued + evalued_pw
```

Calling `_eval_interval` separately gave `pi**2/24 + oo*I` for A and `pi**2/12 - oo*I` for B. These differences cannot be added as finite integrals. Calling it on A + B gave π²/8. In a separate run I intercepted only the primitive for `log(x-1)/x` and returned its active branch on this interval. The original `integrate` call then produced π²/8.

The unevaluated remainder in the actual output comes from the guard on B, `(x < 1) | (1/x < 1)`. `Integral.doit` uses a positive dummy here (749–750). For that dummy, `_solve_inequality(1/x < 1, x)` returned `1 < x`. In `sympy/functions/elementary/piecewise.py`, `Piecewise._intervals` rejects this solved condition because x is on the right (672–674).

```python
if rv.args[0] != sym or sym in free:
    return False, 'Unable to solve relational %s for %s.' % (r, sym)
```

I got `(False, False)` from `_intervals`. Consequently `Piecewise._eval_interval` (595–601) takes its fallback

```python
return Integral(self.diff(x), (x, lo, hi))  # unevaluated
```

This leaves the divergent derivative of B under an integral next to the explicit positive imaginary infinity from A. Replacing just the guard by `x > 1` let the interval calculation finish but exposed the opposite infinity, confirming that the split itself loses the cancellation.

## Related issues

I searched the local SymPy issue titles, bodies and comments for references to #15749 and #13850, log quotients, polylogarithms, Meijer G branch cuts and Slater expansions. I also searched for divergent terms, `evalued_pw`, `_eval_interval`, `_intervals` and `_solve_inequality` in connection with piecewise integration.

* **#13850 is a duplicate of the plus-denominator failure.** With its positive symbol, I ran both the indefinite and [0, 1] integrals of `log(x)/(1+x)`. The same G expansion gave derivative residual `2*I*pi/(x+1)` and integral error `2*I*pi*log(2)`. This is exactly the term isolated from comment 453302068.
* **#30842 contains both a duplicate and a partial match.** Its scope examples `log(x)/(x+1)` and `log(x+1)/(x+2)` differ by translation. I observed the same unit-scale G expansion and the boundary-value experiment removed the full imaginary error in both, testing the latter on [1, 3].
* **#30842's scaled examples share this cause but have another error.** For `log(x)/(x+2)` I reproduced a derivative error of πi at x = 2 and an imaginary part of 6.41922411 on [1, 3]. I traced the same expansion with y replaced by (x+2)/2. Changing only its boundary value halved that imaginary part to 3.20961205. The coefficient of `log(x+2)` also contains 3πi where the shifted constant contributes only πi. I saw `log(-2*exp_polar(I*pi)) + I*pi` in the rewrite and `log(2) + 3*I*pi` after cleanup. The same experiment halved the imaginary parts for `log(x)/(x+3)` and `log(x)/(2*x+1)` on [1, 3]. The branch error alone does not account for these reports.

### Candidates excluded

* #7051 and #15730 concern unevaluated trigonometric integrals. #23397 cites #15749 for unevaluated absolute values. None reports either logarithmic failure.
* #13853 concerns the expansion of `polylog(1, x)`, which I found now gives `-log(1-x)`. #14075 reported an endpoint exception for the opposite denominator. Its integral now gives −π²/6. #28358 concerns missing evaluation and a polar argument for `log(1+x)/x`, whose dilogarithm argument is negative on the positive axis.
* #11877 involved the direction of an endpoint limit and now gave me −0.846573590279973. #14400 crosses an actual pole. #9483 concerns a Fourier transform with a complex parameter and a restricted domain.
* #22126 and #25123 concern signs of powers or roots. #26525 reports singular parameters and sign changes in other hypergeometric expansions. #31283 H5 retains polar roots of unity during numerical evaluation. I found no evidence of the specific dilogarithm boundary error in those reports or in the collection of Meijer G examples in #30430.
* #30404 gave me a zero branch for a shifted radical on (0, 1). #29792 and #31287 I1 involve sign assumptions on a shifted variable. Here the problematic shift y = x + 1 preserves positivity.
* #22139 looked close because of `x/z <= 1`. With positive z I observed `_solve_inequality` raise `NotImplementedError` before the operand-order test. #14052 concerns a replaced default, #25656 an empty conjunction and #31275 V83 missing periodic intervals.
* #2708 splits unevaluated bounds. #13582 concerns undefined endpoint substitutions. #11922 concerns the autocorrelation of two bounded piecewise factors. #20781 and #20782 concern step functions with floating-point boundaries. #29064 reaches the same interval code but reports a hang on triangular functions. I found no evidence of separate divergent limits cancelling in those cases.
* #17109 concerns numerical evaluation of a `NonElementaryIntegral`. Direct numerical evaluation of the original definite integral works here.

I did not exhaustively test the search hits, search mpmath's tracker or examine historical versions. I did not test SymPy Live, general complex paths or all parameter values, or trace the extra scale-dependent error in #30842 beyond the observations above.
