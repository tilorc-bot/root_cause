`crt` and `crt2` accept unequal numbers of moduli and residues without checking that every entry has a partner. Three calls to Python's `zip` then stop at the shorter input. In the CRT sums, an unpaired modulus still contributes to the product, effectively assigning it residue zero. In the non-coprime fallback, the unpaired modulus disappears entirely.

## Where the inputs diverge

Line numbers refer to SymPy `3de2294ddc`. In `sympy/ntheory/modular.py`, `crt` (lines 83–101) converts each input separately when checking is enabled. Its GCD test examines only moduli. With checking disabled it takes their product directly.

```python
    if check:
        m = list(map(as_int, m))
        v = list(map(as_int, v))
        mm = 1
        coprime = True
        for mi in m:
            if gcd(mm, mi) != 1:
                coprime = False
                break
            mm *= mi
        if not coprime:
            result = solve_congruence(*list(zip(v, m)),
                    check=False, symmetric=symmetric)
            if result is None:
                return result
            return int(result[0]), int(result[1])
    else:
        mm = prod(m)
    result = gf_crt(v, m, ZZ)
```

**Direct calculation, eight failures.** The six `crt extra modulus` and `crt extra residue` checks (default, `check=True`, `check=False`), plus `crt no residues` and `crt no moduli`, reach `gf_crt` in `sympy/polys/galoistools.py` (lines 54–62). Its docstring explicitly disclaims error checking.

```python
    p = prod(M, start=K.one)
    v = K.zero

    for u, m in zip(U, M):
        e = p // m
        s, _, _ = K.gcdex(e, m)
        v += e * (u * s % m)

    return v % p
```

I ran the recorded checks with `sys.settrace` on the clean checkout, logging function arguments, terms at the addition and return values. For `[2, 3], [1]` the sole term had `(u, m, e, s) = (1, 2, 3, 1)`, giving 3 modulo 6. Every term contains the unpaired factor 3 through `e`. Supplying the missing residue as 0, 1 or 2 gave respectively `(3, 6)`, `(1, 6)` and `(5, 6)`. For `[2], [1, 2]` the sole term was 1 modulo 2. Changing the extra 2 to 99 made no difference. With either list empty there were no terms, giving `(0, 2)` for no residues and `(0, 1)` for no moduli.

**Precomputed calculation, two failures.** In `modular.py`, `crt1` (146) and `crt2` (171) delegate separately.

```python
    return gf_crt1(m, ZZ)
```

```python
    result = gf_crt2(v, m, mm, e, s, ZZ)
```

For `crt2 extra modulus`, I traced `crt1([2, 3])` returning `(6, [3, 2], [1, 2])`. Only the first precomputed term ran. For `crt2 extra residue`, the single modulus again limited the sum to one term. Both returned the same tuples as `crt`. The loop in `galoistools.py`, `gf_crt2` (146–151), uses the full precomputed product `p` even when the sum stops early.

```python
    v = K.zero

    for u, m, e, s in zip(U, M, E, S):
        v += e * (u * s % m)

    return v % p
```

**Non-coprime fallback, one failure.** For `crt noncoprime extra modulus`, 2 and 4 share a factor. The trace showed that line 94 of `crt` sent only `((1, 2),)` to `solve_congruence`, which returned `(1, 2)`. With residues `[1, 3]` it received both pairs and returned `(3, 4)`.

## Isolation experiment

I temporarily bound each module's `zip` in memory to a wrapper calling Python's `zip(*args, strict=True)` and reran the same 21 checks. This detects unequal exhaustion at the point of pairing. With only `galoistools` instrumented, only the non-coprime failure remained. With only `modular` instrumented, the other ten failures remained. With both instrumented all 21 checks passed. The ten matched controls passed throughout, including the empty system.

I used integer lists and matching `crt1` data. I did not test one-shot iterators, malformed precomputations, alternative arithmetic backends or the full SymPy suite.

## Related issues

I found no other issue with evidence of the same cause. I searched issue titles, bodies and comments in both tracker copies for CRT function names, “Chinese remainder”, `solve_congruence`, the modular module path, nearby mentions of moduli and residues or remainders, and references to #31126. I also inspected SymPy callers of the CRT routines.

- **#31177** used complete pairs. The old residual test could accept a product larger than the least common multiple. On master I got `(3, 6)` for `crt([3, 6], [0, 3])` and `(4, 12)` for `crt([2, 4, 3], [0, 0, 1])`.
- **#31296 M10** explicitly mentions #31126. I reproduced `solve_congruence()` raising `ValueError` at line 284 while `crt([], [])` returned `(0, 1)`. Unpacking zero pairs fails before any call to `crt`.
- **#7858, #31249 and #31296 M2** concern composite root support, root selection and enumeration cost respectively. I logged the lengths reaching `gf_crt2` from `nthroot_mod` for `(9, 12, 36)`, `(4, 2, 12)` and a small M2 case `(0, 3, 1000)`. Every call had two residues and two moduli, including all 100 calls in the last case.
- **#21210** supplies two complete pairs. I verified that float division changes the two exponents by 13 and 14 before CRT runs. **#25477** concerns how `mpz` values print in the `crt1` doctest. Both examples gave the expected numerical tuples here.
- **#31289 E9** concerns the coefficient bound for Collins resultants. The reconstruction call at `sympy/polys/euclidtools.py:686` supplies two residues and two moduli explicitly.
- **#31619** concerns centering a single residue. **#18428** requests CRT over Cartesian products. Neither describes an incomplete pair.

The search excluded discussions and did not exhaustively test indirect callers or historical releases. PRs #31127 and #31137 refer to this report and are excluded from the issue list.
