# SymPy #31702 — missing roots of a nested radical equation

I reproduced eight failures at `3de2294ddce790c550e4439ec7a61b4a0c094bfd`. Six come from choosing one inverse in `_solve`. The perturbed equation exposes an earlier choice of sign in `unrad` and an incomplete polynomial solve. The remaining failure is a false positive from a direct call to `checksol`.

I used Python wrappers around `_vsolve`, `_solve`, `roots` and `checksol` to record inputs and results. I also traced local values and exceptions with `sys.settrace`. The experiments that changed return values ran in memory. Line numbers below refer to `sympy/solvers/solvers.py` unless otherwise indicated.

## One inverse survives back-substitution

This accounts for **real x**, **positive x**, **real x unchecked includes 3**, **positive x unchecked includes 3**, **shifted centre** and **irrational roots**.

Write `f = sqrt(u) + sqrt(sqrt(u)) - 6`. For `u = x**2 + 7`, the call to `unrad` at line 1716 returns the equation `p**2 + p - 6` and the relation `p**4 - x**2 - 7`. The trace showed that the recursive solve gives both auxiliary values, 2 and −3, and that `_vsolve` returns both inverses, in the order `[-sqrt(p**4 - 7), sqrt(p**4 - 7)]`. In `_solve`, lines 1720–1724 read

```python
eq, cov = u
if cov:
    isym, ieq = cov
    inv = _vsolve(ieq, symbol, **flags)[0]
    rv = {inv.subs(xi) for xi in _solve(eq, isym, **flags)}
```

Both substitutions therefore use the minus sign. The only candidates I saw entering the original equation's check at lines 1769–1772 were `-3` and `-sqrt(74)`. Their residuals are 0 and 6. The latter comes from the inadmissible auxiliary value −3, since the principal fourth root of 81 is 3. For a positive symbol, `_solve` still returned `[{x: -3}]` and the assumption filter in `solve` (1266–1279) then removed it. With checking disabled both symbol declarations gave `[-3, -sqrt(74)]`. The missing 3 never reached either filter.

I reversed the list returned by `_vsolve` **only when called from line 1723**. This exchanged the retained and missing solutions.

| Input | Master | Reversed order |
|---|---|---|
| Real `x` | `[-3]` | `[3]` |
| Positive `x` | `[]` | `[3]` |
| Either, `check=False` | `[-3, -sqrt(74)]` | `[3, sqrt(74)]` |
| `u = (x - 5)**2 + 7` | `[2]` | `[8]` |
| `u = x**2 + 14` | `[-sqrt(2)]` | `[sqrt(2)]` |

For `x**2 + 16` both inverses give zero at `p = 2`. For `x + 7` there is only one inverse. The single square root control never called line 1723. All three results stayed unchanged.

## The perturbation changes the auxiliary equation

**perturbed solve finds root just below 3** also encounters line 1723, but the problem starts earlier. Let `d = (3 - 2*sqrt(2))**14`, `h = f + d*(x + 3)`, `R = sqrt(p**4 - 7)` and `B = p**2 + p - 6 + 3*d`. In the common-base case, `unrad` (3592–3597) does the following.

```python
inv = _vsolve(covsym**lcm - b, x, **uflags)
if not inv:
    raise NotImplementedError
eq = poly.as_expr().subs(b, covsym**lcm).subs(x, inv[0])
_cov(covsym, covsym**lcm - b)
return _canonical(eq, cov)
```

For `f`, replacing the base leaves no free `x`. Reversing the inverses at 3592 alone had no effect on the six examples above. For `h`, the term `d*x` survives. I verified by expansion that the returned equation is `B - d*R`, which describes `x = -R`. The positive branch requires `B + d*R = 0`.

At 60 digits, `nsolve(h, x, 3, prec=60)` gave `2.9999999998774083798855…`. Solving `B + d*R` near 2 independently gave `p = 1.9999999999770140712286…`, with the same positive `R`. At that point `B - d*R = -2*d*R` is about `-1.1493e-10`. Thus this value of `p` does not solve the auxiliary equation passed to line 1724.

There is a further reason the trace shows only `p = 2`, even with `check=False`. Recursive radical elimination squares away the sign. After expansion, `unrad` saw two radical terms involving `sqrt(2*p**4 - 14)` and `sqrt(p**4 - 7)`. It squared twice (3716–3719, 3731, then 3578–3580). I obtained the same degree-eight polynomial from either sign and verified exact divisibility by `B**2 - d**2*(p**4 - 7)` over `QQ<sqrt(2)>`. The polynomial therefore contains the nearby root as well.

In `_solve` the relevant lines are 1652, 1661–1662 and 1668–1671, with the default exception path at 1680–1681.

```python
poly = Poly(f_num, gens[0], composite=True)
# ...
soln = roots(poly, **solvers)
if sum(soln.values()) < deg:
    # ...
    try:
        soln = poly.all_roots()
    except NotImplementedError:
        if not flags.get('incomplete', True):
            ...
        else:
            pass
```

The traced domain was `ZZ[sqrt(2)]`. Factor degrees were 1 and 7 there, versus 1, 3 and 4 with `Poly(..., extension=True)`. I observed `roots` return `{2: 1}` and `all_roots` raise `NotImplementedError: sorted roots not supported over ZZ[sqrt(2)]` at `sympy/polys/rootoftools.py`, `ComplexRootOf._preprocess_roots`, lines 765–767. The default path retained the partial result. No nearby candidate reached checking. The polynomial observations can be reproduced from `h` directly.

```python
from sympy import Poly, roots
from sympy.solvers.solvers import unrad

aux, (p, relation) = unrad(h, x)
polynomial, cov = unrad(aux, p)
P = Poly(polynomial, p, composite=True)
print(P.domain, P.degree(), roots(P))
print([g.degree() for g, m in P.factor_list()[1]])
P.all_roots()  # raises outside _solve
```

Reversing only 3592 changed the auxiliary sign but still gave only `p = 2`. Reversing only 1723 gave **exactly** `[3]`, which became `[]` with `numerical=False, force=False`. As a separate probe I added the 80-digit approximation of the nearby `p` to the degree-eight `roots` result. With `check=False` it mapped to `-2.999999999877408…` in the original order and to `+2.999999999877408…` with 1723 reversed. This separates the incomplete candidate list from the sign used to recover `x`.

## An exact nonzero residual passes the numerical check

**perturbed default checksol at 3** fails independently of root generation. After `val = f.subs(sol)` (283), `checksol` reaches lines 350–358 on the first pass.

```python
if val.is_Rational:
    return val == 0
if numerical and val.is_number:
    if val is S.NaN:
        return False
    val_n = val.n(18).n(12, chop=True)
    if val_n is S.NaN:
        return False
    return (abs(val_n) < 1e-9) is S.true
```

The residual `6*d` is exact and irrational, with `is_zero == False`. I traced `val_n = 1.14929643859e-10` at line 358. It remains nonzero after chopping but passes the absolute threshold. With `force=False` alone the result stayed `True`. With `numerical=False` alone it became `False`. Lowering the exponent from 14 to 12 raised the residual to `3.90422467836e-9` and the same line returned `False`. This false positive explains why the order-reversal experiment returned exactly 3. On unmodified master `solve(h, x)` only checked `-3` against `h`. The nearby solution was already missing.

## Related issues

I found two matches for the numerical check and no verified duplicate of the inverse selection.

* **#27548, the larger integer example.** I ran `solve(K/a - 1/(100000000*a*x**2), x)`. For `K = 11000000000`, `_reject_by_denominator` (378–379) called `checksol` on the factor `x`. At both roots `±sqrt(110)/11000000000`, line 358 called the factor zero because its magnitude was `9.53462589245e-10`. Both roots disappeared. With `numerical=False` both returned. For `K = 1100000000` the magnitude was `3.01511344578e-9` and both survived by default.
* **#31286, S12.** I ran `checksol(x - 1, x, 1 + exp(-30))`, `checksol(x - 1, x, 1 + pi/10**12)` and `checksol(exp(x) - 1, x, Rational(1, 10**12))`. All three exact residuals had `is_zero == False`. All returned `True` at line 358 and `False` with `numerical=False`.

### Candidates excluded

* **#31286 S5 and S7.** I ran `unrad` on all three S5 examples. Each retained `x` in the auxiliary equation and had a single inverse for `x`. This is the two-base substitution at 3625–3626. In S7, `checksol(x*y - 2*sqrt(y**2), {x: 2})` changed from `True` to `None` with `force=False`, a free-symbol assumption problem.
* **#8679 and #21026.** The change of variable in each has one inverse for `x`. I got `[0]` for the former and `[1, 2]` for the latter. The proposed 10 in #21026 gives a nonzero complex residual under principal cube roots.
* **#8622, #21852 and #11184.** I got empty change-of-variable lists from `unrad` in all three. They concern a sign during exponentiation, a single radical and a spurious `solveset` result, respectively.
* **#10226 and #22584.** Both hit the unsupported sorted-root operation. I got a `ConditionSet` for the former's quintic in `solveset`. For the latter, a single radical led directly to a parametric quintic over `ZZ[T_i]` with no change of variable and no roots found. I treated the shared fallback limitation as insufficient for a match. Neither lost one of two inverses or split an algebraic coefficient into two radical terms.
* **#10462 and #23510.** These reject genuine solutions after loss of precision. I traced #10462 at 1873 to a computed residual of `1.86264514923e-9` for an exact zero. #23510 describes a floating-point candidate above the threshold. Here a correctly evaluated nonzero exact residual falls below it.
* **#10398 and #27381.** Both concern candidates with free parameters. The former depends on the principal branch at different parameter values. I got `None` from `checksol` on the latter’s disputed candidate, `-3*a/(4*sqrt(1-a**2)+5)`. Neither establishes a small nonzero numeric residual accepted as zero.
* **#7116 and #31730.** The former concerns conversion of a floating-point coefficient and now gave `[9.0e-16*a]` with renamed symbols. For the latter's inconsistent system the three checks on `{y: 0}` gave `[None, None, True]`. The contradictions remained symbolic.

### Scope

I searched SymPy issue bodies and comments for `unrad`, `_vsolve`, nested and fourth roots, `checksol`, tolerances, `all_roots` and incomplete polynomial results, and screened titles for missing solutions. I excluded pull requests, including #31705, #31736 and #31373. I did not search mpmath, discussions or attachments, rerun every keyword hit, or test older releases. I did not run the full solver suite, classify all complex roots of the perturbed polynomial or test other choices of radical branches in general.
