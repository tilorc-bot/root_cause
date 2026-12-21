# Two branch errors in the primitive of log(x)/(x+2)

SymPy takes the wrong boundary value of a dilogarithm when expanding the integrated Meijer G function. Later, logarithm expansion during polynomial cancellation adds a spurious `2*pi*I` to the coefficient of `log(x+2)`. For `log(x)/(x+2)` each error contributes `2*pi*I/(x+2)` to the derivative. Their sum explains both the residual `pi*I` at 2 and the imaginary part `4*pi*log(5/3)` of the integral from 1 to 3.

## Path through the integrator

I traced master `3de2294ddc` with Python line tracing and wrappers around the integration and expansion functions. In `sympy/integrals/integrals.py`, `Integral._eval_integral` calls `h = meijerint_indefinite(g, x)` (1342). In `sympy/integrals/meijerint.py`, `meijerint_indefinite` tries shifts and reverses the successful one (1668–1672).

```python
res = _meijerint_indefinite_1(f.subs(x, x + a), x)
if not res:
    continue
res = res.subs(x, x - a)
```

Write the tested integrands as `log(x+s)/(m*x+b)`. Put `u = x+b/m`, `d = b/m-s` and `t = u/d`. In every failing case the successful shifted input was `log(u-d)/(m*u)`, with `d > 0` and `t > 1` at the test points. For the main case this is `log(u-2)/u`. The same shift succeeded for the positive symbol and with `meijerg=True`.

The log entry in `_create_lookup_table` (195–197) and parameter lifting in `_rewrite_single` (1509–1510) give two contributions.

```python
addi(log(t + a),
     constant(log(a)) + [(S.One, meijerg([1, 1], [], [1], [0], t/a))],
     True)
```
```python
subs_[fro] = unpolarify(polarify(to, lift=True),
                        exponents_only=True)
```

Here the table's `t` matches `u`, and `a` becomes `d*exp_polar(I*pi)`. I inspected `_rewrite_single(log(u-2), u)`. The first two G terms represent the same constant on complementary intervals, with coefficient `C = log(polar_lift(-2))`. The third is the G representation of `log(1+z)` at `z = t*exp_polar(-I*pi)`. For `u>d>0`, continuing clockwise to angle `-pi` approaches the negative axis from below, following the circle convention in `doc/src/modules/integrals/g-functions.rst` (73–76). Thus `log(1+z) = log(t-1)-I*pi` cancels the imaginary part of `C = log(d)+I*pi`. Expanding that third G **before** integration gave exactly this branch for `t>1`.

## The integrated G takes the other boundary value

In `_meijerint_indefinite_1` (1710, 1728–1729, 1736), `rho = 0` for the factor `1/u`.

```python
r = meijerg(
    list(g.an) + [1-rho], list(g.aother), list(g.bm), list(g.bother) + [-rho], t)
# ...
r = hyperexpand(r.subs(t, a*x**b), place=place)
```

The call I recorded, using the notation above, was

```python
G = meijerg([1, 1, 1], [], [1], [0, 0], t*exp_polar(-I*pi))
hyperexpand(G)  # -polylog(2, t)
```

The issue's standalone example has only **two** upper ones and a different argument. It expands through `Ei` and agrees numerically at the checked point.

In `sympy/simplify/hyperexpand.py`, `_meijergexpand.do_slater` forms the expansion about zero (2297–2303).

```python
k = polar_lift(S.NegativeOne**(len(ap) - len(bm)))
harg = k*zfinal
# ...
premult = (t/k)**bh
hyp = _hyperexpand(Hyper_Function(nap, nbq), harg, ops,
                   t, premult, bh, rewrite=None)
```

I saw `k = exp_polar(I*pi)` cancel the negative half-turn, giving `harg = u/2` in the main case. The `[1,1,1], [2,2]` hypergeometric function went through `try_lerchphi` (2042–2043) with formula `polylog(2, z)/z`. The result at line 2059 before `powdenest` was `exp_polar(-I*pi)*polylog(2, u*exp_polar(0)/2)`. No indication of the side of the cut at 1 survives.

The series initially has condition `abs(z) < 1` (2274–2275). In `_meijergexpand` (2384–2396, 2433–2439) the positive delta of this G permits analytic continuation. The code treats the resulting expression as valid throughout and chooses the shorter expansion.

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
```python
if w1 < w2:
    return slater1
```

I recorded `delta = 1`, both conditions true and weights `(0,0,3)` and `(0,0,17)` for the main case. Continuing the series to the specified side of the cut matters here. As `z` approaches `-t` from below, `-z` approaches `t` from above. But ordinary `-polylog(2,t)` uses the value from below on `t>1`. Its derivative with respect to `u` is `log(1-t)/u = (log(t-1)+I*pi)/u`. Subtracting the required `(log(t-1)-I*pi)/u` leaves `2*pi*I/u`.

I evaluated the three-upper-one G at `-2 ± 2*10**(-12)*I`. The values were approximately `-2.46740110027 ± 2.17758609030*I`. The default expansion at `t=2` gives the positive imaginary part. The independent expansion obtained with `place=zoo` gives the negative one, as required by the lower approach to `-2`. At `t=1/2` the two approaches agree in the limit. I used off-axis probes because direct `evalf` of the G at the exact polar angle `-pi` also gave the positive imaginary part. The logarithm identity and one-sided limits determine the needed value independently.

## A second full turn from expanding the coefficient

For `d=2`, `2*exp_polar(I*pi)` has `is_negative == True`. In `sympy/functions/elementary/exponential.py`, `log.eval` (779–780, 791–793) distinguishes a bare polar exponential from a numerical product.

```python
elif isinstance(arg, exp_polar):
    return unpolarify(arg.exp)
# ...
if arg.is_number:
    if arg.is_negative:
        return pi * I + cls(-arg)
```

This leaves `C = I*pi + log(-2*exp_polar(I*pi))`. Its numerical value is still `log(2)+I*pi`. But the sign extraction has introduced a negative ordinary factor inside the remaining logarithm. The product rule in `log._eval_expand_log` (891–907) splits off the polar exponential and retains another minus sign.

```python
if force or x.is_positive or x.is_polar:
    a = self.func(x)
    # ...
elif x.is_negative:
    a = self.func(-x)
    expr.append(a)
    nonpos.append(S.NegativeOne)
# ...
return Add(*expr) + log(Mul(*nonpos))
```

The polar factor contributes `I*pi` and `log(-1)` contributes another `I*pi`. I got `log(2)+3*I*pi` from `expand_log(C)` without forcing expansion. A stack trace put the call in `_meijerint_indefinite_1._clean` in `meijerint.py` (1765, 1772).

```python
res = expand_mul(cancel(res), deep=False)
# ...
e = _my_unpolarify(_clean(e))
```

Specifically, `cancel` calls `sring`, whose `_parallel_dict_from_expr` calls `expr.expand()` (`sympy/polys/polyutils.py:384`). Even `cancel(C*log(u))` produces the wrong coefficient. `unpolarify(C)` alone left it unchanged. I repeated this for `d = 3, 1/2, 2/3` and saw the same extra turn. For `d=1` the bare exponential evaluates directly to `I*pi`, leaving no product to split.

## Which checks fail and how the errors combine

On the tested interval, the returned primitive reduces up to a constant to `(C_expanded*log(u) - polylog(2,t))/m`. Each of the two errors contributes one unit of `2*pi*I/(m*x+b)` to the derivative and `(2*pi*I/m)*log((3*m+b)/(m+b))` to the change from 1 to 3.

| Failing checks | d | G boundary error | Log expansion error |
| --- | --- | --- | --- |
| Main derivative at 1, 2 and 5, definite integral, endpoint difference, positive symbol and forced Meijer G | 2 | yes | yes |
| Derivative and definite integral for denominator `x+1` or numerator `log(x+1)` | 1 | yes | no |
| Derivative and definite integral for denominators `x+3`, `2*x+1`, `3*x+2` | 3, 1/2, 2/3 respectively | yes | yes |

`Integral.doit` in `sympy/integrals/integrals.py` (954–956) evaluates the primitive between limits. For the two scaled denominators I observed `Piecewise._intervals` return failure. `Piecewise._eval_interval` in `sympy/functions/elementary/piecewise.py:601` then uses `return Integral(self.diff(x), (x, lo, hi))`. Thus even the unevaluated integral passed to `evalf` contains the erroneous derivative. All six definite values agreed with the corresponding endpoint differences and differed from independent mpmath quadrature by the amounts above.

I repeated the integrations in separate processes with two temporary diagnostic substitutions, individually and together. For the specific G above I supplied the opposite boundary value by subtracting `2*pi*I*log(t)` on the tested range. For the inner `log(-d*exp_polar(I*pi))` I supplied its observed pre-expansion value `log(d)`. Either substitution alone halved the main residual and reduced the imaginary part over [1, 3] from 6.41922410755 to 3.20961205378. Only the G substitution affected the `d=1` group. Together they removed all 17 discrepancies to within `1e-12`. Independently, selecting the existing `place=zoo` expansion for that G alone gave zero residual at 2 for denominator `x+1` and `1.57079632679*I` for `x+2`.

The checks with `log(x+2)` and `log(x+3)` in the numerator avoid the negative shift inside the log. The quadratic control was unevaluated. I did not establish behavior for general complex parameters, intervals crossing singularities, or the separate numerical evaluation of G at exact polar boundaries. I did not run the full test suite.

## Related issues

I searched SymPy and mpmath issue titles, bodies and comments for log quotients, dilogarithms, `polylog`, polar factors, Meijer G expansions, branch errors and references to #30842 and #13850. Searching for `I*pi*log(2)` also catches an example buried in an unrelated discussion. I counted only failures reported in the issues or comments.

* **#13850** shares the G boundary error. With positive `p`, I ran `integrate(log(p)/(1+p), p)` and the definite version from 0 to 1. The primitive was `I*pi*log(p+1)-polylog(2,p+1)`, with derivative residual `pi*I` at 1. The definite result was `-pi**2/12 + 2*I*pi*log(2)`. The trace showed `log(p-1)/p` and exactly the same G expansion with `d=1`. Changing only the G boundary value gave `-pi**2/12`, also the integral obtained by integrating the alternating geometric series against `log(p)`.
* **#15749**, comment 453302068 only. I ran `Integral(expand(log(x)*apart(1/((x-1)*(x+1)))), (x,0,1)).doit()` and integrated its two terms separately. The `x-1` term gave `pi**2/12`. The `-log(x)/(2*x+2)` term reached the same `d=1` expansion and gave `pi**2/24 - I*pi*log(2)`. The G substitution alone changed the total from `pi**2/8 - I*pi*log(2)` to `pi**2/8`. This attribution excludes the original trigonometric examples and the unsplit integral.

### Cases excluded

* **#28358** is a distinction between versions. I ran `integrate(log(x+1)/(x*(x+1)))` on `c30608a22d` from the day of the report. It stayed unevaluated as reported, with no successful `_meijerint_indefinite_1` call. On today's master the same input now uses a negative copy of #13850's primitive. The residual at 2 was `-2.09439510239*I` and vanished with the G substitution. This new wrong answer shares the mechanism, but it does not explain the reported lack of evaluation.
* **#30167** and **#30136** still left all or part of their exponential integrals unevaluated in my runs. Neither reached the offending expansion. **#13792** likewise left the reciprocal-log example unevaluated. **#17109** concerns numerical dispatch for a `NonElementaryIntegral`.
* **#14075** reported an interval-evaluation exception and **#6603** a leftover polar argument at unity. Running their integrals on master gave `-pi**2/6` in both cases. **#13853** concerns the old expansion of order one. I obtained `-log(1-z)` from `expand_func(polylog(1,z))`. The error here is visible in the order-two values before differentiation.
* **#23337** involves a divergent endpoint of a rational integral. **#9483** discusses the boundary of `Chi` in a Fourier transform. **#22126** and **#25123** involve square-root signs, and **#30484** an algebraic integrand with a full-turn G argument. I found no evidence of either of the two operations here causing those results.
* **#6255** concerns reintroduced polar notation, **#13912** the meaning of `arg`, `re` and `im` on polar numbers, and **#26525** a different G with half-integer parameters. **#31283** H2 and H5 involve incomplete gamma or Ei formulas and fractional Lerch parameters respectively. **#31287** G1, G3 and G5 concern radical, Ei and oscillatory rewrites. Their shared use of polar arithmetic is insufficient evidence of the same failure.

For the last two groups I compared the examples and discussion in the tracker. I did not rerun every candidate, inspect images or external links, search all equivalent algebraic forms, or bisect historical changes.
