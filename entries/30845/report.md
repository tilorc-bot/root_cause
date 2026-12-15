SymPy checks for Gaussian domains before converting `CC` to `QQ_I`, then rejects the Gaussian integer ring `ZZ_I` in both the univariate and multivariate factorization routines.

## Where the error arises

In `sympy/polys/factortools.py` at `3de2294ddc`, `dmp_factor_list` delegates to `dup_factor_list` for one variable (1550–1551). The order of operations in `dup_factor_list` matters (1480–1495).

```python
    elif K0.is_GaussianRing:
        coeff, factors = dup_zz_i_factor(f, K0)
    elif K0.is_GaussianField:
        coeff, factors = dup_qq_i_factor(f, K0)
    else:
        if not K0.is_Exact:
            K0_inexact, K0 = K0, K0.get_exact()
            f = dup_convert(f, K0_inexact, K0)
        else:
            K0_inexact = None

        if K0.is_Field:
            K = K0.get_ring()

            denom, f = dup_clear_denoms(f, K0, K)
            f = dup_convert(f, K0, K)
```

Both Gaussian tests are false for `CC`. In `sympy/polys/domains/complexfield.py`, `ComplexField.get_exact` executes `return QQ_I` (153). In `domains/gaussiandomains.py`, `GaussianRationalField.get_ring` executes `return ZZ_I` (730). By then the Gaussian cases have been passed. The remaining tests in `dup_factor_list` (1499–1511, abridged) both fail for `ZZ_I`.

```python
        if K.is_ZZ:
            coeff, factors = dup_zz_factor(f, K)
        elif K.is_Poly:
            ...
        else:  # pragma: no cover
            raise DomainError('factorization not supported over %s' % K0)
```

The message names the converted field `K0` (`QQ_I`), although the tests are on the ring `K` (`ZZ_I`). For two variables, `dmp_factor_list` repeats this logic independently. Its Gaussian cases are at 1560–1563, followed by these lines (1565–1595, abridged).

```python
        if not K0.is_Exact:
            K0_inexact, K0 = K0, K0.get_exact()
            f = dmp_convert(f, u, K0_inexact, K0)
        ...
        if K0.is_Field:
            K = K0.get_ring()
            ...
        if K.is_ZZ:
            ...
        elif K.is_Poly:
            ...
        else:  # pragma: no cover
            raise DomainError('factorization not supported over %s' % K0)
```

## Why the checks differ

I ran the examples against the clean tree with `sys.settrace`, recording calls, local domains and exceptions. All eight failures reached one of those two raises.

| Checks | First raise in factortools.py | Observed result |
| --- | --- | --- |
| `CC x**2 + 1`, `CC x**2 - 1`, `CC linear`, `CC repeated root` | `dup_factor_list` line 1511 | `DomainError` |
| `CC bivariate irreducible`, `CC x**2 - y**2` | `dmp_factor_list` line 1595 | `DomainError` |
| `factor CC x**2 + 1`, `factor CC x**2 - 1` | `dup_factor_list` line 1511 | One quadratic instead of two linear factors |

`Poly.is_irreducible` in `sympy/polys/polytools.py` (4504) executes `return f.rep.is_irreducible`. The observed representation was `DMP_Python`. Its property in `polyclasses.py` (1918) executes `return dmp_irreducible_p(f._rep, f.lev, f.dom)`. In `factortools.py` (1652), `_, factors = dmp_factor_list(f, u, K)` raises before any factor count or multiplicity can be examined.

For each quadratic `p`, I compared `p.rep.factor_list()`, `p.factor_list()` and `factor(expr, domain=CC)`. The first raised. The other two executed line 3428 of `Poly.factor_list` in `polytools.py` (3422–3428).

```python
            try:
                coeff, factors = f.rep.factor_list()
            except DomainError:
                if f.degree() == 0:
                    return f.as_expr(), []
                else:
                    return S.One, [(f, 1)]
```

The trace showed `_symbolic_factor_list` calling this method (6785–6787). Its fallback supplies the whole polynomial as a single factor, so `factor` returned `1.0*x**2 + 1.0` and `1.0*x**2 - 1.0`.

## Isolating the domain change

For each of the six polynomials I saved the dense coefficient lists after conversion to `QQ_I` and again after clearing denominators and converting to `ZZ_I` (lines 1491 and 1499, or 1571 and 1579). All denominators were one. I called `dmp_factor_list(f, u, domain)` afresh on each saved list with its corresponding domain and the same level `u`. All twelve calls succeeded. Both domains gave the pairs `x ± I`, `x ± 1` and `x ± y`, preserved `x + I` and the irreducible bivariate polynomial, and gave `x - I` with multiplicity two for the square.

This isolates the failure to how the converted domain is selected for factorization. The same coefficients work when the Gaussian domain is known at entry. I also traced `Poly(x**2 - 1, domain=RR).is_irreducible`. It converted through `QQ` to `ZZ`, passed the integer-ring test and returned `False`.

I did not test arbitrary floating-point coefficients, higher dimensions or other backends. These runs do not establish general numerical factorization semantics for `CC` or exercise conversion of successful Gaussian factors back to `CC`.

## Related issues

I found no other reported failure attributable to this cause. I searched the offline SymPy issues and comments for the error text, `is_irreducible`, both dense factorization function names, and factorization or partial fractions with Gaussian domains, `CC` or complex floating-point inputs. References to #30845 led to pull requests #30847, #30848 and #30901. I excluded pull requests.

- **#14371** was the closest match. On master, `apart(z**2/(z+2+1j)**2, full=True)` hit line 1511 four times, each time for a linear polynomial. The fallback was correct for those inputs. Multiplying the result by the denominator, subtracting `z**2` and calling `cancel` gave zero. The reported division failure dates to 2018, before commit `2e331a5e3f` introduced `CC.get_exact() -> QQ_I` in 2023.
- **#5530 and #5664** report a missing representation attribute. I got `True` for both `Poly(x, x).is_irreducible` and the second issue's quadratic modulo 2. **#20582, #21430 and #21512** use successful irreducibility checks in discussions of eigenvalues or minimal polynomials.
- **#8754, #13149, #24481 and #25352** involve real floats. I traced the expanded bilinear examples, the `5.9999` partial fraction and the `F1.factor()` example respectively. Their inexact factorization calls used `RR` and raised no domain error. **#14550** also uses real division. **#11795** reports polynomial division failure with real coefficients.
- **#21180** also returns an unsplit polynomial. I reproduced that with `factor(Poly(...))` over `ZZ`, but its `Poly.factor_list()` correctly gave `x + 3` twice and `x**2 - 5` once. **#20985** concerns construction of a coefficient domain. Its degree example returned 1 without entering the factorization routines.
- **#19688** used `QQ<I>` in my trace and returned `(x + I*y)**2`. **#26497** concerns lost multivariate factors over exact domains. Its reduced `ZZ_I` example retained `z + 1` and both Gaussian factors here. **#26577** concerns different domains for numerator and denominator. **#27458** shows entry into `dmp_zz_i_factor` in its traceback. I traced the reduced **#27498** example through that same Gaussian routine successfully. Those paths already have exact inputs.
- **#31289** T11 raised `NotAlgebraic` before factorization in my run. F1's `extension=I` example entered factorization over `QQ<I>` and timed out after three seconds. F2 concerns Berlekamp factorization over a finite field.

I screened search hits for relevant examples. I did not rerun every historical example, search discussions or inspect external links. For mpmath I searched only for the exact error and the SymPy function names.
