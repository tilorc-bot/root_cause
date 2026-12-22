# Issue 31467 — symbolic divisors in modular powers

All three failing checks have one cause. In `Pow._eval_Mod`, the branch for a
numeric power in the exponent takes the bit length of the **divisor** without
establishing that the divisor has a numeric value. Construction of `Mod` raises
`TypeError: Cannot convert symbols to int` before the checks call `.doit()`.

## Where the conversion happens

On master at `3de2294ddce7`, `Mod.eval` calls its local `number_eval(p, q)`
at `sympy/core/mod.py:125`. Lines 83–86 dispatch on the dividend.

```python
if hasattr(p, '_eval_Mod'):
    rv = getattr(p, '_eval_Mod')(q)
    if rv is not None:
        return rv
```

In `sympy/core/power.py`, `Pow._eval_Mod` first tests the exponent and
divisibility (lines 375–377).

```python
if exp.is_integer and exp.is_positive:
    if q.is_integer and base % q == 0:
        return S.Zero
```

The `q.is_integer` test applies only to that early return. The separate
all-integer calculation at line 381 requires
`if base.is_Integer and exp.is_Integer and q.is_Integer:`. Here the base is
`2` and the exponent is `Pow(2, 3, evaluate=False)`. I measured
`exp.is_integer`, `exp.is_positive` and `exp.is_number` as true, but
`exp.is_Integer` as false. The exponent still has type `Pow`. The base
also skips the nested-base branch at line 391. Execution reaches lines
395–396 and 400–401.

```python
if isinstance(exp, Pow) and exp.is_integer and exp.is_number:
    bit_length = int(q).bit_length()
    # ...
    if bit_length <= 80:
        phi = totient(q)
```

The conversion fails before the size comparison or any call to `totient`.
In `sympy/core/expr.py:371–373`, `Expr.__int__` rejects each divisor for
the same reason.

```python
def __int__(self) -> int:
    if not self.is_number:
        raise TypeError("Cannot convert symbols to int")
```

## Experiments

I ran the recorded script on the clean checkout with `sys.settrace` and
inspected the arguments at the exception. All three calls to
`Pow._eval_Mod` followed lines 373, 375, 376, 379, 381, 389, 391, 395 and
396. For each, `Expr.__int__` raised at line 373 with the indicated
divisor as `self`. Calling the dividend's `_eval_Mod(q)` directly reproduced
each exception.

| Failing check | `q.is_integer` | `q.is_number` | Why line 377 was skipped |
| --- | --- | --- | --- |
| nested power mod positive integer n | True | False | `2 % n` stayed `Mod(2, n)` |
| nested power mod n + 1 | True | False | `2 % (n + 1)` stayed `Mod(2, n + 1)` |
| nested power mod unrestricted x | None | False | The `None` result short-circuited `and` |

The passing checks isolate the conditions. With exponent `8`, the test
at line 395 fails and `.doit()` gives `Mod(256, n)`. With divisor `7`,
line 396 succeeds and the remainder is `4`. With base and divisor both
`n`, line 377 returns zero before the conversion.

For a separate test I cleared SymPy's cache and temporarily wrapped
`Pow._eval_Mod` in memory. The wrapper returned `None` only for the exact
nested dividend and the three failing divisors, delegating every other
call to the original method. All six checks passed. The ordinary `Mod`
evaluation left `Mod(2**(2**3), q)` symbolic in each of the three cases,
and `.doit()` gave `Mod(256, q)`. This isolates the exception to the
power hook. I did not test large power towers, the general validity of
the totient reduction, or earlier releases.

## Related issues

I found no other issue with evidence of the same cause. I searched the
SymPy and mpmath tracker text, including comments, for `_eval_Mod`,
`int(q).bit_length`, `Cannot convert symbols to int`, symbolic moduli,
references to 31467, and combinations of modular arithmetic with nested
powers or `evaluate=False`. The direct match #31469 is a pull request.

I traced these candidate examples on the same checkout. None reached
`power.py:396`.

| Issue | Example and reason for exclusion |
| --- | --- |
| #13169 | `Mod(x**2, x)` gave `x*Mod(x, 1)`. The report concerns an incorrect zero for a possibly noninteger base. The exponent is an `Integer`. |
| #10963 | `x**6000 % 400` returned a symbolic remainder. Both the exponent and divisor are concrete integers in this performance report. |
| #28223 | The reported power modulo `cos(8)` returned a symbolic remainder. The exponent is a product and the hook stopped at line 375. |
| #27749 | `Mod(1, n)` stayed symbolic. The reported wrong simplification has dividend `1`, so there is no power dispatch. |
| #14901 and #31281 K13 | `binomial(x, k) % y` stayed symbolic and `Mod(binomial(x, 2), S.Half)` raised a binomial-specific `ValueError`. Both concern argument checks in `binomial._eval_Mod`. |
| #18338 and #19082 | `Mod(factorial(4, evaluate=False), 3)` gave zero and `binomial(5, 3, evaluate=False) % 9` gave 3. These concern factorial return types and incorrect binomial residues respectively. #31281 K4 also concerns binomial residues. |
| #24369 | `Integer(1024)//s0` gave `floor(1024/s0)`. The old traceback shows `Integer.__new__` converting the symbolic floor. |
| #28222 and #31279 P15 | `I % 200` stayed symbolic and `Mod(I, 2).is_real` gave true. These concern comparison and realness of complex remainders respectively. |
| #29757 | `Mod(128*Mod(n, 3), 356)` gave `4*Mod(32*Mod(n, 3), 89)`. The nesting is of remainders, with a common factor and a concrete divisor. |

I also ruled out several text matches from the reports alone. #5589
requests symbolic remainder support and #19076 asks for modular powers
of polynomials. #21040 concerns numerical evaluation with divisor
`sqrt(7)` and an additive dividend. The same conversion message occurs
in #19317 for an ODE series length, #31286 R5 for a recurrence shift,
and #28553 and #31294 D16 for sampled values. In #28239 the message
appears in traceback source context and the actual exception concerns
a complex value. I did not rerun those reports, search outside the local
tracker, or check every indirect use of `Mod` in unrelated algorithms.
