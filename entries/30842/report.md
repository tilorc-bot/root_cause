SymPy makes two branch errors while integrating `log(x)/(x+2)`. The Meijer G expansion takes the opposite boundary value of the dilogarithm, adding `2*pi*I/(x+2)` to the derivative. Expanding the coefficient `log(polar_lift(-2))` during cleanup adds another `2*pi*I/(x+2)`. The first error affects all 17 failing checks. The second affects 13 of them.

## From the integrand to two terms

I traced master at `3de2294ddce7`. In `sympy/integrals/integrals.py`, `Integral._eval_integral` calls `h = meijerint_indefinite(g, x)` (1342). In `sympy/integrals/meijerint.py`, `meijerint_indefinite` tries translations (1668–1672) including `a = -2` here.

```python
res = _meijerint_indefinite_1(f.subs(x, x + a), x)
if not res:
    continue
res = res.subs(x, x - a)
```

Write the six failing integrands as `log(x+s)/(m*x+b)`, and put `u = x+b/m`, `d = b/m-s`, `r = u/d`. The successful translation gives `log(u-d)/(m*u)`. All six have `d > 0` and `r > 1` at the test points.

In the same file, `_create_lookup_table` (195–197) splits the logarithm, and `_rewrite_single` (1509–1510) lifts the matched parameters.

```python
addi(log(t + a),
     constant(log(a)) + [(S.One, meijerg([1, 1], [], [1], [0], t/a))],
     True)
```

```python
subs_[fro] = unpolarify(polarify(to, lift=True),
                        exponents_only=True)
```

I logged `_rewrite1` and the inputs to `hyperexpand` in `_meijerint_indefinite_1`. Here `a` in the lookup is `-d`. For `d = 2`, the two G functions representing the constant have coefficient `C = log(-2*exp_polar(I*pi)) + I*pi`. Together their primitives contribute `C*log(u)` on the tested interval. The remaining G function has argument `u*exp_polar(-I*pi)/2`. Integrating it against `1/u` adds one upper 1 and one lower 0 (1728–1736).

```python
r = meijerg(
    list(g.an) + [1-rho], list(g.aother), list(g.bm), list(g.bother) + [-rho], t)
# ...
r = hyperexpand(r.subs(t, a*x**b), place=place)
```

Thus, up to a constant, the intended primitive is the sum of `C*log(u)` and `G(r*exp_polar(-I*pi))`, divided by `m`, where `G(w) = meijerg([1,1,1], [], [1], [0,0], w)`. The issue's standalone G has only **two** upper ones and a positive argument. Its expansion and the subsequent `unpolarify` both preserve its numerical value at x = 2.

## The dilogarithm on the cut

The lift of `-d` has angle `+pi`, so the ratio in the lookup has angle `-pi`. Approaching that angle from within the principal range puts the ratio just below `-r`. Thus the lookup represents `log(u-d)` as `log(d) + I*pi + log(1-r)`, with the last logarithm approached **below** the negative real axis. Its imaginary part must be `-pi` to cancel the `+pi`. Equivalently, the primitive of that last term against `du/u` is `-Li2(r+i0)`, since its derivative is `log(1-r-i0)/u`. SymPy's ordinary `-polylog(2, r)` for real `r > 1` takes the other side. Its derivative is `(log(r-1) + I*pi)/u`. For example, `polylog(1, 2).evalf()` gives `-3.14159265*I`.

In `sympy/simplify/hyperexpand.py`, `_meijergexpand.do_slater` initially restricts the equal-degree series to `cond = abs(z) < 1` (2274–2275). It forms the hypergeometric argument at 2297–2298.

```python
k = polar_lift(S.NegativeOne**(len(ap) - len(bm)))
harg = k*zfinal
```

Here `k = exp_polar(I*pi)` cancels the negative rotation. I traced the two Slater results at 2384. The expansion about zero was already `-polylog(2, u/2)`. The other was `pi**2/6 + log(2*exp_polar(I*pi)/u)**2/2 + polylog(2, 2*exp_polar(2*I*pi)/u)`. Their initial conditions were `Abs(z) < 1` and `1/Abs(z) < 1`. In `_meijergexpand` (2385–2396, 2433–2437) the following selection makes the first expression apply beyond its disk.

```python
if m.delta > 0 or \
    (m.delta == 0 and len(m.ap) == len(m.bq) and
        (re(m.nu) < -1) is not S.false and polar_lift(z0) == polar_lift(1)):
    # ...
    if cond1 is not False:
        cond1 = True
    if cond2 is not False:
        cond2 = True
# ...
w1 = weight(slater1, cond1)
w2 = weight(slater2, cond2)
if min(w1, w2) <= (0, 1, oo):
    if w1 < w2:
        return slater1
```

Here `delta = 1`, `place = None` and the weights were `(0, 0, 3)` and `(0, 0, 17)`. Analytic continuation from the disk does not guarantee that the ordinary polylogarithm on its cut encodes the required one-sided limit. The discrepancy is visible before the integrator's final `_my_unpolarify`.

I evaluated the unexpanded `G(-2 ± I*epsilon)` for epsilon `10**-5` and `10**-14`. From below it approached `-2.46740110027 - 2.17758609030*I`. From above it approached the conjugate. For `G(r*exp_polar(-I*pi))` followed by substitution of 2 for r, default `hyperexpand` and `place=0` gave the upper value. The expansion with `place=zoo` gave the lower value. At radius 1/2 the two limits and the default expansion agreed at `-0.582240526465`.

## The extra turn in the coefficient

In `sympy/functions/elementary/exponential.py`, `log.eval` (779–780, 791–793) handles a bare polar exponential directly. A negative numeric product reaches a different rule.

```python
elif isinstance(arg, exp_polar):
    return unpolarify(arg.exp)
# ...
if arg.is_number:
    if arg.is_negative:
        return pi * I + cls(-arg)
```

The lift of `-2` is `2*exp_polar(I*pi)`, whose `is_negative` is true. Extracting a sign leaves an ordinary minus sign **inside** the remaining logarithm alongside the polar rotation. The resulting `C` still evaluates numerically to `log(2) + I*pi`. But `_meijerint_indefinite_1._clean` in `meijerint.py` (1765) runs `res = expand_mul(cancel(res), deep=False)`. A stack trace from `log._eval_expand_log` showed `cancel` → `sring` → `_parallel_dict_from_expr` → `expr.expand()` (`sympy/polys/polytools.py:7849`, `rings.py:265`, `polyutils.py:384`). This expands even the inner log.

In `log._eval_expand_log` (894–907) the polar factor contributes `I*pi` and the ordinary negative coefficient leaves a further `log(-1)`.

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

I observed `log(-2*exp_polar(I*pi))` expand to `log(2) + 2*I*pi`. Both `cancel(C)` and `expand_log(C)` gave `log(2) + 3*I*pi`. Expanding `log(2*exp_polar(I*pi), evaluate=False)` gave `log(2) + I*pi`. For `d = 1` the bare exponential rule gives `I*pi` immediately, so this second error is absent.

## Which checks fail

For positive x, the observed branch of the main result reduces to `(log(2) + 3*I*pi)*log(x+2) - polylog(2, 1+x/2)`. The imaginary parts of the two derivatives add. Each error contributes `2*pi*I/(m*x+b)` to the derivative and `(2*pi*I/m)*log((3*m+b)/(m+b))` to the change from 1 to 3. In particular, for the main example the combined residual is `4*pi*I/(x+2)`, giving `4*pi*I/3`, `pi*I` and `4*pi*I/7` at 1, 2 and 5. The excess in both the endpoint difference and the definite integral is `4*pi*I*log(5/3)`, about `6.419224108*I`.

| Integrand | d | Failing checks | Contributions |
| --- | --- | --- | --- |
| `log(x)/(x+2)` | 2 | Three derivative points, positive symbol, forced Meijer G, endpoint difference, definite integral | Both |
| `log(x)/(x+3)` | 3 | Derivative and definite integral | Both |
| `log(x)/(2*x+1)` | 1/2 | Derivative and definite integral | Both |
| `log(x)/(3*x+4)` | 4/3 | Derivative and definite integral | Both |
| `log(x)/(x+1)` | 1 | Derivative and definite integral | Dilogarithm only |
| `log(x+1)/(x+2)` | 1 | Derivative and definite integral | Dilogarithm only |

I wrapped `meijerint_indefinite` and `Piecewise._intervals` during the six definite integrations. All used the same primitive calculation. Five returned non-piecewise primitives to `Integral.doit`, which evaluates the endpoints with `evalued = Add(*others)._eval_interval(x, a, b)` (`integrals.py:954`). For `2*x+1`, the piecewise interval analysis failed. In `sympy/functions/elementary/piecewise.py`, `Piecewise._eval_interval` (595–601) falls back to `return Integral(self.diff(x), (x, lo, hi))`. The resulting numerical quadrature integrates the derivative of the erroneous primitive.

I reran the unchanged script in fresh processes with two independent in-memory probes. For the coefficient I replaced the inner `log(-d*exp_polar(I*pi))` in the output of `_rewrite1` by `log(d)` (the two agree under `evalf`), retaining the outer `I*pi`. For the G term I requested the other Slater expansion (`place=zoo`) only for G functions with `an = (1, 1, 1)` and a factor `exp_polar(-I*pi)` in the argument.

| Probe | Failing checks out of 27 | Main derivative error at 2 | Imaginary part of main definite integral |
| --- | --- | --- | --- |
| Original | 17 | `pi*I` | 6.419224108 |
| Coefficient only | 17 | `pi*I/2` | 3.209612054 |
| Other expansion only | 13 | `pi*I/2` | 3.209612054 |
| Both | 0 | 0 within tolerance | 0 within tolerance |

These experiments cover positive real test points and the listed intervals. I did not establish a continuation for general complex inputs, test arbitrary symbolic shifts or the boundary at `u = 1`, bisect the history, or run the full SymPy suite.

## Related issues

I searched the local SymPy issue titles, bodies and comments for logarithms over linear factors, dilogarithm and `polylog` expressions, the G parameters, `hyperexpand`, logarithms involving `exp_polar` or `polar_lift`, and references to the closest reports. I treated a matching example in a comment as a separate part of its issue.

* **#13850, duplicate.** With positive x I ran `integrate(log(x)/(1+x), x)` and the definite version over [0, 1]. They returned `I*pi*log(x+1) - polylog(2, x+1)` and `-pi**2/12 + 2*I*pi*log(2)`. This is the very same `d = 1` example as in #30842. I observed `G(u*exp_polar(-I*pi))` in both calls. Selecting the other expansion for that term alone gave `-pi**2/12`, also obtained by integrating the geometric series for `1/(1+x)` against `log(x)`.
* **#15749, duplicate for comment 453302068 only.** I ran `Integral(expand(log(x)*apart(1/((x-1)*(x+1)))), (x, 0, 1)).doit()` and integrated its two terms separately. The first term `log(x)/(2*x-2)` gave `pi**2/12`. The second is exactly −1/2 times #13850's integrand. It gave `pi**2/24 - I*pi*log(2)` and was the only term with the negative rotation in the traced G argument. Selecting the other expansion for that term removed the entire excess, leaving `pi**2/8`. The original trigonometric examples in #15749 are unrelated. Neither duplicate exercises the extra turn in the coefficient.

### Candidates excluded

* **#28358** reports failure to find a primitive for `log(x+1)/(x*(x+1))`. On this master I observed a *different* failure for that input. Its result now contains the erroneous primitive from #13850 with a minus sign. The derivative error at 2 was `-2.094395102*I` and vanished with the other G expansion. The report itself shows an unevaluated integral, and its explicit partial-fraction workaround gave zero residual in my test. I excluded the reported lack of evaluation. **#30167** also concerns a missing substitution leading to this input.
* **#13853** concerns the old expansion of order-one polylogarithms. I got `-log(1-t)` from `expand_func(polylog(1,t))`. The error here is already in the primitive before differentiation. **#13792** concerns an unevaluated improper integral with denominator `1-x`. **#14075** reported an endpoint exception for that denominator. I got `-pi**2/6` for its integral and observed an unrotated G argument.
* **#11877** concerns a one-sided endpoint limit of a single logarithm. I got the real value `-0.846573590279973`. **#30404** still gave zero for the square-root times logarithm, but the G term I traced had upper parameters `(-1/2,1,1)`, an empty `bm` tuple and a positive rotation. Neither of the two terms identified here occurred. **#13681** concerns a singular G evaluation involving cancellation of divergent terms, and **#17109** concerns numerical evaluation of a `NonElementaryIntegral`.
* **#25123** concerns the sign of a trigonometric expression in an inverse-square argument. **#26525** concerns singular gamma and hypergeometric factors after parameter substitution. **#31283 H2, H3 and H5** involve other function bases, numeric complex lifts or unevaluable roots of unity. **#31287 G1, G3 and G5** involve a radical table entry, an exponential integral entry and a symbolic Fourier coefficient respectively. None supplies evidence for the dilogarithm boundary choice or the expansion of the lifted log coefficient here.
* **#6255** and **#13912** discuss polar notation and semantics. **#8404**, **#14055** and **#29673** concern summation with polar factors. **#28042** concerns equality to 1 at a root of unity. I found no matching branch calculation in these reports.

I did not search pull requests, discussions, images or mpmath's tracker. I did not rerun every excluded case or check versions contemporary with the older reports.
