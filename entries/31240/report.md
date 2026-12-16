`binomial_mod` returns zero for every negative upper argument before computing the residue, even when the lower argument is zero or positive.

## Cause

In `sympy/ntheory/residue_ntheory.py`, `binomial_mod(n, m, k)` promises `binomial(n, m) % k` for integer `n` and `m` and positive integer `k` (lines 1870–1886). After checking the modulus at line 1903, it executes lines 1908–1911.

```python
if n < 0 or m < 0 or m > n: return 0
factorisation = factorint(k)
residues = [_binomial_mod_prime_power(n, m, p, e) for p, e in factorisation.items()]
return crt([p**pw for p, pw in factorisation.items()], residues, check=False)[0]
```

For `n < 0 <= m`, the first comparison short-circuits the entire condition. The last comparison is also true throughout that range. The rule that `m > n` gives zero comes from the falling product for nonnegative integer `n`, where one of the factors is zero. For negative `n`, all `m` factors from `n` down to `n - m + 1` are negative. Dividing their product by `m!` gives a nonzero integer, with the empty product giving 1 at `m = 0`. Only a modulus dividing that coefficient makes the returned zero correct.

## Evidence

I traced the unchanged `repro.py` with `sys.settrace` on master at `3de2294ddc`. All eight failures visited only lines 1903 and 1908 in `binomial_mod`, returning 0 at 1908. The table groups calls that differ only in the type of `m`.

| (n, m, k) | Lower argument tested | Coefficient | Expected residue |
| --- | --- | ---: | ---: |
| (-1, 1, 5) | int and SymPy Integer | -1 | 4 |
| (-1, 0, 5) | int and SymPy Integer | 1 | 1 |
| (-1, 1, 10) | int | -1 | 9 |
| (-3, 2, 5) | int | 6 | 1 |
| (-3, 3, 12) | int and SymPy Integer | -10 | 2 |

The passing calls `(-4, 2, 5)` and `(-1, 1, 1)` took the same early return. Their coefficients, 10 and -1, are divisible by the respective moduli. The control `(0, 0, 5)` reached line 1911 and returned 1.

In an in-memory copy of the function I marked the return at line 1908 with the value 999. All eight failing inputs returned 999. With only the first comparison disabled, all eight still returned 999 because `m > n`. This isolates the range check from the prime-power calculations and Chinese remainder reconstruction.

I also compared against `math.prod(n - i for i in range(m)) // math.factorial(m) % k` for Python integers from -8 through 8 for `n`, 0 through 15 for `m` and 1 through 16 for `k`. All 2,048 negative-upper calls returned zero. Exactly 1,393 disagreed with the product and the other 655 had zero residue. All 2,304 nonnegative-upper calls agreed. I chose these ranges independently because the tracker comment does not specify its grid. I did not test large inputs, exhaust other integer types or run the full SymPy suite.

## Related issues

**#31275, V152 is a duplicate.** It identifies the assertion now at `sympy/ntheory/tests/test_residue.py:316` in `test_residue`.

```python
assert binomial_mod(-1, 1, 10) == 0
```

I reran this exact call alongside `binomial(-1, 1) % 10` and obtained 0 and 9. The trace showed the same return at line 1908 as the modulo 10 check in #31240. The assertion records the same wrong value for the same input. This finding applies only to V152.

I searched both tracker copies' issue titles, bodies and comments for `binomial_mod`, spelling variants, references to #31240, and binomial terms near `Mod`, `%`, modulus and residue terminology. I also checked negative-argument reports and searched the SymPy Python sources for callers. I excluded the following candidates.

- **#31281, K4 and K13.** For `Mod(binomial(-3, 5, evaluate=False), 4)`, I traced `binomial._eval_Mod` in `sympy/functions/combinatorial/factorials.py`. At line 1037, `res` was -1 and `res = binomial_mod(n, k, q)` called the routine with **(7, 5, 4)**. It correctly returned 1 at line 1911 since 21 modulo 4 is 1. The assignment lost the sign, giving 1 where -21 modulo 4 is 3. The other four numerical K4 examples and the three K13 exceptions never called `binomial_mod`.
- **#19082.** I reproduced the wrong residues for unevaluated `binomial(5, 3)` modulo 9 through 17. None called `binomial_mod`. The composite cases reached the separate factorization branch of `_eval_Mod` at line 1046.
- **#14577, #19000 and #23497.** These concern the convention for negative lower arguments. I ran ordinary `binomial` on `(-1, -1)`, `(-1, -4)` and `(-5, -40)`. Each returned zero without calling the modular routine. As the maintainer in #31240 observed, the competing conventions agree for every failing input here.
- **#14529 and #13981** concern equal negative arguments and simplification with a negative lower argument, respectively. **#14528** concerns simplifying a symbolic lower argument. **#19030** concerns gamma and factorial rewrites, and **#23935** concerns floating-point arguments. These examples operate on ordinary `binomial` without modular reduction.
- **#14901** concerns integer assumptions. Its symbolic `binomial(n, k) % y` stayed unevaluated on master without calling `binomial_mod`. **#18338** concerns the type of integers returned by `_eval_Mod`. **#29853** mentions timing for the separate prime-power test, which exercises code the failures here never reach.

I did not search discussions or external trackers, replay every historical example on its original version, or check unrelated items in the multi-issue reports. The text search can miss reports that describe the computation without naming it.
