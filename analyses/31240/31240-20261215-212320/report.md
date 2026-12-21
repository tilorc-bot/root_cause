# Why binomial_mod returns zero for negative upper arguments

All seven failures come from the same range check in `sympy/ntheory/residue_ntheory.py`. At commit `3de2294ddc`, `binomial_mod` documents its result as `binomial(n, m) % k` for integer `n` and `m` and positive integer `k` (lines 1870–1886). After validating the modulus, it executes lines 1908–1911.

```python
    if n < 0 or m < 0 or m > n: return 0
    factorisation = factorint(k)
    residues = [_binomial_mod_prime_power(n, m, p, e) for p, e in factorisation.items()]
    return crt([p**pw for p, pw in factorisation.items()], residues, check=False)[0]
```

The guard treats every pair outside `0 <= m <= n` as having coefficient zero. For nonnegative integer `n`, the falling product of length `m > n` contains a zero factor. For negative `n`, every factor `n - i` with `0 <= i < m` is strictly negative. The product divided by `m!` is nonzero, including the empty product at `m = 0`. The returned zero agrees with the residue only when the modulus divides that coefficient.

| Failing arguments `(n, m, k)` | Coefficient | Expected residue |
| --- | ---: | ---: |
| `(-1, 1, 5)`, `(-1, Integer(1), 5)` | −1 | 4 |
| `(-1, 0, 5)` | 1 | 1 |
| `(-1, 1, 10)` | −1 | 9 |
| `(-3, 2, 5)` | 6 | 1 |
| `(-3, 3, 12)`, `(-3, Integer(3), 12)` | −10 | 2 |

## Experiments

I ran `repro.py` against the clean checkout with `sys.settrace` recording line and return events in `binomial_mod`. Every failure executed lines 1903 and 1908 and returned 0 there. None reached factorization, the prime-power calculation or CRT. The controls `(-3, 2, 6)` and `(-1, 1, 1)` took the same path and passed because their residues are zero. The control `(5, 2, 7)` reached line 1911 and returned 3.

In an in-memory copy I split the guard into ordered tests that returned the name of the first true condition. All seven calls reported `n < 0`, so neither lower-argument comparison ran, even for SymPy integers. With the first comparison omitted in a second diagnostic run, all seven reported `m > n`. Both conditions cover the entire region `n < 0 <= m`.

I also swept Python integers from −8 to 8 for `n`, −3 to 15 for `m` and 1 to 16 for `k`, inclusive. I used the exact falling product divided by the factorial before reduction, with SymPy's documented zero for negative `m`. Of 2,048 cases with `n < 0 <= m`, all returned zero, 1,393 incorrectly and 655 correctly. All 3,120 other cases matched. These are my own ranges. The comment in #31240 gives no ranges for its counts. I did not test large inputs or the prime-power routine in isolation.

## Related issues

**#31275, V152** flags `assert binomial_mod(-1, 1, 10) == 0` in `test_residue` (`sympy/ntheory/tests/test_residue.py:316` on master). I traced that call separately. It returned 0 at line 1908, while `binomial(-1, 1) % 10` returned 9. This is the same failure with a composite modulus. Only V152 is included.

I ruled out the following candidates.

- **#31281, K4 and K13.** Tracing `Mod(binomial(-3, 5, evaluate=False), 4)` showed that `binomial._eval_Mod` in `sympy/functions/combinatorial/factorials.py` had already changed the upper argument to 7 and stored −1 in `res`. Line 1037 assigned `res = binomial_mod(n, k, q)`. The call with `(7, 5, 4)` returned the correct 1 at line 1911, overwriting the caller's sign and yielding 1 instead of 3. The other explicit K4 examples never entered `binomial_mod`. K13's exceptions occurred in the caller at lines 991 and 1036.
- **#19082 and #14901.** I traced `binomial(5, 3, evaluate=False) % i` for `i` from 9 to 17 and the symbolic `binomial(n, k) % y`. Neither reached `binomial_mod`. The former used the caller's factorization or prime branch, and the latter stayed symbolic on master.
- **#14577, #19000, #23497 and #14529** concern the convention for negative lower arguments in ordinary `binomial`. I ran `binomial(-1, -1)`, `binomial(-1, -4)` and `binomial(-5, -40)`. All returned zero without calling the modular routine.
- **#23935** concerns floating-point arguments to ordinary `binomial`. Its four variants of `binomial(-1, 3)` bypassed the modular routine. **#5493, #13981 and #14528** concern symbolic evaluation or simplification, and **#24227** concerns a sum with upper argument 3. None reports modular reduction.

I searched both tracker copies' issue bodies and comments for `binomial_mod` (including escaped underscores), references to #31240 and occurrences of `binomial` near `Mod`, modulus, modulo or `%`. I also reviewed binomial issue titles and searched SymPy for callers. I excluded pull requests, did not search discussions or attachments and did not rerun historical versions of the rejected reports.
