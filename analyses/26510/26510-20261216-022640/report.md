SymPy's Mellin transform sorts convergence strips by a symbolic width, forcing Python to decide whether `-oo < re(m)` or `-oo < re(m) - 1`. All three failing integrations reach this sort. With unrestricted `m` the comparison can remain symbolic, and the sort raises `TypeError`.

## Where the comparison comes from

On master `3de2294ddc`, `sympy/integrals/meijerint.py` tries shifts in `meijerint_indefinite` (1668–1669) and retries with exponentials (1677–1680).

```python
for a in sorted(_find_splitting_points(f, x) | {S.Zero}, key=default_sort_key):
    res = _meijerint_indefinite_1(f.subs(x, x + a), x)
```

```python
rv = meijerint_indefinite(
    _rewrite_hyperbolics_as_exp(f), x)
```

For the reported input the shift by `-a/b` removes the offset from the exponentials and leaves a power of `x - a/b`. The recursive rewrite in `_rewrite_single` calls `mellin_transform(f, x, s, integrator=my_integrator, simplify=False, needeval=True)` (1573–1574). It can also retry on `f.subs(x, a*x)` with a dummy scale (1582–1587). The transform splits the sum into terms in `IntegralTransform.doit` in `sympy/integrals/transforms.py` (167–170).

The custom integrator returns a `Piecewise` with convergence conditions. In the same transforms file, `_mellin_transform` takes `F, cond = F.args[0]` (277). Its nested `process_conds` extracts lower and upper bounds on `re(s)` and an auxiliary condition. Lines 321–323 rank the alternatives before line 328 takes `conds[0]`.

```python
conds = [process_conds(c) for c in disjuncts(cond)]
conds = [x for x in conds if x[2] != False]
conds.sort(key=lambda x: (x[0] - x[1], count_ops(x[2])))
```

The first key is the negative strip width. Python compares distinct first keys with `<` before the operation count can matter. Converting an unresolved comparison to a Boolean reaches `Relational.__bool__` in `sympy/core/relational.py` (900–905), which raises `TypeError` with `"cannot determine truth value of Relational: {self}"`. The transform fallback in `_rewrite_single` (1576) catches `IntegralTransformError`, so this exception escapes to `integrate`.

## Experiments

I ran the three `integrate` calls with `PYTHONHASHSEED=1` and reproduced all three errors. I used `sys.settrace` to record the shifts, the term being transformed and the local `conds` immediately before line 323. The table shows one term per check. The opposite exponential can also trigger the exception. Here `d` denotes the dummy scale.

| Integrand | Term seen by the Mellin transform | Strip bounds, omitting auxiliary conditions |
|---|---|---|
| `x**(1+m)*cosh(b*x+a)` | `(x-a/b)**(m+1)*exp(b*x)/2` | `(0, oo)` twice and `(0, -re(m))` |
| `x**m*cosh(x+1)` | `(d*x-1)**m*exp(d*x)/2` | `(0, oo)` twice and `(0, 1-re(m))` |
| `x**(1+m)*sinh(b*x+a)` | `(x-a/b)**(m+1)*exp(b*x)/2` | `(0, oo)` twice and `(0, -re(m))` |

For example, the first term had `re(s) > 0` in every branch. Only one branch also required `re(s) + re(m) < 0`. Its key was `(re(m), 12)`. The other keys were `(-oo, 12)` and `(-oo, 25)`.

I replayed all six permutations of these three keys with `sorted` on CPython 3.13.18. Five raised. The order `[(-oo, 12), (-oo, 25), (re(m), 12)]` succeeded. I checked both directions directly. `re(m) < -oo` gives `False`, while `-oo < re(m)` stays symbolic. SymPy knows that `re(m)` is extended real but its `.is_finite` is `None`. The same asymmetry holds for `re(m) - 1`.

Order matters because `disjuncts` returns `Or.make_args(expr)` (`sympy/logic/boolalg.py:1584`), a frozenset here. In one traced run with the natural order, the second check returned an unevaluated integral. To isolate this effect I varied only the order returned by the outer `disjuncts(cond)` in memory, preserving every condition and the original sort. Putting the branch with the symbolic upper bound first made all three checks raise. Presenting the two unbounded branches in increasing operation count followed by the symbolic branch made all three return unevaluated integrals.

With a real symbol `r` in place of `m`, `-oo < r` evaluated to `True`, all six permutations sorted, and integration returned an unevaluated integral. With `m = 0` or `a = 0` the trace never reached line 323 and integration returned a piecewise or hypergeometric answer, respectively. I did not check the mathematical validity of the candidate convergence regions or the frequency of each ordering across platforms.

## Related issues

- **#31287, M5, the separate call to `integrate` — duplicate.** I ran `integrate(x**a*exp(2*x + 1), x)` with plain symbols on master and traced `(d*x - 1/2)**a*exp(2*d*x)` to line 323. The keys were `(re(a) - 1, 10)`, `(-oo, 19)` and `(-oo, 10)`. The same symbolic power times a shifted exponential produces the same exception as the second check. The ordering experiment also changed this call to `E*Integral(x**a*exp(2*x), x)`. I excluded M5's main `manualintegrate` call, which I ran separately and which raised `PolificationFailed` in `factor_list` from `substitution_rule`.
- **#31017, C11, the underlying integration exception — same cause.** I ran its exact `cosh` example on the reported commit `1eb7878357` with `PYTHONHASHSEED=1`. The reported `AttributeError` in the cache wrapper had a `TypeError` in `__context__` from the same line 323 and comparison `-oo < re(m)`. On master I got the underlying exception directly. C11 reports the wider problem of masking exceptions. A cached function returning `bool(x < 0)` also triggered that wrapper error on the older commit without any integration. Only the trigger in C11's example is shared.

I searched the local SymPy issue bodies and comments for `26510`, `_mellin_transform`, `conds.sort`, comparisons with `-oo`, relational truth errors alongside integration or transforms, and powers multiplied by shifted exponentials or hyperbolic functions. I also screened integration exception titles. I rejected the following candidates based on their traces or examples except where a run is noted.

- #6461, #6462 and #17473 test `b < 0` in `_meijerint_indefinite_1` when choosing where to expand. #27234 compares interval endpoints in set intersection.
- #6251 and #7999 fail extracting coefficients in the integrator. #9183 and #25314 fail in hyperexpansion there. #8882 reaches an inverse transform and fails rewriting gamma factors. Their forward Mellin frames are still computing `F`.
- #8514 and #9900 compare poles with a strip boundary in the inverse transform's `_rewrite_gamma`. #7219 illustrates Python's `max` on symbols. I reran #21372's inverse transform of `factorial(n)/(s+a)**(n+1)` on SymPy 1.8 and found `a > b` in `_check_antecedents_inversion`. For that import I supplied master's `version_tuple` in place of the unavailable `distutils.version.LooseVersion`.
- #26503 compares with NaN in `checksol`. #26507 and #26508 compare non-real values in `trig_substitution_rule`. #25949 concerns a sign in a definite hyperbolic integral, and #28407 concerns polynomial conversion in Risch integration.
- In #31287, L10 sorts Laplace poles, L11 tests a delta location, G2 involves inverse Mellin poles, and T3 combines strips with unevaluated terms. #31119 sorts factors in polynomial routines.

I did not search mpmath, external links or attachments, or rerun every text match. The search can miss reports that give neither a recognizable integrand nor a relevant traceback.
