# Product substitution in fractions (#31794)

On master `3de2294ddc`, SymPy matches against a quotient it has already rebuilt. In 17 failing checks this revisits a replacement. In `held product` neither side has been replaced, but evaluating the quotient creates a match. I use `u = x*y` and `v = x/y` below.

## Where the input changes

For a single replacement in the default mode, `Basic.subs` calls `rv._subs(old, new, **kwargs)` once (sympy/core/basic.py, lines 1262–1267). An exact match returns `new` immediately in `Basic._subs` (1371–1372). For a larger product and a product pattern, `Mul._eval_subs` in sympy/core/mul.py takes this path (1791–1799).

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

For a product, `rv` is only a fallback if matching fails. The matcher decomposes the **new** factors (1820–1821), counts extractable copies (1863–1869) and rebuilds the product (1966–1983). These excerpts show how the new factors enter the result.

```python
(c, nc) = breakup(self2)
(old_c, old_nc) = breakup(old)
# ...
if not old_c:
    cdid = None
else:
    # ...
    cdid = min(rat)
# ...
margs = []
for b in c:
    if b in old_c:
        e = c[b] - old_c[b]*do
        margs.append(rejoin(b, e))
    else:
        margs.append(rejoin(b.subs(old, new), c[b]))
if cdid and not ncdid:
    margs = [Pow(new, cdid)] + margs
return co_residual*self2.func(*margs)*self2.func(*nc)
```

There are two opportunities here to repeat work. A new set of factors can satisfy `old_c` again, and line 1975 recursively substitutes into every unmatched base, including bases already processed inside the denominator. For a non-product, line 1797 directly calls `_subs` on the rebuilt expression.

## Traces and checks

I ran the 40 checks with `SYMPY_USE_CACHE=no` and a Python line trace of `Mul._eval_subs`, recording `n`, `d`, `self2`, the two factor dictionaries, `cdid`, residual bases and return values. The same 18 checks failed as with caching enabled.

### Repeated product matches

| Checks | Observed transition after line 1795 |
| --- | --- |
| `scale numerator`, `scale at ones`, `negate numerator`, `negate at ones` | For `u -> k*u`, `self2` is `k*u/z`. The matcher finds one more `u` and retains `k`, giving `k**2*u/z`. The later numerical evaluations just expose the factors 4 and 1. |
| `scale squared numerator`, `scale over sum` | The square has `cdid = 2` in both passes, so the coefficient goes from 4 to 16. Over `z+1` it goes from 3 to 9. |
| `invert denominator`, `scale over integer`, `scale cancelling z` | Each division simplifies to `self2 = u`, respectively from `1/(1/u)`, `2*u/2` and `z*u/z`. The product matcher inserts `new` again. |
| `replace product leaving one y`, `residual y with replacement x squared` | The first match in `x*y**2` leaves one `y`. Together with the replacement `x` or `x**2` it supplies a fresh `x*y`. The second match gives `x/z` or `x**3/z`. |
| `scale both sides`, `scale inside sine too` | The numerator doubles again. Line 1975 also revisits `1+2*u` or `sin(2*u)` and changes the inner `2*u` to `4*u`. |

For example, scaling `u/z` gave `c = {2: 1, x: 1, y: 1, z: -1}` and `margs = [2*x*y, 2, 1, 1, 1/z]`. For `u*z`, SymPy has `d = 1` and runs the matcher once. For `u/z` with `simultaneous=True`, the trace showed two dummy factors in place of `u`, so matching failed at line 1858. `Basic.subs` inserts the actual replacement later by `xreplace` (basic.py, 1242–1260).

### Repeated substitution inside a remaining factor

In `scale outer and inner quotient`, `self2` is `v/(1+2*v)`. Matching the outer `v` is legitimate because its `x` and `1/y` were separated by `fraction`. The error occurs inside the remaining base `1+2*v` at line 1975, giving `2*v/(1+4*v)`. In `replace quotient leaving inverse y` and `quotient at twos`, the inner `x/y**2` first becomes `x/y`. Revisiting `1+x/y` gives `1+x`, hence `2/3` at the test point.

### Rebuilt sums

- In `invert shifted denominator`, division by `1/(1+u)` gives the correct sum `1+u`. Line 1797 substitutes into that sum again, giving `1+1/(1+u)`.
- In `held product`, the original arguments are `(1/2, x+1)`. Neither `n = x+1` nor `d = 2` changes. Division on line 1795 calls `Mul.flatten` (mul.py, 310–312), which distributes the half. Line 1797 then finds `x/2` in the resulting sum and returns `t+1/2` before the check calls `expand()`. This is the distinction between held and explicitly expanded input described by the maintainer in #31794 and PR #31792.

```python
elif global_parameters.distribute and b.is_commutative:
    newb = Add(*[_keep_coeff(a, bi) for bi in b.args])
    rv = [newb], [], None
```

## Isolating the operations

I reran the script with independent, temporary in-memory changes to `Mul._eval_subs`, clearing SymPy's cache between runs.

- Stopping at line 1799 with the changed product made all 13 checks in the table pass. Five previously passing controls failed, including `outer and inner quotient`, which now gave `v/(1+t)`. This distinguishes the original outer match from a repeated inner one.
- Suppressing just the call on `b` at line 1975 made the three quotient checks pass. In the two mixed cases the denominators became correct while the numerators remained `4*u`.
- Taking `self2` as the result at line 1797 changed only the two rebuilt-sum failures to passes.
- Separately, running the original code under `sympy.core.parameters.distribute(False)` made only `held product` change to a pass. The returned expression equalled the held input.

## Related issues

I searched the SymPy issue index and issue bodies and comments for substitution titles, product and quotient arguments to `.subs`, repeated replacements, numerator and denominator handling, unevaluated products, `Mul._eval_subs`, its fraction code and issue references. I found two reports sharing the **held-product** cause. In each, evaluating a rational times a sum during fraction handling changes the available matches. Here distribution creates a match, whereas in the following examples it destroys one.

- **#17225**. I ran `factor_terms(7*(x+y)/z).subs((x+y)/z, t)`. The input arguments were `(7, 1/z, x+y)`. The trace reached the same `Mul.flatten` line 311 while building the numerator at line 1792, via `fraction` in sympy/simplify/radsimp.py:1145 (`return Mul(*numer, evaluate=not exact), Mul(*denom, evaluate=not exact)`). The matcher saw `7*x+7*y` in place of `x+y` and returned `(7*x+7*y)/z` at line 1858. With distribution disabled it returned `7*t`. The report's symbolic coefficient control gave `t**2` normally.
- **#13106, comments on example 2**. I ran `.subs((x+1)/y, t)` on both `Mul(2, x+1, 1/y, evaluate=False)` and `factor_terms(2*(x+1)/y)`. The same numerator construction distributed 2, giving `(2*x+2)/y` instead of `2*t`. Disabling distribution during substitution gave `2*t` for both. Bypassing the fraction branch in memory also restored both matches and the one in #17225. I excluded the original examples in #13106 because their sums were already expanded before substitution. Disabling distribution after construction left example 2 unchanged.

I found no other issue demonstrating the repeated replacement itself. I excluded the following close candidates.

- **#5651** concerns a missed denominator match. I got `1/2` for `(1/u).subs(u, 2)`. Bypassing the fraction branch lost the denominator match in the analogous symbol control.
- **#6419** lost `a/b` when `as_numer_denom()` cleared nested denominators. Commit `735647f3796` records the switch to `fraction`. I verified that `as_numer_denom()` gives `(b*(x+y), a+b*y)` for `(x+y)/(y+a/b)`. Today's `fraction` preserves `a/b` and substitution gave `(x+y)/(y+t)`. No distribution of a rational over a sum or repeated substitution was involved.
- **#31761** also uses line 1975. I traced `(x*y*sqrt(z**2)).subs(x*y, 1)` with `d = 1`. The residual base `z**2` with exponent `1/2` rejoins as `z`, independently of the fraction branch.
- **#1451 and #6441** report a coefficient counting error. `(4*x**2).subs(2*x, y)` now gives `y**2` with `d = 1`. **#19422** also has `d = 1` and fails to match the signed float coefficient. **#11230** has nested unevaluated products with no denominator, so the matcher never sees the flattened factors.
- **#5138 and #5159** describe recursion in older product code. The former's self-containing noncommutative example has denominator 1 and terminated here. The latter's traceback recurses on a residual product with a power pattern. **#6559** shows the fraction line in a traceback, but fails inside `ndiv` during numerator processing, before rebuilding the quotient.
- **#12576** explicitly applies the same rules twice and concerns a noncommutative power (`(A**3).subs(A**2, -1)` now gives `-A`). **#17135** and **#19078** concern successive rules and their order. **#28905** starts with an expanded sum and targets a sum and a square root.
- **#31792 and #31798** are pull requests. I used the discussion for context and excluded them from the issue list.

I did not search mpmath or the separate discussion archive, follow external links, or run historical releases, proposed patches or the full SymPy suite. The text search can miss indirect uses of substitution, especially patterns built in variables. I did not establish how far the failure extends to noncommutative products or bound variables.
