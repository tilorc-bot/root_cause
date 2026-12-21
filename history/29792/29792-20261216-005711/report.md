# SymPy #29792

`meijerint_indefinite` uses the sign of the integration variable `x` for the shifted coordinate `x - a`. In all four failures the two have opposite signs throughout the open interval. Three integrations consequently start from the wrong constant. In the reflected integral the sign assumption instead makes a constant branch of a `Piecewise` antiderivative apply where it cannot be valid.

## Where the sign enters

Line numbers refer to master `3de2294ddc`. In `sympy/integrals/integrals.py`, `Integral.doit` uses the bounds to infer a sign (747–752, 761).

```python
x, a, b = xab
l = (a, b)
if all(i.is_nonnegative for i in l) and not x.is_nonnegative:
    d = Dummy(positive=True)
elif all(i.is_nonpositive for i in l) and not x.is_nonpositive:
    d = Dummy(negative=True)
# ...
did = self.xreplace(reps).doit(**hints)
```

These signs are valid in the interiors of the original intervals. The finite integrals here go through `Integral._eval_integral` (874–875), which calls `h = meijerint_indefinite(g, x)` (1342) and accepts a non-`None` result (1345–1347).

In `sympy/integrals/meijerint.py`, `meijerint_indefinite` tries translations about the zeros of linear subexpressions (1668–1672).

```python
for a in sorted(_find_splitting_points(f, x) | {S.Zero}, key=default_sort_key):
    res = _meijerint_indefinite_1(f.subs(x, x + a), x)
    if not res:
        continue
    res = res.subs(x, x - a)
```

Call the new coordinate `t`. The helper integrates `f(t + a)`, so `t = x - a`. Both the substitution and the helper use the original signed dummy for `t`. Simplifications made under that assumption survive the substitution back. There is no corresponding restriction on the sign of `x - a` in the returned result.

## What the six checks did

I traced calls and returns through `integrate`, including the shift in the caller's frame, the helper's input and result, and the branch evaluated by `Integral.doit` at line 955, `piecewise_fold(Add(*piecewises))._eval_interval(x, a, b)`. Write `R(q) = sqrt(q)*sqrt(1/q)`. For real nonzero `q`, this is 1 for positive `q` and −1 for negative `q`, since both principal roots then carry a factor of `I`.

| Check | q and limits | Successful shift a | Branch after shifting back | Result | Correct |
|---|---|---:|---|---:|---:|
| reported integral | `2-x`, [0, 1] | 2 | `2-x` | −1 | 1 |
| strictly positive limits | `2-x`, [1, 3/2] | 2 | `2-x` | −1/2 | 1/2 |
| negative radicands | `x-2`, [0, 1] | 2 | `x-2` | 1 | −1 |
| reflected integral | `2+x`, [−1, 0] | −2 | `0` | 0 | 1 |
| nonpositive limits | `2-x`, [−1, 0] | none needed | `x` | 1 | 1 |
| reflected radicand only | `2+x`, [0, 1] | none needed | `x` | 1 | 1 |

For the first three rows the unshifted attempt returned `None`. At `a = 2`, `t` is actually negative. With the positive dummy, `R(-t)` became −1 and `R(t)` became 1 **during subs**, before the helper ran. The helper returned first branches `-t` and `t` for `t < 1`. The resulting condition `x < 3` covers both intervals. Directly differentiating the returned primitives at `x = 1/2` gave −1 and 1 respectively, the reverse of the integrands. The second row also rules out dependence on a zero endpoint.

In the last two rows the sign of the original dummy already implies a positive radicand. I saw `_eval_integral` receive 1 and return the dummy itself, without entering `meijerint_indefinite`.

### Why reflection gives zero

For the fourth row the first shift is −2. Here `t = x + 2` ranges from 1 to 2, but the dummy is negative. I traced the intermediate expressions at the following lines in `meijerint.py`.

* The helper receives `I*sqrt(t)/sqrt(-t)`. In `_split_mul` (458–460), the code for a power of a multiple of the variable runs `po *= x**a.exp` and `fac *= unpolarify(polarify(c**a.exp, subs=False))`. Extracting `c = -1` from the inverse square root cancels the `I` and the powers cancel. I got `(1, 1, 1)`. This splitting itself loses a sign on negative arguments, but 1 happens to be the correct product on the actual interval.
* The constant entry in `_create_lookup_table` (103–106) gives two G functions. In `_meijerint_indefinite_1` the relevant lines are `r = hyperexpand(r.subs(t, a*x**b), place=place)` (1736), `res += powdenest(fac_*r, polar=True)` (1740) and `res = piecewise_fold(res, evaluate=None)` (1768). The expansion conditions come from `cond = abs(z) < 1` in `_meijergexpand.do_slater` (`sympy/simplify/hyperexpand.py`, 2275), applied to the argument and its reciprocal (2369–2382, 2414–2417).
* With the negative dummy, the two conditions become `t > -1` and `1/t > -1`. Their intersection is empty for negative `t`. The first folded branch nevertheless records their conjunction with value 1 (the cross term `t*0 + t*(1/t)`). The helper cleans each branch with `e = _my_unpolarify(_clean(e))` (1772). The line `return Add._from_args(res.as_coeff_add(x)[1])` (1766) discards that constant, leaving 0.
* Substituting back gives the first branch `(0, (x > -3) & (1/(x + 2) > -1))`. Both conditions now hold over the **entire** interval. I observed derivative 0 at −1/2 and interval value 0. Even retaining the constant 1 would give the same endpoint difference.

As a controlled experiment I reran the shift loop in memory, using an assumption-free dummy only for nonzero shifts, keeping the original signed variable elsewhere and substituting back into it. The helper now saw unevaluated radical products and returned `None` for those shifts. The four calls gave 1, 1/2, −1 and 1 in table order. I traced the fallback to `manualintegrate` for the three distinct integrands. This isolates the sign dependence from interval evaluation. It does not establish general correctness of either integration method.

## Related issues

I searched the local SymPy issue titles, bodies and comments for references to #29792 and the candidates, `meijerint_indefinite`, splitting points, shifts and assumptions, wrong signs, shifted radicals, beta integrals and Heaviside examples. I also screened the Meijer G integration label and wrong-result integration titles. I used the same shift trace and, where indicated, the assumption-free experiment above.

### Duplicate

**#31287, I1, first four definite integrals and the negative-symbol example.** I reproduced the wrong sign for the three square-root products on negative intervals and a complex answer for the cube-root product. For `sqrt(x+1)*(x+2)` on [−1/2, 0], the shift −2 gives `t*sqrt(t-1)` with `t` assumed negative although `t` is in [3/2, 2]. The condition `Abs(t) > 1` reduces to `t < -1`, selecting the other branch after substitution back. With the unsigned shift the four values changed from approximately −0.76025, −3.08169, −1.35000 and −0.39795 + 0.68926i to 0.76025, 3.08169, 1.35000 and 0.79589. All four integrands are positive. For the corresponding indefinite integral with negative `n`, the derivative error at −1/2 changed from −2.12132 to 0. This repeats the wrong radical branch in a one-sided definite integral, with the indefinite example exposing the same intermediate calculation.

I excluded I1's fifth example, `sqrt(1-x)*(2-x)`. The successful shift 2 gave the same `-t*sqrt(-t-1)` and the same primitive with positive, negative and unrestricted symbols. At `x = 1/4` the shifted input still agrees with the integrand, but the primitive's derivative has the opposite sign.

### Same cause with other symptoms or additional errors

* **#21559.** For `exp(y-x)*Heaviside(x-y)` on `[-x1, 0]` with positive `x1`, the shift by `x` reduced `Heaviside(-t)` to 1 using negative `t`. I got `exp(-x)-exp(-x1-x)`, nonzero even at `x=-2, x1=1` where the step vanishes throughout. The unsigned run retained the step and gave zero there.
* **#24274.** In the squared-step double integral the shift by `mu` reduced `Heaviside(t)**2` to 1 using positive `t`. I got 1 for the inner integral at `mu=1/2` and 1 for the double integral, both of which should be 1/2 by the support `x > mu`. The unsigned run left the integral unevaluated and the inner integral evaluated numerically to 0.50 at that point. The unsquared control took the zero shift.
* **#26071.** For `(0.5-t)*Heaviside(t-0.5)` on [0, 0.5] the shift by 0.5 left just `-u` because the positive dummy made `Heaviside(u)` equal 1. I got 0.125. The unsigned run retained the step and gave 0. These three issues lose support restrictions instead of changing a radical's branch.
* **#31320.** I got 0 for both the scaled sum and the probability. The shifts by the summation index `y` and by `z + G - 1` respectively made the delta argument the positive dummy, immediately producing `Sum(0, ...)`. The unsigned runs retained `DiracDelta(t)` and left integrals unevaluated. This also involves taking the shift from inside a binder and capturing the index. The finite example alone has three unit masses in (0, 5) with weight 1/2 each.
* **#30404.** I got 0 with both default and forced Meijer G integration. The shift by 1 produced the same impossible overlap as the reflected check, this time `t < 1` and `1/t < 1` for supposedly positive `t`. The zero branch applies throughout (0, 1) after substitution back. Its derivative at 1/2 is 0 instead of `-sqrt(2)*log(2)/2`. Without the sign the overlap disappears, but a separate complex logarithm branch error remains in the unevaluated result.

For the following cases I checked the **selected** shifted input before the helper ran. In each, the positive dummy changes `sqrt(-t)` to `I*sqrt(t)` (or the corresponding reciprocal or higher power). At the negative shifted midpoint this reverses the sign. I compared the shifted expression with the original there and obtained a ratio of −1, versus +1 without the inherited sign. The returned primitive also differentiated to the negative of the integrand at the tested point.

| Issue and input tested | Shift | Observation on master |
|---|---:|---|
| #4159, definite integral in the last comment, `sqrt(25-x)*sqrt(1+1/(4*(25-x)))` on [2, 3] | 25 | −4.76960 for a positive product |
| #26477, `z**(b-0.5)*sqrt(1-z)` on [0, 1] | 1 | Negative hypergeometric expression, derivative ratio −1 at `b=2, z=1/2`. The general two-parameter example selected shift 0 in my run. |
| #29751, `x**(1/3)*sqrt(1-x)` and `x**(-3/4)/sqrt(1-x)` with exact powers | 1 | −0.458896 and −5.244115 on [0, 1] |
| #31365, `(x-1)**2*sqrt(x)*sqrt(1-x)` on [0, 1] | 1 | `-5*pi/128`. I also reproduced the three related negative values with extra polynomial factors. |

These share the erroneous substitution on the actual execution path. I classified them separately from the duplicate because a second operation independently recreates the error. With an unsigned shift, multiplying the three outputs of `_split_mul` back together already gave a midpoint ratio of −1 again. The wrong definite values persisted. In #29792 the unsigned products instead fail the G rewrite and reach another method.

### Candidates excluded

* The traces for #23494, #29900, #30685 and #30319 example 5's `1/(x*sqrt(x**2-2))` showed wrong values or derivatives with only shift 0. #30484's only successful candidate also used shift 0. Its numerical evaluation exceeded my 22-second probe limit. #22126, #25786 and #7098 used shift 0 and passed the tested examples on master. #7337 returned 2/5 from shift 0 after a failed translation.
* #21549 now gives −2/5 by default. The forced case in #30430 gives 2/5 with shift 0. Here `_split_mul` turns `x*sqrt(-x)` into `I*x**(3/2)` on a genuinely negative interval. The parameter and complex-variable examples in #30430 also lack evidence of a false sign inherited from the bounds. #25123 and #26525 directly test `hyperexpand` without the shift loop.
* In #13850 and #30842 the shifts −1 and −2 preserve positivity on the reported definite intervals. In #21711 the condition on the squared coordinate has the same truth value with either assumption, and both runs left an integral evaluating to π/4.
* #25949's shifted cosh and the shifted sine-squared example in #25052 now give the correct signs. On SymPy 1.12 I reproduced both signs incorrectly even by calling the helper directly on `cosh(t*y)` and `sin(k*t)**2` with genuinely negative `t`. The derivatives were wrong on that very domain. The original absolute-cosine example in #25052, #29072, the four-step example in #28091 and the delta integral in #17321/#20872 did not call the indefinite Meijer G routine in my runs.
* #12632 used shift 0. #21426's reported coefficient exception is for a two-element limit with no sign inferred from bounds. #27592 explicitly disables Meijer G integration. #31760's main example crosses zero and has a jump in a primitive whose derivative is correct away from zero.

I did not search mpmath, external links or images, or systematically run every tracker hit or every item in the large collections. I did not bisect this issue, test general complex paths or intervals crossing the radicand's zero, or establish the causes of all remaining failures in the comparison cases.
