SymPy's `evalf_mul` discards finite factors when it encounters infinity. With automatic evaluation disabled, it can also recurse on an unchanged product of complex infinities. Separately, `evalf_log` recurses on an unchanged two-argument logarithm, and `evalf_prod` mistakes a difference of integer bounds for a symbolic expression and enters a summation that fails.

I ran the 20 checks on master (`3de2294ddc`) and used Python's `sys.settrace` on individual calls to inspect the arguments, local variables and branches below. Ten checks failed. Line numbers refer to this checkout.

## Multiplication by infinity

In `sympy/core/evalf.py`, `evalf_mul` collects the numerical results of the factors and a separate list of infinities (lines 701–720).

```python
for arg in flat_factors:
    result = evalf(arg, working_prec, options)
    results.append(result)
    if result is S.ComplexInfinity:
        special.append(result)
        continue
    if result[0] is None:
        if result[1] is None:
            has_zero = True
        continue
    num = Float._new(result[0], 1)
    if num is S.NaN:
        return fnan, None, prec, None
    if num.is_infinite:
        special.append(num)
if special:
    if has_zero:
        return fnan, None, prec, None
    from .mul import Mul
    return evalf(Mul(*special), prec + 4, {})
```

### Four wrong signs

I traced `Mul(*args, evaluate=False).evalf()` with ordinary global settings. At line 716 the real part of each negative integer in `results` still had sign bit 1. In every case `has_zero` was false.

| Check | `special` | Returned | Expected |
| --- | --- | --- | --- |
| `-1 times oo` | `[oo]` | `oo` | `-oo` |
| `-1 times -oo` | `[-oo]` | `-oo` | `oo` |
| `oo times -3` | `[oo]` | `oo` | `-oo` |
| `-2 times -oo` | `[-oo]` | `-oo` | `oo` |

Line 720 uses only `special`. It returns before the loop over `results` at line 747 can accumulate signs with `direction += 2*s` (758). Changing the finite factor from `-3` to `3` while holding the product unevaluated left the result unchanged for either infinity. Ordinary multiplication before `evalf` gave opposite signs. The positive-factor controls and the two-negative-factor control pass because the discarded factors have positive product. Replacing infinity by 7 in the held product with `-1` reached line 758 twice and gave `-7.0`.

### Two recursive products of complex infinities

For `zoo times zoo` and `three zoo factors` under `evaluate(False)`, **every** factor enters `special`. Line 720 then reconstructs the original product. In `sympy/core/operations.py`, `AssocOp.__new__` (94–99) takes the following branch before normal flattening.

```python
if evaluate is None:
    evaluate = global_parameters.evaluate
if not evaluate:
    obj = cls._from_args(args)
    obj = cls._exec_constructor_postprocessors(obj)
    return obj
```

I called `Mul(zoo, zoo)` and `Mul(zoo, zoo, zoo)` directly. Both reduced to `zoo` by default and retained their full argument tuples with evaluation off. In the failing calls, successive entries to `evalf_mul` had the same arguments at 57, 61, 65 and 69 bits. The recursion continues until `RecursionError`. For `zoo times 2`, only `[zoo]` remains. Even with evaluation off, `AssocOp._from_args` (126–127) executes `elif len(args) == 1:` followed by `return args[0]`, so the recursive call receives an atom.

## Logarithms with an explicit base

Both `log(2, 3)` and `log(8, 2)` with evaluation off fail in `sympy/core/evalf.py`, `evalf_log` (1022–1024).

```python
if len(expr.args)>1:
    expr = expr.doit()
    return evalf(expr, prec, options)
```

I verified that `log.doit is Basic.doit`. In `sympy/core/basic.py` (2107–2109), the default path ends with `return self.func(*terms)`. Rebuilding the logarithm uses `Application.__new__` in `sympy/core/function.py` (335, 343–346).

```python
evaluate = options.pop('evaluate', global_parameters.evaluate)
# ...
if evaluate:
    evaluated = cls.eval(*args)
    if evaluated is not None:
        return evaluated
```

With evaluation off, reconstruction skips `log.eval`. Calling `doit()` directly returned an equal two-argument log in each case. The trace showed that same expression before and after line 1023, repeatedly at 74 bits for `evalf(20)`, until `RecursionError`. With default evaluation, the same initially unevaluated inputs became `log(2)/log(3)` and `3` at line 1024.

The one-argument controls bypass this branch. The complex log calls `evalf_log` on `log(Abs(1 + I))` (1048–1049). Both this inner absolute value and the standalone `Abs` check reached the numerical `mpc_abs` call in `get_abs` (272) and completed.

## Products with integer bounds

For both `product 1 to 4` and `product 2 to 5`, the products were constructed before entering `evaluate(False)`. The first divergence is in `sympy/core/evalf.py`, `evalf_prod` (1404–1408).

```python
if all((l[1] - l[2]).is_Integer for l in expr.limits):
    result = evalf(expr.doit(), prec=prec, options=options)
else:
    from sympy.concrete.summations import Sum
    result = evalf(expr.rewrite(Sum), prec=prec, options=options)
```

`Integer.__sub__` in `sympy/core/numbers.py` (1961–1970) guards integer arithmetic with `if global_parameters.evaluate:`. With evaluation off, subtracting the actual bounds gave an `Add` (`1 - 4` or `2 - 5`). Its structural flag `is_Integer` was false. By default both differences were the integer `-3`, and line 1405 produced 24 and 120.

I traced line 1408 through `exp(Sum(1*log(n), ...))`, `evalf_exp`, `evalf_pow` and `evalf_sum`. The finite upper bound rules out the infinite-series path (1425–1426). At lines 1436–1439 the first Euler–Maclaurin call uses `m = n = 2**i * prec` with `i = 1` and `prec = 67`. In `sympy/concrete/summations.py`, `Sum.euler_maclaurin` (804–806) tries to cap the number of terms.

```python
if m:
    if b.is_Integer and a.is_Integer:
        m = min(m, b - a + 1)
```

Each endpoint still passes the test. The length remains an `Add`, and the comparison remains a `StrictLessThan`. Python's `min` requires its truth value, so `Relational.__bool__` raises `TypeError` (`sympy/core/relational.py`, 900–905). I reproduced both exceptions with just `min(134, b - a + 1)` on the SymPy bounds. The comparisons were `(4 - 1) + 1 < 134` and `(5 - 2) + 1 < 134`. Both returned 4 by default. Evaluating `Sum(log(n), (n, a, b))` alone with evaluation off failed at the same line with `m = 114`, isolating the second failure from the product dispatch.

I did not test arbitrary precision ranges, noncommutative factors or general symbolic products, or establish when each defect first appeared.

## Related issues

**#31279, E13 only.** For `v = oo*(1 + I)`, I ran `v.evalf()`, `float(v)` and `complex(v)` and obtained `oo`, `inf` and `(inf+0j)`. All three traces reached the same early return at line 720 with `special == [oo]`. In this case `evalf_mul` collects the finite factor separately with `coeff *= pair` (687). At line 716, `(coeff.a, coeff.b, coeff.q)` was `(1, 1, 1)`, representing `(1 + I)/1`. The return skips `real, imag = coeff.as_rationals()` (742) as well as the sign loop. This loses the finite factor's direction just as it loses a negative factor's sign in #30925. With `Mul(7, 1 + I, evaluate=False).evalf()` the same coefficient survived and I got `7.0 + 7.0*I`.

I excluded the following close matches.

* **#30874** also involved recursion with evaluation off. Its `And(Eq(...))` and reduced `Mul(-1, I).evalf()` both completed. The latter returned through the pure imaginary branch (666–671). The old `(args[-1]*arg).expand()` operation removed in `6452b07714` was separate from the infinity return.
* **#6205** reported `nan` from ordinary `zoo*zoo` during construction. That expression now gives `zoo`. **#3802** and **#7765** also concern ordinary multiplication at construction, with `pi-1` and a float respectively. **#22453** concerns addition of infinities.
* **#5412** concerned `N(oo*I)` and `N(oo + oo*I)`. I got `oo*I` and `oo + oo*I`, with no visit to line 720. **#6660** concerned a NaN from `sin(oo)` entering ordinary numerical multiplication. I got `AccumBounds(-2, 2)` for `(2*sin(oo)).n()`.
* **#4945, #21147 and #21076** reported zero from division by zero. I obtained `zoo` for the integer-zero examples. Each reached line 720 with one `zoo` and a positive finite multiplier. The floating-zero case in #21076 raised in `evalf_pow` before the special return.
* **#9469** ignored the base. Its `log(100, 10, evaluate=False).evalf()` yielded 2 here. Commit `d0318d8dfc` added the two-argument branch after that report.
* **#7651** predates `evalf_prod` (added in `cf81245335`). Its product from 1 to 10 now gave 3628800. **#8417** still raised, but the upper bound is a free symbol even with evaluation enabled. The trace skipped line 806 and failed on `abs(term_evalf) < eps` at line 849. **#27112** has a dependent inner bound and multiple limits. Its product stayed unevaluated, with `evalf_sum` rejecting multiple limits at 1418–1419.
* **#8319** has an infinite upper bound and **#21888** an imaginary lower bound. Neither has the two integer endpoints required for line 806. **#25616** uses a matrix Kronecker product, outside `evalf_prod`.

I searched the local SymPy issue titles, bodies and comments for the evaluator names, `evaluate(False)`, numerical calls involving infinities, products and logarithms, and the specific multiplication and bound expressions. I screened the closest examples manually. I did not search mpmath issues or discussions, rerun historical releases, or exhaustively test indirect callers of `evalf`.
