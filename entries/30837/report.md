All nine failures come from the same division in `roots_cubic`. Its general formula divides by a cube root `C` that vanishes in each failing case. The numerator vanishes there too. Substitution either discards the quotient early or evaluates it as `0/0`. This singularity belongs to the formula even when the polynomial has three distinct roots, as in `x**3 - 1`.

## Where the quotient enters

I ran the 18 checks on `3de2294ddc` with a Python profile hook recording the callers, local variables and returned roots of `roots_cubic` and `roots_binomial`. Both solvers called `roots`, via `_solve` in `sympy/solvers/solvers.py` line 1661 and `_solve_as_poly` in `sympy/solvers/solveset.py` lines 1041–1042. For the symbolic cubic, the nested function `_try_heuristics` in `roots` in `sympy/polys/polyroots.py` called `roots_cubic(f, trig=trig)` at line 1136. The three expressions it returned matched each solver's output as a set. Substituting directly into those expressions reproduced the failures without either solver or any matrix operations.

In `sympy/polys/polyroots.py`, `roots_cubic` tests the coefficients of the depressed cubic while constructing the expressions (lines 160–172, excerpted).

```python
u1 = None
if p is S.Zero:
    ...
elif q is S.Zero:
    ...
elif q.is_real and q.is_negative:
    u1 = -root(-q/2 + sqrt(q**2/4 + pon3**3), 3)

coeff = I*sqrt(3)/2
if u1 is None:
```

Neither symbol is literally zero, and `q.is_negative` returned `None` even for real `q`. All 16 symbolic calls therefore returned at line 180. Lines 176–180 of this branch read

```python
b, c, d = a, b, c  # a, b, c, d = S.One, a, b, c
D0 = b**2 - 3*c  # b**2 - 3*a*c
D1 = 2*b**3 - 9*b*c + 27*d  # 2*b**3 - 9*a*b*c + 27*a**2*d
C = root((D1 + sqrt(D1**2 - 4*D0**3))/2, 3)
return [-(b + uk*C + D0/C/uk)/3 for uk in [u1, u2, u3]]  # -(b + uk*C + D0/C/uk)/3/a
```

For `x**3 + p*x + q` the captured values were `D0 = -3*p` and `D1 = 27*q`. Each root is `p/(uk*C) - uk*C/3`, where `uk**3 = 1`. At `p=0`, `C**3 = 27*(q + sqrt(q**2))/2`. For real `q` this vanishes whenever `q <= 0`. For unrestricted symbols the same cancellation occurs at `q=-I` since the principal square root of `-1` is `I`.

## Why the observed answers differ

I substituted into the captured `C`, `D0/C` and roots separately. The order matters exactly as in the `x/y` example in `Basic.subs` (`sympy/core/basic.py`, lines 1104–1110). Lines 1231–1235 sort dictionary keys, putting `p` before `q` and `a` before `b` here. Lines 1242–1267 show when evaluation happens (excerpted).

```python
if simultaneous:  # XXX should this be the default for dict subs?
    ...
    for old, new in sequence:
        ...
        rv = rv._subs(old, d*m, original_new=new, **kwargs)
        ...
    ...
    return rv.xreplace(reps)
else:
    rv = self
    for old, new in sequence:
        rv = rv._subs(old, new, **kwargs)
```

* **Five failures with zeros.** Setting `p=0` first reduced `D0/C` to zero while `C` was still `(27*q/2 + 27*Abs(q)/2)**(1/3)` for real `q`. Setting `q=-1` then made the remaining term zero for all three roots. This accounts for ordinary substitution after both solvers at `(0,-1)`, after `solve` at `(0,-8)`, and after `solve` with unrestricted `(a,b)` at `(0,-1)` and `(0,-I)`. The matrix retains three zeros and the finite set collapses them to one.
* **Four failures with `nan`.** Setting `q=-1` first left `-3*p/(sqrt(108*p**3 + 729)/2 - 27/2)**(1/3)` for the quotient. Setting `p=0` then gave `nan`. Simultaneous substitution uses placeholders until the final replacement and likewise produced `nan` for the quotient. This accounts for the reversed order after `solve`, simultaneous substitution after both solvers at `(0,-1)`, and simultaneous substitution after `solveset` at `(0,0)`. At the origin the sequential zeros happen to be correct for `x**3`. Line 1220 reads `simultaneous = kwargs.pop('simultaneous', False)`. The report's spelling `simultaneously=True` gave the sequential result.

The discarded term matters. With `q=-1`, expanding `C**3` at zero gave `p**3 - p**6/27 + O(p**7)`. I obtained 1 for both `limit(p/C, p, 0, dir='+')` and the corresponding first root's right limit. The other two limits are `1/uk`, giving the remaining cube roots of unity.

As controls, I measured `C=3` at both `(0,1)` and `(6,-7)`, and nonzero `C` at `(-3,1)` and `(0,I)`. All passed. Both calls on the already specialized `x**3 - 1` reached `roots_binomial` at line 1179 instead. Even `roots_cubic(Poly(x**3 + p*x - 1, x))` followed by `p=0` returned all three correct roots because the sign of `q` was already known.

I checked exact substitutions and the indicated one-sided limit. I did not test floating-point conditioning near the singularity, all complex parameters, or the proposed alternative formulas.

## Related issues

I searched the SymPy tracker titles, bodies and comments for `roots_cubic`, Cardano, cubic equations, references to #30837 and the formula, and combinations of substitution, roots, solving, eigenvalues, `nan` and division by zero. I also checked the history of the formula. Two issues showed the same failure.

* **#31289, R9 only.** On master I ran `roots(3*x**3 + a**2*x**2 + a**3*x + 2, x)` and substituted `a=9` into each root. The same return at line 180 gave three `nan` values even before numerical evaluation. The recorded `(D0, D1, C)` specialized to `(0, -19665, 0)`. Substituting first gave three distinct roots via the `p is S.Zero` branch, consistent with the polynomial becoming `3*(x + 9)**3 - 2185`.
* **#21263, wrong roots for a shifted cube.** I ran `roots(x**3 + 3*x**2 + 3*x + 1 + y*z*t, x)` at `8ea451277e`, the parent of `53fec34214`. For Python 3.13 I supplied the missing `distutils.version.LooseVersion` import using `packaging.version.Version` from pip. The polynomial code was unchanged. The same formula at lines 167–170 already had `D0=0` and `D1=27*t*y*z`. The quotient disappeared during construction. At `(y,z,t)=(-1,1,1)`, `C` became zero and all three roots became `-1`, each with residual `-1`. This is the sequential failure shifted by one. On master this input has `p=0` from the outset, bypasses the quotient and gives three zero residuals.

I excluded the following candidates.

* **#13486 and #17563** also fail after specializing symbolic roots. I ran both quartic examples and recorded no calls to `roots_cubic`. In #13486, `roots_quartic` returned at line 372 symbolically and line 327 after specialization made its linear coefficient `f` zero. **#7102** discusses a separate quartic formula and **#14517** identifies division by zero in `_roots_quartic_euler` at `R=0`.
* **#3386** has fixed coefficients with `D0=4`. I found zero numerical residuals on master. **#23557** has `D0=1` for every `y` and all three residuals simplified to zero. **#14269** concerns simplifying a valid root. **#21471** concerns small imaginary parts from numerical evaluation.
* **#7584, #8438, #8937, #10613** and the cubic traceback in **#6762** concern an undecidable sign comparison before any roots are returned. **#21268** reports a non-Boolean key in coefficient translation. **#8755** reports an empty result despite three roots from `roots`. I got three solutions on master through the known-negative branch.
* **#3993** concerns a characteristic polynomial that I factored into linear and quadratic factors. **#16589** concerns a zero root shifted during postprocessing. **#2897, #12561** and **#31289 R2** concern filtering by assumptions. **#9913** reports a `RuntimeError` in repeated calls to `solveset_real`, and **#25941** describes numerical evaluation of the reciprocal of a vanishing real part. Neither shows this coefficient specialization.
* **#17449** concerns checking solutions of a coupled polynomial system, **#8516** a hang solving Vieta’s equations, and **#23637** missing solutions involving higher-degree factors. **#5067 and #23101** involve infinities or `nan` in exponential equations. None gives evidence of a vanishing `C` in the cubic formula.

I did not search mpmath, discussions or external links, or reproduce every historical traceback. I did not count the linked pull requests as issues.
