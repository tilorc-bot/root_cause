`roots_cubic` returns a formula that divides by a radical `C` which vanishes for the reported parameter values. At that point the quotient is `0/0`. Substitution order determines whether the quotient disappears early or evaluates to `nan`. This accounts for all 12 failing checks.

## Where the singularity enters

On `3de2294ddc` I ran `repro.py` with a Python profiler recording returns from the root routines. Every failing check reached line 180 of `sympy/polys/polyroots.py`. Both `_solve` in `sympy/solvers/solvers.py:1661` and `_solve_as_poly` in `sympy/solvers/solveset.py:1041` called `roots`, whose `_try_heuristics` called `roots_cubic` at line 1136. I also called `roots_cubic(Poly(x**3 + p*x + q, x))` directly. Its three expressions matched those of each public API as an unordered set, and substituting into them individually reproduced both failures.

In `roots_cubic`, the tests at lines 161–169 include `if p is S.Zero:`, `elif q is S.Zero:` and `elif q.is_real and q.is_negative:`. With independent real symbols, neither coefficient is identically zero and the sign of `q` is unknown. The `if u1 is None:` branch at line 172 therefore returns the generic formula at lines 176–180.

```python
b, c, d = a, b, c  # a, b, c, d = S.One, a, b, c
D0 = b**2 - 3*c  # b**2 - 3*a*c
D1 = 2*b**3 - 9*b*c + 27*d  # 2*b**3 - 9*a*b*c + 27*a**2*d
C = root((D1 + sqrt(D1**2 - 4*D0**3))/2, 3)
return [-(b + uk*C + D0/C/uk)/3 for uk in [u1, u2, u3]]  # -(b + uk*C + D0/C/uk)/3/a
```

For finite coefficients, `C=0` requires `sqrt(D1**2 - 4*D0**3) = -D1`. Squaring gives `D0=0`, and the principal square root determines whether the cancellation actually occurs.

The recorded locals for the depressed cubic gave `D0 = -3*p`, `D1 = 27*q`. Each root is `p/(uk*C) - uk*C/3` for a cube root of unity `uk`. At `p=0`, `C**3 = 27*(q + Abs(q))/2` for real `q`. Thus `C=0` for every nonpositive real `q`, even though `x**3 - 1` has three simple roots. The returned expressions carry no case distinction for this specialization.

## Why the results differ

I traced `Basic.subs` in `sympy/core/basic.py`. Line 1220 reads `simultaneous = kwargs.pop('simultaneous', False)`. Lines 1222–1235 sort dictionary replacements, and lines 1242–1267 implement the two evaluation orders. The decisive lines are excerpted below.

```python
if simultaneous:  # XXX should this be the default for dict subs?
    # ...
    return rv.xreplace(reps)
else:
    rv = self
    for old, new in sequence:
        rv = rv._subs(old, new, **kwargs)
```

- **Ordinary substitution.** Both insertion orders of the dictionary produced the sequence `[(p, 0), (q, -1)]`. At the first step `p/C` became zero, leaving just `-(27*q/2 + 27*Abs(q)/2)**(1/3)/3` for `uk=1`. The second step set that to zero too. The other two roots lost the same quotient. This explains the zeros from `solve`, `roots` and `solveset` for `x**3 - 1`, including the spelling `simultaneously=True` which left the flag false. A set collapses repeated values to one element.
- **Simultaneous or q first.** Simultaneous replacement uses dummy symbols until the final `xreplace`. With `q=-1` first, the quotient still contains `p` in both numerator and denominator. In both cases the last operation evaluates `0/0`, giving three `nan` values or the singleton `{nan}`. This is the same distinction documented for `x/y` at lines 1104–1110.
- **Other failing inputs.** At `(0,-8)` I measured the same zero and `nan` outcomes. At `(0,0)` ordinary substitution happens to give the correct triple root, while simultaneous substitution still gives `{nan}`. With unrestricted symbols `u,v` in place of `p,q`, setting `u=0, v=-I` gives `sqrt(729*v**2) = 27*I`, cancelling `27*v`. Again the ordinary result is three zeros. The passing controls `v=I` and real `q=1` both gave nonzero `C`.

I checked the lost term by using `cancel` on the difference between the two sides of this identity for `C != 0`.

```text
(p/C)**3 = (sqrt(729*q**2 + 108*p**3) - 27*q)/54
```

With `q=-1`, SymPy's right-hand limits as `p` tends to zero were 1 for both `p/C` and the first root. Dropping the quotient loses the entire limiting value. In the passing checks that set `p=0` before solving, the trace showed `roots_binomial`. Setting only `q=-1` before solving instead reached the known-negative branch of `roots_cubic`, with `u1=-1` at `p=0`.

I tested exact inputs from the checks and the related cases below. I did not survey floating-point accuracy, all complex branch boundaries or the proposed alternative formulas.

## Related issues

**#31289, R9 — duplicate.** I ran `roots(3*x**3 + a**2*x**2 + a**3*x + 2, x)` and substituted `a=9` into each root. All three gave `nan`. The same line 180 returned the expressions, and the recorded `(D0, D1, C)` specialized to `(0, -19665, 0)`. Specializing first took the `p is S.Zero` branch and gave three roots with exact zero residuals. The polynomial is then `3*(x+9)**3 - 2185`. This is the same failure on specializing a symbolic cubic, with a shift and a single parameter.

**#21263 — same cause, historically.** I ran `roots(x**3 + 3*x**2 + 3*x + 1 + t*y*z, x)` on `8ea451277e`, the parent of `53fec34214`. With real symbols and `Q=t*y*z`, the old `p is S.Zero` branch left `u1` unset when the sign of `Q` was unknown. The trace showed the same generic formula at lines 169–170 with `D0=0` already and `D1=27*Q`. It dropped the quotient during construction, leaving a radical whose cube is `27*(Q + Abs(Q))/2`. All three residuals simplified to `(Q - Abs(Q))/2`. At `t=z=1, y=-1` all roots became `-1`, each with residual `-1`. I also matched the three expressions by simplifying their differences from the #30837 roots after setting `p=0`, then `q=Q`, and shifting by `-1`. Here the depressed linear coefficient was identically zero from the outset. On `53fec34214` and master that narrower case bypassed the generic formula and the symbolic residuals vanished, while #30837 still failed. For the two historical checkouts on Python 3.13 I supplied `packaging.version.Version` as the missing `distutils.version.LooseVersion` for imports.

### Other candidates ruled out

- **#13486 and #17563.** I substituted both reports' coefficients into generic `roots_quartic` results. Both gave incorrect values, but the trace returned from line 372 without calling `roots_cubic`. The quartic formula has its own division `2*f/w` at line 344. **#14517** concerns a zero resolvent root in `_roots_quartic_euler`, which calls `roots` with `cubics=False`.
- **#3386 and #23557.** For their cubics I recorded `D0=4` and `D0=1` respectively, ruling out `C=0`. All residuals evaluated to zero at 20 digits with chopping, using `y=-1/10` for #23557.
- **#31289 R2 and #12561.** These concern real-root filtering. For R2's `x**3 - 3*x + 1` I found nonzero `C` and three valid roots before `filter='R'` returned an empty dictionary. #12561 retains nonreal roots of `x**3 - x + 1` where `D0=3`.
- **#7584, #8438 and #8937** report a truth-value exception at the old symbolic comparison `q < 0`. **#8755** reports an empty `solve` result with working `roots`. **#21268** fails while partitioning coefficients in `_try_translate`. Each fails before any reported substitution into cubic roots.
- **#9120, #21471, #14690 and #24083** concern imaginary components or complex-looking forms for real roots with numerical coefficients. **#14269** concerns simplification of a zero residual. **#16589** concerns translation of a separately extracted zero root. None shows the vanishing denominator here.
- **#31761** replaces a product and changes an unrelated square root. Here the square root correctly becomes `27*Abs(q)`. **#10086** has `nan` in a piecewise fallback. **#17449** concerns checking solutions of a coupled system. **#31286 V2** concerns checking radical equations after eliminating radicals. Their examples do not specialize symbolic cubic coefficients to make `C=0`.

I searched the local SymPy and mpmath issue titles, bodies and comments for the issue numbers, `roots_cubic`, Cardano, cubic and third-degree terminology, formula fragments, and combinations of substitution, solver, eigenvalue, wrong-result and `nan` terms. I screened the hits for the same division in the same routine. I did not search external links or attachments, exhaustively review discussions or pull requests, or rerun every historical version mentioned in rejected reports.
