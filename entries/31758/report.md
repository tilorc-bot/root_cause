# SymPy #31758 — Direction lost inside the exponential

All five failures have one cause. When computing the leading term of an exponential, SymPy evaluates the exponent's leading term with the default direction even on a left approach. For these exponents the default gives the right-hand value. The two-sided failures follow because the two one-sided computations then agree.

## Where the direction changes

Line numbers refer to master `3de2294ddc`. In `sympy/series/limits.py`, `Limit.doit` maps `'-'` to `S.NegativeOne` and `'+'` to `S.One` (274–278). The failing one-sided calls take the path through lines 348–351.

```python
newe = e.subs(z, z + z0)
newz = z
try:
    coeff, ex = newe.leadterm(newz, cdir=cdir)
```

In `sympy/core/expr.py`, `Expr.leadterm` passes the direction to `self.as_leading_term(x, logx=logx, cdir=cdir)` (3590). That method passes it to the expression's evaluator (3553). In `sympy/functions/elementary/exponential.py`, `exp._eval_as_leading_term` receives the direction, but the nested call at 552 omits it (550–553).

```python
def _eval_as_leading_term(self, x, logx, cdir):
    from sympy.calculus.util import AccumBounds
    arg = self.args[0].cancel().as_leading_term(x, logx=logx)
    arg0 = arg.subs(x, 0)
```

The nested call therefore uses the default in `sympy/core/expr.py` (3523).

```python
def as_leading_term(self, *symbols, logx=None, cdir=0):
```

For `atan(1/x)`, substituting zero into the reciprocal gives `zoo`. The branch in `atan._eval_as_leading_term` (`sympy/functions/elementary/trigonometric.py`, 2867–2868) evaluates the logarithmic rewrite with that new direction.

```python
if x0 in (-S.ImaginaryUnit, S.ImaginaryUnit, S.ComplexInfinity):
    return self.rewrite(log)._eval_as_leading_term(x, logx=logx, cdir=cdir).expand()
```

For `floor(x)`, `floor._eval_as_leading_term` explicitly interprets zero as a positive direction at an integer (`sympy/functions/elementary/integers.py`, 186–191).

```python
if arg0 == r:
    ndir = arg.dir(x, cdir=cdir if cdir != 0 else 1)
    if ndir.is_negative:
        return r - 1
    elif ndir.is_positive:
        return r
```

In all three left-hand failures the resulting `arg0` is a finite constant. The only subsequent use of `cdir` in the exponential evaluator is inside the `AccumBounds` branch, which these calls skip. Lines 567–568 return the exponential of that constant.

```python
if arg0.is_infinite is False:
    return exp(arg0)
```

## Experiments and check results

I traced `Limit.doit` and the leading-term evaluators with `sys.settrace`, clearing SymPy's cache before each top-level call. For the two-sided calls at zero I saw `exp` receive first `1`, then `-1`. Both requests used the same default-direction inner call, whose result could be cached. Running the left calls alone with a cold cache gave the same errors. At one, the shift in `Limit.doit` produced `exp(floor(x) + 1)`.

I also evaluated `g.cancel().as_leading_term(x, cdir=d)` directly for each shifted exponent and compared it with `exp(g).leadterm(x, cdir=-1)`. Cancellation left these exponents unchanged.

| Left-hand check | Shifted exponent `g` | `d=-1` | `d=0` | `d=1` | Actual outer pair on the left |
|---|---|---|---|---|---|
| `exp atan reciprocal left at zero` | `atan(1/x)` | `-pi/2` | `pi/2` | `pi/2` | `(exp(pi/2), 0)` |
| `exp floor left at zero` | `floor(x)` | `-1` | `0` | `0` | `(1, 0)` |
| `exp floor left at one` | `floor(x) + 1` | `0` | `1` | `1` | `(E, 0)` |

The trace reached `elif ex == 0: return coeff` in `Limit.doit` (374–375) in each case. This explains the direct returns without a fallback algorithm. The controls `atan(1/x**2)` and `floor(x + 1/2)` gave `pi/2` and `0` respectively for all three directions, so the omission has no visible effect there.

For `exp atan reciprocal two-sided at zero` and `exp floor two-sided at zero`, I observed equal pairs of values, respectively `exp(pi/2)` on both sides and `1` on both sides. In `Limit.doit` (229–236, intervening unevaluated-limit handling omitted), this ends the computation before the unequal-limit `ValueError` at 239.

```python
if str(dir) == '+-':
    r = limit(e, z, z0, dir='+')
    l = limit(e, z, z0, dir='-')
    # ...
    if r == l:
        return l
```

To isolate the effect, I wrapped `Expr.as_leading_term` in memory and varied only the direction of calls from line 552. I ran the unchanged `repro.py` in separate processes. Logging alone reproduced all five failures. Using the direction observed in the calling frame made all 15 checks pass, including the two expected exceptions. Forcing `-1` regardless of the caller made all three left checks pass but broke both right checks at zero. Both two-sided calls then returned the left values. This reversal isolates the choice of side at the nested call.

I did not test complex paths, arbitrary compositions, or the full SymPy suite.

## Related issues

I found no other issue with evidence of the same cause. I searched SymPy issue titles, bodies and comments for exponential leading-term calls, `cdir`, references to #31758, directional limits, and combinations of exponentials or powers with inverse trig and integer-part functions. I also followed the reference to #18473 in the evaluator. The closest candidates were as follows.

- **#31282 L8** also reaches line 552 on a left approach. For `limit(exp(sin(1/x) - 1), x, 0, '-')`, all three inner directions gave `AccumBounds(-2, 0)`. I traced the wrong result `AccumBounds(1, exp(2))` to line 563, `return exp(-arg0)`. It persisted with the caller's direction. **L13** still raised `NotImplementedError` for `exp(-x*atan(2))` at infinity in both runs. The angle is constant and the transformed exponent has a pole. **L17** concerns unequal results involving unevaluated or invalid limits, whereas both results here are equal finite numbers.
- **#23751** explicitly discusses direction in this evaluator. I ran `limit((sin(x)**2)**(1/x), x, -oo)` on the cited revision `b1d380083e`. Even with the inner direction set to `-1`, the leading term was `x*AccumBounds(-oo, 0)`, substitution at zero gave `AccumBounds(-oo, 0)`, and the result stayed `AccumBounds(0, 1)`. The sign of the factor `x` is lost on substitution. Master returned `AccumBounds(1, oo)` with either setting. For **#18473**, `cos(x)**(1/x)` at positive infinity gave an unevaluated limit on both revisions under both settings. On the older revision the inner result was `nan` even with explicit positive direction.
- **#30581** gave `1` for `exp(LambertW(x))` at infinity under both settings. The inner leading term of `LambertW(1/x)` was `LambertW(zoo)` for all three directions. The exponential evaluator reached `PoleError` at 569, bypassing the finite return.
- **#4615** and **#27109** (also **#31281 Z13**) involve divergent exponents. I got `PoleError` for the leading term of `exp((x+1)/x**2)` and during the series of `2*erf(x)` at infinity for positive `x`. The outer direction was already zero in those calls. **#24386** returned `A` for the shifted sigmoid at negative infinity in both runs. Its comment about `exp(1/x)` concerns a pole, and I got the same inner term `1/x` for every direction.
- **#28975**, **#28130** and **#23231** concern powers with unbounded exponents. I got `0` for `2**(1/x)` at zero from the left and `2**x` at negative infinity, and `-1` for the ratio of the difference and sum of `2**x` and `2**(-x)` at negative infinity. The transformed exponents are signed multiples of `1/x` and the direction experiment changed none of these results.
- **#14313** and **#27773** mention `Sum(S.Half**floor(n/2), (n, 1, oo)).is_convergent()`. It returned `True` under both settings, with no negative direction entering the exponential evaluator. The positive-integer `floor(n/2)` limit in #27773 returned `oo` without entering it.
- **#4130**, **#4148**, **#14355** and **#25230** concern bare floor or modular jumps. I got `0` for the right limits of `floor(x)` and `floor(sin(x))` and the two-sided limit of `floor(sin(x)/x)` at zero, and `3` for `Mod(x, 3)` at three from the left. None reached line 552. The same was true of the left limits of **#6270**'s reciprocal at two, **#22220**'s reduced log difference at pi and **#27551**'s reciprocal square-root expression at one.
- **#25582** reverses the composition. I got `pi/2` for `atan(exp(x))` at infinity with outer exponential direction zero and inner term `1/x` after inversion. **#25847**'s `atan(sin(x)/x)` leading term and **#28360**'s tangent quotient gave `pi/4` and `1/k` respectively without entering the exponential evaluator.

I did not search mpmath, pull requests, discussions or external attachments. I tested selected examples from the candidate issues, not every variant or historical version. The search may miss expressions rewritten internally to exponentials without an explicit clue in the issue text.
