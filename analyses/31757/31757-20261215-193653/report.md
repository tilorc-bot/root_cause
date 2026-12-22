# Issue 31757 — Loss of factor order in `combsimp`

All eight failures have one cause. When `_gamma_as_comb` recognizes a factorial ratio as a binomial, it reconstructs the **entire product** from a dictionary of total exponents. The dictionary records the first occurrence of each base. It cannot distinguish `a*b*a` from `a**2*b`, although these products differ for noncommuting `a` and `b`.

## Where the value changes

Line numbers refer to SymPy `3de2294ddc`. In `sympy/simplify/simplify.py`, `simplify` calls `nc_simplify` at lines 658–659 and later calls `combsimp` at lines 746–749.

```python
    if expr.has(CombinatorialFunction, gamma):
        # expression with gamma functions or non-integer arguments is
        # automatically passed to gammasimp
        expr = combsimp(expr)
```

In `sympy/simplify/combsimp.py`, `combsimp` rewrites the input in terms of gamma functions at line 51. The gamma arguments here are integers, so execution reaches lines 56–57.

```python
    expr = _gammasimp(expr, as_comb = True)
    expr = _gamma_as_comb(expr)
```

`_gamma_as_comb` rewrites the gammas as factorials (line 68) and applies its local function `f` bottom up (line 115). For every product, line 73 computes `rvd = rv.as_powers_dict()`. In `sympy/core/mul.py`, `Mul.as_powers_dict` adds exponents across all positions (lines 1282–1287).

```python
        d = defaultdict(int)
        for term in self.args:
            for b, e in term.as_powers_dict().items():
                d[b] += e
        return d
```

`Expr.as_powers_dict` explicitly warns about loss of noncommutative order (`sympy/core/expr.py`, lines 2016–2022). The error occurs when `f` uses the totals to rebuild the product. Lines 76–84 extract factorial arguments by numerator and denominator and zero the factorial entries. Lines 94–104 match `k + (n - k) = n`, set `hit = True` and add the binomial to the dictionary. Lines 109–113 then select the return value.

```python
        if hit:
            return Mul(*([k**rvd[k] for k in rvd] + [factorial(k)
                    for k in nd_fact_args[0]]))/Mul(*[factorial(k)
                    for k in nd_fact_args[1]])
        return rv
```

## Experimental evidence

I ran the unchanged `repro.py` against the clean tree under `sys.settrace`, recording the inputs and returns of the simplifiers and the locals of `f`. All eight failing checks reached the reconstruction above.

* For both `simplify` and `combsimp`, the `binomial aba` and `factorial ratio aba` checks reached line 57 with the same expression, `gamma(n+1)*a*b*a/(gamma(k+1)*gamma(n-k+1))`. In `f`, `rv.args` still ended in `(a, b, a)`. At line 74 the corresponding entries were already `{a: 2, b: 1}`. The factorial lists went from `[[n], [k, n-k]]` to `[[], []]`, and `f` returned `binomial(n, k)*a**2*b`.
* Both `at matrices` checks received that same wrong symbolic result before substitution. With the supplied matrices, `AB = diag(1, 0)` and `A**2 = 0`. At `(n, k) = (3, 1)` the original gives `3A` and the reconstructed expression gives zero.
* In `combsimp binomial bab` and `combsimp binomial abab`, the entries were respectively `{b: 2, a: 1}` and `{a: 2, b: 2}`, yielding `b**2*a` and `a**2*b**2` times the coefficient. The passing `simplify binomial abab` check took a different path through `nc_simplify`, which had already formed `(a*b)**2`. The outer dictionary kept `a*b` as a single base with exponent 2.

I also called `_gamma_as_comb` directly with the gamma ratio above multiplying either `a*b*a` or `a**2*b`. Both returned the latter product times the binomial. Changing only `gamma(n-k+1)` to `gamma(n-k+2)` left the two factorial products with equal power dictionaries but prevented a match. The helper now returned each product in its original order. The single-factorial control exits even earlier at line 84. This isolates the effect of using the dictionary on a match.

As a separate control, `combsimp(binomial(n,k)*a*b*c).xreplace({c: a})` preserved `a*b*a` with a fresh noncommutative `c`. Making that replacement before calling `combsimp` gave `a**2*b`. This also explains why the distinct bases in the `ba` control kept their order.

I did not test all possible nested products, noninteger parameter domains or custom noncommutative classes, or run the full SymPy suite.

## Related issues

I found no other issue with evidence of this cause. I searched the local SymPy issue titles, bodies and comments for `31757`, `_gamma_as_comb`, `combsimp`, `gammasimp` and `as_powers_dict`, and cross-checked binomial, factorial and gamma references against noncommutativity, operator, matrix and factor-order terms. I also searched mpmath items for `combsimp` and `_gamma_as_comb`. The direct match #31764 is a pull request.

I traced the following candidate examples on master, checking whether they reached the reconstruction at line 110.

* **#3741 and #6280** reported `combsimp` errors on `X*Y - Y*X` with symbols and quantum operators respectively. Both commutators survived unchanged. Neither contains a factorial match. The historical reports also predate the addition of this helper in `22abf8c122` (2017).
* **#6249** uses the same commutator with 3-by-3 `MatrixSymbol` objects. On master `combsimp` raised a matrix/scalar `TypeError` during factoring inside `_gammasimp`, before calling the helper.
* **#25572, #25590 and #25632** concern trigonometric coefficients and reversed products. The two `simplify` examples preserved `b*a`, and `TR8` preserved both orders in the commutator. **#25086** recursed in `exptrigsimp` on adjoint exponentials and **#28001** preserved `a*Dagger(a)**2*a`. None called `combsimp`.
* **#27091** also describes separated copies of a factor moving together. Its direct `_unevaluated_Mul` call returned `(2, x, a, b, a)` as the arguments. **#26041** still factored `a**2 + 2*a*b + b**2` as `(a+b)**2`. Both operations bypassed `combsimp`.
* **#31283** S8 lost a commutator in `dotprodsimp` without calling `combsimp`. W3 raised on a floating gamma offset before the helper, and W4 returned zero for `combsimp(ff(m-1, m))` without reaching line 110. F2 also mentions `as_powers_dict`. Its `TR2i(sin(x)/(2*cos(x)+2)**2, half=True)` lost a scalar exponent and returned `tan(x/2)/2` without calling `combsimp`.
* **#14612** gave zero for both scalar differences without reconstruction. **#14528** returned a reciprocal factorial product for `combsimp(binomial(1,k))` without a match. **#13739** did reach line 110 for the augmented factorial ratio with integer parameters and returned `binomial(n,k)/n**k` correctly. Its complaint concerns obtaining that scalar form and performance.

I also screened these reports by reading their examples.

* **#6341, #7135 and #9699** concern missed scalar factorial simplifications. **#9785** concerns how to choose gamma or combinatorial forms. **#6878** concerns a rising factorial with a negative base, **#6444** a scalar gamma test failure, and **#31275** V225 the validity of binomial symmetry for signed integers. None involves separated noncommuting factors.
* **#6575** reports a polynomial exception with a single noncommuting symbol, **#13946** a missed common factor, and **#23543** an indexing error during `nc_simplify`. **#31279** E12 concerns the direction of factor extraction in `extract_multiplicatively`. None has a combinatorial coefficient.

I did not replay historical versions, check every example in multi-issue surveys, or search discussions and external links. Keyword searches can miss reports where the coefficient or the noncommuting factors arise only during evaluation.
