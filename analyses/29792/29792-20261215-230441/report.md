All four failures in #29792 come from `meijerint_indefinite` using the sign of the original integration variable for a translated variable of the opposite sign. Three checks lose the sign of the integrand during substitution. In `reflected across zero`, the same assumption makes an impossible constant branch of the antiderivative apply throughout the interval.

## Where the sign enters

I traced master at `3de2294ddce790c550e4439ec7a61b4a0c094bfd`. In `sympy/integrals/integrals.py`, `Integral.doit` infers a sign from the limits and repeats the integration with that assumption (lines 737–761, excerpt).

```python
for xab in self.limits:
    # ...
    x, a, b = xab
    l = (a, b)
    if all(i.is_nonnegative for i in l) and not x.is_nonnegative:
        d = Dummy(positive=True)
    elif all(i.is_nonpositive for i in l) and not x.is_nonpositive:
        d = Dummy(negative=True)
    elif all(i.is_real for i in l) and not x.is_real:
        d = Dummy(real=True)
    else:
        d = None
    if d:
        reps[x] = d
if reps:
    undo = {v: k for k, v in reps.items()}
    did = self.xreplace(reps).doit(**hints)
```

The sign holds in the interior of each original interval. The nonzero endpoints of `strictly positive bounds` rule out a problem specific to zero. For the four failures, `Integral._eval_integral` reaches `h = meijerint_indefinite(g, x)` (line 1342). In `sympy/integrals/meijerint.py`, `meijerint_indefinite` tries translations (lines 1668–1672).

```python
for a in sorted(_find_splitting_points(f, x) | {S.Zero}, key=default_sort_key):
    res = _meijerint_indefinite_1(f.subs(x, x + a), x)
    if not res:
        continue
    res = res.subs(x, x - a)
```

Call the original coordinate `x` and the translated one `t = x - a`. Line 1669 computes `f(t + a)` using the very same signed symbol for `t`. Both substitution and the helper can simplify on that assumption. Substitution back at line 1672 preserves those simplifications even where the assumption is false.

## What the calls returned

I wrapped `Integral._eval_integral`, its imported `meijerint_indefinite`, and `_meijerint_indefinite_1` to record the symbol assumptions, shift, helper input and returned primitive for each check. Write `P(b) = sqrt(b)*sqrt(1/b)`. For real nonzero `b` this is 1 for positive `b` and −1 for negative `b`, since the latter gives two factors of `I`.

| Check | Shift and actual range of t | Helper input | Primitive on the original interval | Result | Correct |
|---|---|---|---|---|---|
| reported | 2, [−2, −1] | −1 | 2 − x | −1 | 1 |
| strictly positive bounds | 2, [−1, −1/2] | −1 | 2 − x | −1/2 | 1/2 |
| negative base | 2, [−2, −1] | 1 | x − 2 | 1 | −1 |
| reflected across zero | −2, [1, 2] | `I*sqrt(t)/sqrt(-t)` | 0 | 0 | 1 |

The first two rows use `P(2-x)` on [0, 1] and [1, 3/2]. The third uses `P(x-2)` on [0, 1]. In all three the unshifted attempt returned `None`. At shift 2, `P(2-x)` becomes `P(-t)` and `P(x-2)` becomes `P(t)`. The positive dummy reduces those to −1 and 1 respectively **before the helper runs**. The helper returns branches `-t` and `t` for `t < 1`, which become the branches in the table for `x < 3`. Their derivatives already have the wrong sign before `Integral.doit` evaluates the piecewise result at line 955.

Both passing checks, `same integrand left of zero` and `increasing positive base`, entered `_eval_integral` with integrand 1. The original sign alone proves the respective bases `2-x` and `2+x` positive. Neither invoked the Meijer G helper.

### Why reflection gives zero

For `P(x+2)` on [−1, 0], the first shift is −2. The inherited negative assumption turns `P(t)` into `I*sqrt(t)/sqrt(-t)`. I traced `_rewrite1`, `hyperexpand` and `piecewise_fold` inside `_meijerint_indefinite_1`. These excerpts are from `meijerint.py` lines 1736, 1740, 1768 and 1772. The helper calls its integration variable `x` and uses a separate temporary `t` internally.

```python
r = hyperexpand(r.subs(t, a*x**b), place=place)
res += powdenest(fac_*r, polar=True)
# ...
res = piecewise_fold(res, evaluate=None)
# ... for each branch
e = _my_unpolarify(_clean(e))
```

Here `_clean` drops terms independent of the variable (lines 1765–1766).

```python
res = expand_mul(cancel(res), deep=False)
return Add._from_args(res.as_coeff_add(x)[1])
```

Writing the translated coordinate as `t` again, the two G expansions had conditions `t > -1` and `1/t > -1`. The first expansion contributed 0 under the first condition and the second contributed `1/t` under the second condition, each before multiplication by `t`. The folded first branch was therefore **1** where both hold. Then `_clean` reduced it to **0**. For negative `t` the conjunction requires both `t > -1` and `t < -1`. After back-substitution it reads `(x > -3) & (1/(x+2) > -1)`, true everywhere on [−1, 0]. Even keeping the constant 1 would give the same zero endpoint difference.

To isolate the condition, I replayed the same two G terms from `_rewrite1` with their argument renamed to an unrestricted symbol. The first condition became `(Abs(t) < 1) & (1/Abs(t) < 1)`, still impossible after substitution. The linear branch applied in the interior and `_eval_interval` returned 1. This held the G representation fixed while varying only the sign available to the expansion and subsequent processing.

There is a separate branch sensitivity upstream. In `_split_mul` (lines 458–460), called by `_rewrite1`, the code separates a power of a product.

```python
if t == (x,):
    po *= x**a.exp
    fac *= unpolarify(polarify(c**a.exp, subs=False))
```

For the reflected helper input this returned `(1, 1, 1)`. Splitting `1/sqrt(-t)` as `-I/sqrt(t)` makes the product 1, which is wrong on negative arguments but happens to agree with the requested positive translated interval. Replaying the same G terms above isolated the effect of the branch conditions on the zero result.

### Control across all six checks

In a separate process I replayed the translation loop with an unrestricted dummy only for nonzero shifts, keeping the original signed variable for the unshifted attempt and the final interval evaluation. The shifted inputs were now `sqrt(-t)*sqrt(-1/t)` or `sqrt(t)*sqrt(1/t)`. The helper returned `None` for these, and the subsequent integration path gave `1, 1/2, 1, 1, 1, -1` in script order. A real dummy without a sign gave the same six values. These experiments concern the given intervals. I did not test integration through a zero of the base, complex contours, or the full integration suite.

## Related issues

I searched the local SymPy issue text and comments for references to #29792, `meijerint_indefinite`, `_find_splitting_points`, `_split_mul`, shifts and assumptions, and beta integrals. I also screened titles, labels and radical expressions for sign or branch errors. I counted a shared cause when the **selected** translation used a false sign and I could observe the wrong value or condition at that step.

### Confirmed overlaps

- **#31287, I1.** I ran all five definite examples and differentiated the negative-symbol primitive at `n = -1/2`. In the first example, `sqrt(x+1)*(x+2)` on [−1/2, 0], shift −2 gave `t*sqrt(t-1)` with negative `t`. The helper returned `t < -1` in place of `Abs(t) > 1`, so the real branch required `x < -3` even though `x+2` ranges from 3/2 to 2. With the unrestricted shift, the first four values changed from approximately −0.76025, −3.08169, −1.35000 and −0.39795 + 0.68926i to 0.76025, 3.08169, 1.35000 and 0.79589. The derivative residual changed from −2.12132 to 0. I excluded the fifth example, `sqrt(1-x)*(2-x)`. The selected shift 2 produced the same `-t*sqrt(-t-1)` and the same wrong primitive even with an unrestricted or negative translated variable.
- **#30404.** I ran `sqrt(1-x)*log(1-x)` on [0, 1] both by default and with `meijerg=True`. Both returned 0. Shift 1 passed `I*sqrt(t)*log(-t)` with positive `t` and returned a zero branch guarded by `(t < 1) & (1/t < 1)`. As in the reflected check, the impossible condition becomes true throughout the open interval after substitution. With an unrestricted shift the guard retained absolute values and the result was unevaluated. This identifies the cause of the zero only.

Three further issues share the sign loss at line 1669. For each example below I traced the chosen shift 1, compared the helper input at `t = -1/2` with the original at integration coordinate 1/2, and evaluated the derivative of the returned shifted primitive after substitution back. Both ratios to the original integrand were −1. For example, the positive dummy gives `sqrt(-t) = I*sqrt(t)`, which evaluates to the negative of the required root for `t < 0`.

- **#26477.** For `z**(x-0.5)*sqrt(1-z)` on [0, 1], `Integral.doit().simplify()` gave `-sqrt(pi)*gamma(x+0.5)/(2*gamma(x+2.0))`. I used `x = 5/6` for the point comparisons. The general symbolic `(1-z)**(y-1)` example selected shift 0 and gave the correct beta value on this checkout.
- **#29751.** The report's `x**(1/3)*sqrt(1-x)` with exact exponents and the comment's `x**(-3/4)/sqrt(1-x)` gave about −0.45890 and −5.24412. The shifted square-root factors were `I*sqrt(t)` and `-I/sqrt(t)`.
- **#31365.** I ran the three squared-factor examples and the squared-derivative example on [0, 1]. They gave `-5*pi/128`, `-7*pi/256`, `-7*pi/1024` and `-7*pi/256`. For the first the helper received `I*t**(5/2)*sqrt(t+1)`.

For all three issues an unrestricted shift restored the input ratio to +1, but multiplying the three outputs of `_split_mul` then reproduced the ratio −1. In particular, the full unrestricted runs for the first examples of #29751 and #31365 still returned the negative values. The shared substitution error on master is directly observable even though the later power split can independently introduce the same sign.

### Candidates excluded

- **#22126, #23494, #23566, #29900, #30685 and #31760** used only shift 0 in my traces of the algebraic, float-power, inverse-root, sine, cubed-radical and exponential examples respectively. **#30319 item 6** also used shift 0, leaving its impossible guard impossible. **#30484** tried nonzero shifts but both returned `None`. The selected primitive came from shift 0.
- **#13850 and #30842** shifted the log integrands to `x+1` and `x+2` on positive intervals. The translated sign remained positive. **#30430** used an unrestricted symbol for the complex shift by `I` and shift 0 for the symbolic power example. **#26525** demonstrates a change in value in a standalone `hyperexpand` call without translating an integration variable.
- **#25052 and #28485** never called `meijerint_indefinite` in the reported definite examples. **#6369, #7098, #7337, #14782** (the [0, 1] case), **#25786 and #25949** gave the correct definite values on master. I found no evidence tying the historical failures to this sign reuse.
- **#6253** reports a gamma-strip exception with an unrestricted variable, **#11152** compares manual primitives differing by a constant, and **#14470** reports an unevaluated indefinite integral. None demonstrates a false sign after translation.

I did not reproduce historical failures on older releases, check every example in the multi-issue surveys, or search mpmath, discussions or external sources. The search was targeted and could miss equivalent integrals written in other forms.
