`Mul._eval_subs` substitutes into the numerator and denominator of a fraction, then searches the resulting expression for the same pattern. It can count factors just inserted by the substitution, revisit an already changed denominator during reconstruction, or recursively substitute into a result that is no longer a product. These three paths account for all 17 failing checks in #31794.

## Where the second substitution happens

Line numbers refer to SymPy `3de2294ddc`. With one ordinary replacement pair, `Basic.subs` calls `rv._subs(old, new, **kwargs)` once in its loop (`sympy/core/basic.py`, 1262–1267). `Basic._subs` returns `new` for an exact match (1371–1372). Otherwise it calls `self._eval_subs(old, new)` and only falls back to walking the arguments if that returns `None` (1374–1377).

In `sympy/core/mul.py`, `Mul._eval_subs` requires a multiplicative pattern (1730–1731). Lines 1791–1799 perform the first substitutions and decide whether to continue matching.

```python
rv = None
n, d = fraction(self)
self2 = self
if d is not S.One:
    self2 = n._subs(old, new)/d._subs(old, new)
    if not self2.is_Mul:
        return self2._subs(old, new)
    if self2 != self:
        rv = self2
```

For a product, `rv` only saves a fallback result. The matcher takes its factors from the updated `self2` (1820–1821).

```python
(c, nc) = breakup(self2)
(old_c, old_nc) = breakup(old)
```

For these commutative examples the matcher counts how many copies fit by comparing exponents (1863–1869).

```python
rat = []
for (b, old_e) in old_c.items():
    c_e = c[b]
    rat.append(ndiv(c_e, old_e))
    if not rat[-1]:
        return rv
cdid = min(rat)
```

During reconstruction, `do` equals `cdid` here (1961–1962). Lines 1967–1975 consume matched powers and run another substitution on each unmatched base.

```python
for b in c:
    if b in old_c:

        # calculate the new exponent

        e = c[b] - old_c[b]*do
        margs.append(rejoin(b, e))
    else:
        margs.append(rejoin(b.subs(old, new), c[b]))
```

Lines 1982–1983 insert the counted copies of the replacement and form the result.

```python
    margs = [Pow(new, cdid)] + margs
return co_residual*self2.func(*margs)*self2.func(*nc)
```

## What the traces showed

I ran the unchanged `repro.py` against the clean tree. Of 44 checks, 17 gave wrong results, comprising 14 symbolic calls and three numerical evaluations of those calls. I repeated the symbolic calls with `sys.settrace`, clearing SymPy's cache before each. I recorded exact matches in `Basic._subs`, then `n`, `d`, `self2`, the factor dictionaries, `cdid`, the bases at line 1975 and the return values in `Mul._eval_subs`. Below, `u = x*y` and `v = x/y`.

### Products matched again

For `(u/z).subs(u, 2*u)`, the numerator matches exactly. At line 1796 the result is already `2*u/z`. The matcher sees `{2: 1, x: 1, y: 1, z: -1}` against `{x: 1, y: 1}`, so `cdid = 1`. At line 1983 the factors are `[2*x*y, 2, 1, 1, 1/z]`. Both the first factor of 2 and the new one survive. The sign case retains a factor of −1 in the same way.

The following rows cover 11 failures, including the two evaluations at `x = y = z = 1` that give 4 and 1 instead of 2 and −1. The pattern is `u` throughout.

| Check group | Input | Replacement | After line 1795 | Returned |
|---|---|---|---|---|
| Scaling | `u/z` | `2*u` | `2*u/z` | `4*u/z` |
| Scaling | `u/2` | `2*u` | `u` | `2*u` |
| Scaling | `u/z` | `z*u` | `u` | `z*u` |
| Negation | `u/z` | `-u` | `-u/z` | `u/z` |
| Reciprocal | `1/u` | `1/u` | `u` | `1/u` |
| Reciprocal | `z/u` | `1/u` | `z*u` | `z/u` |
| Extra y | `u*y/z` | `x` | `x*y/z` | `x/z` |
| Extra y | `u*y**2/z` | `x` | `x*y**2/z` | `x*y/z` |
| Squared product | `u**2/z` | `2*u` | `4*u**2/z` | `16*u**2/z` |

In **Extra y**, the original numerator contains only one `x`. Its replacement `x` combines with a surviving `y` to supply the second match. The replacement alone contains no `u`. In **Squared product**, the numerator and the enclosing fraction each recorded `cdid = 2`, so each contributed a factor of 4.

### Reconstruction revisits changed denominators

In the two **Both sides** failures, each occurrence is replaced twice. The trace for `u/(1 + u)` showed `2*u/(1 + 2*u)` at line 1796. The matcher doubled the numerator again and line 1975 called `.subs` on the unmatched base `1 + 2*u` with exponent −1. Its inner product returned `4*u`. The same sequence changed `sin(2*u)` to `sin(4*u)` in the other denominator. For the passing control `z/(1 + u)`, the top-level match failed and line 1858 returned `rv` before reconstruction.

The three **Quotient scaling** and **Quotient with extra y** failures involve only the repeated visit to the inner expression. The outer `x/y` spans the two sides of the fraction and still needs its first substitution after line 1795.

* For `v/(1 + v)` with `v` replaced by `2*v`, the split gave `n = x` and `d = y*(1 + v)`. The intermediate result was `v/(1 + 2*v)`. The outer match supplied `2*v` while line 1975 changed `1 + 2*v` to `1 + 4*v`.
* For `v/(1 + v/y)` with `v` replaced by `x`, the inner `x/y**2` first became `x/y`. Line 1975 visited `1 + x/y`, where `Basic._subs` matched `x/y` exactly. This gave `x/(1 + x)` instead of `x/(1 + x/y)`, hence `2/3` instead of 1 at `x = y = 2`.

### Recursion into a sum

For **Reciprocal: shifted product**, replacing the denominator of `1/u` by `1/(u + 1)` gave the sum `u + 1`. Line 1797 called `_subs` on that sum and returned `1 + 1/(u + 1)`. This call never reached the outer product matcher.

## Isolation experiments

I ran the 44 checks in fresh processes with separate, temporary in-memory versions of `Mul._eval_subs` to isolate the second visits.

* Stopping at line 1796 whenever `self2 != self` cleared 14 of the 17 failures. The three quotient checks still failed, now with the original outer `v` untouched. Six passing controls also failed, including the fresh-symbol quotient, which gave `v/(1 + t)`.
* Using the observed base `b` without the call to `b.subs` at line 1975 cleared exactly the three quotient failures. In the two **Both sides** checks the denominator became correct while the numerator stayed doubled.
* Suppressing only the recursive call at line 1797 cleared only **Reciprocal: shifted product** among the original failures. The unevaluated half-sum control then failed because evaluation alone had exposed `x/2 + 1/2`.

For all 14 symbolic failures I also used `expr.subs(old, p).xreplace({p: new})` with a fresh `Dummy`. All results agreed with the expected expressions and with `simultaneous=True`. For example, the intermediate forms `p*y/z` and `p/(1 + p/y)` preserve the spare powers of `y`. This separates finding the original occurrences from evaluating the replacement. I did not run the full SymPy suite, establish the earliest affected release, or test arbitrary nested fractions or noncommutative fractional patterns.

## Related issues

I found no other issue with evidence of a second match on the result of a substitution into a fraction. I searched the SymPy issue index and issue bodies and comments for substitution titles, product and quotient arguments to `.subs`, repeated or self-containing replacements, numerator and denominator terminology, `Mul._eval_subs`, the calls on `n`, `d` and `self2`, and references to #5651, #6419, #31792 and #31794.

The closest candidates were **#17225** and **#13106 (example 2)**. I tested `factor_terms(7*(x + y)/z).subs((x + y)/z, t)` and the expanded, factored and held forms of `2*(x + 1)/y` with pattern `(x + 1)/y`. Neither side changed through substitution. In #17225, `fraction` itself produced `7*x + 7*y`, hiding the factor `x + y` before the first match. The held and factored forms in #13106 behaved similarly, and the plain input was already expanded. In a diagnostic run with `fraction(self, exact=True)`, the factored inputs gave `7*t` and `2*t` while the scaling, spare-`y` and quotient-scaling errors here persisted. Conversely, recombining `n/d` without either side substitution left the missed matches intact and cleared those three errors here. I excluded both issues because expansion alone explains their failures.

### Other candidates ruled out

* **#5651** and **#6419** reported missed denominator matches. On master I traced `(1/u).subs(u, 2)` to `1/2` and `((x + y)/(y + a/b)).subs(a/b, t)` to `(x + y)/(y + t)`. Neither result supplied a second match. Commit `126f7634c7` added the numerator call and the recursion at line 1797 during work on #5651. Commit `735647f379` changed the split for #6419.
* **#31761** also reaches line 1975. I reproduced `(u*sqrt(z**2)).subs(u, 1) == z`. With denominator 1 it skipped line 1795. The trace showed base `z**2` and exponent `1/2` reconstructed as `z`, with no repeated match.
* **#1451** and **#6441** concern coefficient extraction in `4*x**2`. My trace of substitution of `y` for `2*x` gave `cdid = 2` and `y**2` in one pass. **#6361** and **#6421** concern how the matcher decomposed `I` and signs. **#6559** includes line 1795's equivalent in a traceback, but fails inside the first traversal when `ndiv` accesses `.q` on infinity.
* **#5138** and **#31275 (V67)** mention a replacement containing its own noncommutative pattern. I traced `((1 + A*B)*A*B).subs(A*B, x*A*B)` to `x*(1 + x*A*B)*A*B` without entering the fraction branch. The former describes historical recursion and the latter a weak assertion. **#5159** reports recursion on a power pattern in an older product routine. **#12576** applies a sequence twice explicitly and isolates a noncommutative power substitution.
* **#6257**, **#17135**, **#19078** and **#19326** concern interactions between different replacements. **#17627** explicitly assigns two symbols the same value, cancelling opposite terms. **#17735** uses successive symbol-to-number substitutions. Symbol patterns bypass this product logic at line 1730.

I screened the mirrored text and ran the selected examples above. I did not inspect every search hit manually, reproduce the historical environments of the rejected issues, search external links, or search pull requests, discussions or the mpmath tracker. Searches for literal calls can miss patterns assembled in variables or substitutions internal to other algorithms.
