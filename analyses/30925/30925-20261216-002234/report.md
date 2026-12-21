# Why numerical evaluation fails in #30925

The 12 failing checks have four causes in SymPy. The infinity shortcut in `evalf_mul` discards finite factors, losing their signs. Under `evaluate(False)`, that shortcut can also rebuild the same product indefinitely, `evalf_log` retries an unchanged two-argument logarithm, and `evalf_prod` sends concrete bounds into a summation that cannot compare the unevaluated term count.

I ran all 25 checks on `3de2294ddc` and used Python line tracing to record the expressions, branch choices and local variables in separate runs. Line numbers refer to that commit. The distinction between a constructor's `evaluate=False` and the surrounding `with evaluate(False)` matters here. Only the latter also disables automatic evaluation of expressions constructed inside `evalf`.

## Signs of finite factors

Six checks fail across **positive infinity** and **negative infinity**, namely `factor -1`, `trailing factor -2` and `factors -2 and 3` in each group. Automatic evaluation is on during these calls.

In `sympy/core/evalf.py`, `evalf_mul` (701–720, excerpts) keeps the numerical results of all the ordinary factors but uses only the infinities for its early return.

```python
        result = evalf(arg, working_prec, options)
        results.append(result)
        if result is S.ComplexInfinity:
            special.append(result)
            continue
        # ...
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

For `Mul(-1, oo, evaluate=False)`, the real component of the first result was `(1, 1, 0, 1)`, with sign bit 1. At line 720, `has_zero` was false and `special` was just `[oo]`. For each choice of infinity the same singleton list, `[oo]` or `[-oo]`, survived every change of finite factors and order. This explains why the positive factor and two-negative-factor controls pass too. Their net sign is positive.

None of these calls reached the ordinary multiplication loop's `direction += 2*s` (758), which incorporates the sign bit. Replacing `oo` with 7 in the first example reached that line with `s` equal to 1 and then 0, giving −7.

## Repeated complex infinities

Both **complex infinity** checks with two or three `zoo` factors and evaluation off fail at the same line 720 for a different reason. Every factor survives in `special`. The new `Mul` inherits the global setting through `AssocOp.__new__` in `sympy/core/operations.py` (94–99).

```python
        if evaluate is None:
            evaluate = global_parameters.evaluate
        if not evaluate:
            obj = cls._from_args(args)
            obj = cls._exec_constructor_postprocessors(obj)
            return obj
```

The product retains its arguments. The dispatcher in `sympy/core/evalf.py` (1573–1574) uses `rf = evalf_table[type(x)]` followed by `r = rf(x, prec, options)`, so another `Mul` returns to `evalf_mul`. I saw the identical factor list at 57, 61 and 65 bits for both inputs, continuing until `RecursionError`. Increasing precision cannot reduce this expression.

With default evaluation the two factors reduced to `zoo` in one visit to line 720. With evaluation off, `2*zoo` also terminated in one visit because only one `zoo` survived. I verified that `Mul(zoo) is zoo` even in this context, as `AssocOp._from_args` (126–127) returns `args[0]` for a single argument.

## Logarithms with a base

The two failing **log with base** checks are 2 base 3 and 8 base 2 with evaluation off. In `sympy/core/evalf.py`, `evalf_log` (1022–1024) assumes that `doit()` reduces the expression.

```python
    if len(expr.args)>1:
        expr = expr.doit()
        return evalf(expr, prec, options)
```

`log` inherits `Basic.doit` (`sympy/core/basic.py`, 2107–2109), which reconstructs the expression with `return self.func(*terms)`. In `sympy/core/function.py`, `Application.__new__` (335, 343–344) reads `evaluate = options.pop('evaluate', global_parameters.evaluate)` and calls `evaluated = cls.eval(*args)` only under `if evaluate:`. Thus the base handling in `log.eval` (`sympy/functions/elementary/exponential.py`, 734–754) never runs in this context.

For each input I checked `e.doit() == e` inside the context and traced line 1024. Both comparisons were true and each call passed the same two arguments back at 74 bits until `RecursionError`. With evaluation enabled, `doit()` returned `log(2)/log(3)` and `3`, respectively, and each visited line 1024 once. The one-argument log checks bypass this branch. Both complex logs reached the numerical magnitude calculation `mpc_abs` in `get_abs` (272), as did both passing **absolute value** checks.

## Integer product bounds

Both **integer bounds** checks with evaluation off fail, for 1 through 4 and 2 through 5. The products were built before entering the context. In `sympy/core/evalf.py`, `evalf_prod` (1404–1408) tests the type of a newly formed difference.

```python
    if all((l[1] - l[2]).is_Integer for l in expr.limits):
        result = evalf(expr.doit(), prec=prec, options=options)
    else:
        from sympy.concrete.summations import Sum
        result = evalf(expr.rewrite(Sum), prec=prec, options=options)
```

I evaluated the subtraction on the actual SymPy endpoints. With default evaluation both differences were the `Integer` −3 and line 1405 passed 24 and 120 to `evalf`. With evaluation off I got `Add` objects `1 - 4` and `2 - 5`, both with `is_Integer == False`. The integer subtraction in `Integer.__sub__` (`sympy/core/numbers.py`, 1961–1970) is guarded by `if global_parameters.evaluate:`.

Both traces then took line 1408. `Product._eval_rewrite_as_Sum` (`sympy/concrete/products.py`, 208–209) returns `exp(Sum(log(self.function), *self.limits))`. Evaluating the exponent reached `evalf_sum` with finite upper bounds. Its Euler–Maclaurin fallback set `m = n = 2**i * prec` (1437), initially 134 at 67 bits. In `sympy/concrete/summations.py`, `Sum.euler_maclaurin` (805–806) then used the original integer endpoints.

```python
            if b.is_Integer and a.is_Integer:
                m = min(m, b - a + 1)
```

The new term count also stayed symbolic. I reproduced the exception independently with both `p.rewrite(Sum).evalf()` and just `min(134, hi - lo + 1)` inside the context. Python needs the truth value of `(4 - 1) + 1 < 134` or `(5 - 2) + 1 < 134`. Each is a `StrictLessThan`, so `Relational.__bool__` (`sympy/core/relational.py`, 900–904) raises `TypeError` before any comparison with the expected product.

## Related issues

I found two shared causes and no duplicate.

### #21063 — Gaussian integral with an unevaluated lower limit

I ran `integrate(exp(-x**2), (x, a, oo))` with `a = Mul(-1, oo, evaluate=False)` and got `sqrt(pi)/2`. The canonical `-oo` gave `sqrt(pi)`. The unevaluated bound misses `elif a is S.NegativeInfinity:` in `sympy/integrals/meijerint.py`, `meijerint_definite` (1834). I traced `if (a - split >= 0) == True:` (1877) with `split = 0` through `is_ge` to `_n2` in `sympy/core/relational.py` (1600), where `dif = (a - b).evalf(2)` hits the same sign loss at line 720. The comparison returned true and line 1885 returned the half integral.

In a fresh process I substituted the numerical result of `-oo` only for that bound in the `Mul` dispatch table. The comparison became false and the integral changed to 0 via the shift at 1887. The sign loss determines the observed branch, but the integral still mishandles the noncanonical bound. This is a shared cause with a distinct integration symptom.
### #31279 — E13, conversion of a complex product to a real infinity

For `z = oo*(1 + I)` I got `oo`, `inf` and `(inf+0j)` from `z.evalf()`, `float(z)` and `complex(z)`. Both conversions call `result = self.evalf()` in `sympy/core/expr.py` (406, 414). All three traces showed `evalf_mul` had collected the exact coefficient `(a, b, q) = (1, 1, 1)` at 683–689. Line 720 returned from `special = [oo]` before `real, imag = coeff.as_rationals()` (742).

I also tried `Mul(oo, pi + I, evaluate=False)`. Both components of the finite factor were present in `results`, yet the same return discarded them and gave `oo`. This shares the loss of finite factors with the sign checks. E13 concerns complex direction and conversions, which preserving a real sign alone would not settle.

### Other candidates

- **#30874** also recursed in `evalf_mul`. The old `args[-1] = (args[-1]*arg).expand()` step for imaginary factors was removed in `6452b07714`. I ran its `And(Eq(...))` and `Mul(-1, I).evalf()` examples under `evaluate(False)`. Both terminated and the latter never reached line 720.
- **#9469** ignored the base, returning the natural logarithm. Commit `d0318d8dfc` introduced the current `doit()` branch afterward. Its original `log(100, 10, evaluate=False).evalf()` now gives 2. Adding the global context produces today's recursion. **#6888** concerns symbolic representation of the base, **#8866** simplification, **#25429** and **#26897** LaTeX output, and **#25778** lambdification. None reports this numerical retry.
- **#8417** also reaches Euler–Maclaurin, but I reproduced its symbolic upper bound case at line 849, `if abs(term_evalf) < eps:`, with a free `n` in the error estimate. It skipped line 806. **#7651** predates the product evaluator added in `cf81245335`. Its finite product now gives 3628800. **#8319** concerns an infinite upper bound, which cannot take the two-integer branch at line 805.
- **#6205** and **#18507** reported constructor simplification of `zoo*zoo` and `Mul(zoo, zoo, 0)`. These now give `zoo` and `nan` before numerical evaluation. **#9532** concerns symbolic simplification of `zoo/n`. **#2633** and **#6158** concern symbolic representation of infinities. **#21073** concerns passing a Python integer to `is_eq`.
- **#8242**, **#21076** and **#21147** concern generating infinity from a reciprocal of zero. I got `zoo` for the integer-zero substitution examples and the unevaluated `2 * 0**(-1)`. The multiplication cases reached line 720 with a single `zoo`. **#6660** involved a NaN from trigonometric evaluation and **#17395** numerical sensitivity near zero in finite expressions. Neither reports lost finite factors or a repeated product.
- **#25941** and **#31279 P5** concern accuracy estimates for components of finite products, downstream of the early return. **#31279 F18** also retries an unchanged `doit()` result, but in `Subs.evalf` for an unresolved substitution. It does not use the base branch of `evalf_log`.

### Scope

I searched SymPy issue titles, bodies and comments for the evaluator names, `evaluate(False)`, unevaluated logs, numerical products, the bound comparison, infinity products, signs and directions, and references to #30925 and #21063. I checked selected source history and reran the closest candidates on master. The LaTeX variant of #21063 stopped at import because the ANTLR runtime was unavailable. I did not run historical releases, the full test suite or every search hit. I did not search discussions or the mpmath tracker, or audit other callers that might reach these branches indirectly.
