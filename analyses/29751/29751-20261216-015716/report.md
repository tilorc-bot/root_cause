SymPy's Meijer G integrator shifts the origin to 1 and uses a square-root branch valid for `x > 1` throughout `0 < x < 1`. The selected antiderivative differentiates to the negative of the integrand in all four failing checks.

## Where the sign changes

On master (`3de2294ddc`), `Integral.doit` in `sympy/integrals/integrals.py` gives the integration variable a sign based on its limits (lines 749–750, 757–761).

```python
if all(i.is_nonnegative for i in l) and not x.is_nonnegative:
    d = Dummy(positive=True)
```

For these finite bounds it seeks an antiderivative. I traced the call at line 1342 in `Integral._eval_integral`, `h = meijerint_indefinite(g, x)`, and the subsequent endpoint evaluation at line 954, `evalued = Add(*others)._eval_interval(x, a, b)`.

In `sympy/integrals/meijerint.py`, `meijerint_indefinite` tries both zeros of the linear factors, 0 and 1 (lines 1668–1676, 1686–1687).

```python
for a in sorted(_find_splitting_points(f, x) | {S.Zero}, key=default_sort_key):
    res = _meijerint_indefinite_1(f.subs(x, x + a), x)
    if not res:
        continue
    res = res.subs(x, x - a)
    if _has(res, hyper, meijerg):
        results.append(res)
    else:
        return res
# ...
if results:
    return next(ordered(results))
```

Write the original integrand as `x**p * (1-x)**q` and call the shifted variable `t = x-1`. Line 1669 reuses the positive dummy for `t`. With `a = 1`, even before the helper runs, `f.subs(x, x+1)` has therefore evaluated `(-t)**q` as follows.

| q | Factor passed to the helper | After substituting t = x−1 on 0 < x < 1 |
|---|---|---|
| 1/2 | `I*sqrt(t)` | `-sqrt(1-x)` |
| −1/2 | `-I/sqrt(t)` | `-1/sqrt(1-x)` |

The principal square root of a negative real `t` is `I*sqrt(-t)`. The second factor of `I` accounts for the sign. More generally, separating `(-t)**q` into `(-1)**q * t**q` introduces a factor of `exp(2*pi*I*q)` for negative `t`. Substitution back at line 1672 carries no restriction to positive `t`.

There is a second way to reach the same split. I repeated the shift with an unrestricted dummy and with a negative dummy. Now `sqrt(-t)` survived substitution, but `_rewrite1` called `_split_mul` in the same file (lines 454–461).

```python
if t == (x,):
    po *= x**a.exp
    fac *= unpolarify(polarify(c**a.exp, subs=False))
    continue
```

Here the code's local `t` is a tuple of factors. For coefficient `c = -1` this separates the power without checking its branch. I obtained the identical shifted primitive for all three dummy assumptions in each failure. In the actual definite calls the sign choice was already visible at entry to `_meijerint_indefinite_1`.

## Experiments on the eight checks

I logged the inputs and outputs of `_split_mul`, `_meijerint_indefinite_1` and `meijerint_indefinite` during `integrate`. I also computed each candidate separately with the loop above. For each failure the shifted input divided by the original at the corresponding point was +1 at `t = 1/2` and −1 at `t = -1/2`. After back-substitution, `(F.diff(x)/f).subs(x, z).evalf()` gave −1 at each of `z = 1/3, 1/2, 2/3`. This isolates the error before any endpoint or numerical evaluation of the definite result.

Both candidates contain `hyper`. The first default key in `ordered` is `_nodes` (`sympy/core/sorting.py`, line 306). These are the measured counts **after** back-substitution and the corresponding endpoint differences.

| Check | (p, q) | Nodes for 0, 1 | Shift 0 | Shift 1 (selected) |
|---|---|---|---:|---:|
| Original, cube root | (1/3, 1/2) | 23, 22 | 0.458896 | −0.458896 |
| Original, fourth root | (1/4, 1/2) | 23, 22 | 0.499440 | −0.499440 |
| Comment, singular endpoints | (−3/4, −1/2) | 23, 22 | 5.244115 | −5.244115 |
| Comment, changed power of x | (−2/3, −1/2) | 23, 22 | 4.206546 | −4.206546 |

In each selected primitive `F(1) = 0` and `F(0)` is positive. For example, `hyperexpand(F.subs(x,1) - F.subs(x,0))` gave `-sqrt(pi)*gamma(4/3)/(2*gamma(17/6))` for the original and `-sqrt(pi)*gamma(1/4)/gamma(3/4)` for the comment. Both are exactly minus Euler's beta integral.

In the four controls, in script order, the counts were (18, 29), (23, 29), (18, 30), (23, 30). All selected shift 0. As an isolation experiment I temporarily made `_find_splitting_points` return only `{S.Zero}` in the running process. All eight public calls then agreed with `B(p+1, q+1)`. I did not test arbitrary complex exponents, continuation outside the interval, or the full integration suite.

## Related issues

I searched the offline SymPy issue index for beta integrals, sign and branch errors and the `integrals.meijerg` label. I also searched bodies and comments for fractional powers, radicals of linear differences, negative bounds, `_split_mul`, `meijerint_indefinite` and references to candidate issue numbers. I traced the following examples with the same helper calls as above.

### Duplicates

- **#26477.** I ran `Integral(z**(x-0.5)*(1-z)**(y-1), (z,0,1)).doit().simplify()` with positive parameters and real `z`, and its square-root specialization. On SymPy 1.12 both chose shift 1. The symbolic answer had the extra factor `(-1)**y*exp(I*pi*y)`, exactly the phase above for `q = y-1`. Master chooses shift 0 for symbolic `y`, but still chooses shift 1 and returns the negative beta value for the square root, even with an exact half. I saw `I*sqrt(t)` in that shifted input. This is the same beta family with a free parameter.
- **#31365.** I ran the three examples containing `(x-1)**2` and the squared-derivative example. They gave `-5*pi/128`, `-7*pi/256`, `-7*pi/1024` and `-7*pi/256` respectively. The extra polynomial factor leaves beta integrands on this interval. Shift 0 returned `None`, so the shifted elementary primitive was returned immediately. For the first input I saw `I*t**(5/2)*sqrt(t+1)` and verified a derivative ratio of −1 at `x = 1/2`. The same square-root split reverses the same definite integral sign even without candidate ranking.
- **#7098.** This historical case has `p = q = -1/2`. Master returns `pi` from the first elementary candidate. Trying shift 1 first gave `-2*I*asinh(sqrt(x-1))` and `-pi`, with the same reciprocal-root split. The 0.7.3 loop iterated an unordered set and accepted the first elementary result. I replayed that tag's `_find_splitting_points`, `_split_mul`, `_rewrite1` and two indefinite integration functions with master dependencies. The points were `{0, 1}`. Feeding the loop the two orders gave `pi` and `-pi`, matching the variability reported by a member. This attribution rests on the source and replay. I could not run the full Python 2 release under Python 3.13.

### Other manifestations of the same cause

- **#29792.** I ran `integrate(sqrt(2-x)*sqrt(1/(2-x)), (x,0,1))`. Shift 0 failed and shift 2 passed the constant `-1` to the helper, already wrong at `x = 1/2`. Both roots acquired a factor of `I` under the reused positive assumption. Here the shift changes a product equal to 1 into a constant of the opposite sign.
- **#30404.** For `sqrt(1-x)*log(1-x)` on the unit interval I saw shift 1 pass `I*sqrt(t)*log(-t)`, again giving a ratio of −1 at `t = -1/2`. The same positive assumption also left the first, zero branch of the primitive guarded by `(t < 1) & (1/t < 1)`. Impossible for positive `t`, this holds throughout `-1 < t < 0`. I got 0 for both the derivative at the midpoint and the integral. With an unrestricted dummy the guard contained `Abs(t)` instead. The logarithmic example exposes a branch condition error as well as the radical error.
- **#31287, I1.** I ran the four nonpositive-interval examples and the negative-symbol indefinite example. The same shift loop carried a negative assumption into a positive coordinate. For `sqrt(x+1)*(x+2)` on `[-1/2,0]`, shifting by −2 gives `t = x+2`. The primitive's guard became `t < -1`, hence `x < -3`. Repeating that candidate with a merely real dummy gave `Abs(x+2) > 1` and changed the derivative ratio at `x = -1/2` from −1 to +1. The first three definite answers were negative and the cube-root answer complex. This covers other branch conditions and powers. I excluded I1's positive-interval example because the selected shift 2 passed the exact `-t*sqrt(-t-1)` and the same wrong primitive persisted with positive, negative and unrestricted dummies. I could not establish the same source of error there.

### Candidates excluded

- **#30430 and #21549.** The forced `x*sqrt(Abs(x))` case gave `2/5` through the separate `_split_mul` problem described above, with no change of origin. It resembles the unrestricted-dummy experiment, but the four definite failures here have already lost the sign before that split. Default integration gave `-2/5`. The shifted power in #30430 returned at shift 0 and the complex radical retained `sqrt(t**2-1)`.
- **#25052, #25949, #26566 and #25786.** The first report concerns interval evaluation of a piecewise primitive. I also traced its shifted sine-squared comment and the shifted cosh and sine-squared examples of #25949 and #26566 on 1.12. There the helper differentiated to the wrong sign even on its assumed negative domain. The error predates back-substitution and the shifted inputs have no radical split. Commit `352587a621` changed the G-function substitution for #25786, whose Gaussian needs no shift.
- **#22126, #23566, #30234, #30236 and #29900** concern powers of the variable at the original origin. They do not require translating a linear radical across zero. **#25123 and #26525** report direct `hyperexpand` discrepancies, the latter using an expression derived from #26477.
- **#30484** selected the unshifted Meijer G expression in my trace. **#30685** and **#31287 G1** concern the table match for a sum containing a radical. **#31760** concerns a jump at an interior pole. **#7337** returned `2/5` from shift 0 and **#21711** left an integral unevaluated with the correct interior derivative of the candidate. **#11169 and #14549** report hangs on symbolic integrals.

I did not search mpmath, discussions or pull requests systematically, inspect external images, or replay every historical environment. The exclusions based on different input forms are a screen for this particular error, not a diagnosis of each report.
