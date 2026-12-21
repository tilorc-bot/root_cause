All seven timeouts come from an unsuccessful multivariate Hensel lift in SymPy. Wang's algorithm finds three specializations of an irreducible quartic that all split into two factors. It tries to reconstruct two multivariate factors from one such split. The trial factors grow large, and the algorithm checks their product against the original polynomial only after lifting through all six remaining variables.

## Why the seed matters

Write the base of the power in `factor` as
`P = a0 + a1*t*x + ... + a4*t**4*x**4`. It is monic of degree one in `a0`, hence irreducible over the integers with the other variables indeterminate. The dense list in the issue uses the order `(t, x, a0, a1, a2, a3, a4)`. Wang keeps **t** and substitutes integers for everything else. At seed 1020 the selected point gives

```text
P(t, -2, -1, -3, 3, -2, 3)
  = 48*t**4 + 16*t**3 + 12*t**2 + 6*t - 1
  = (2*t + 1)*(24*t**3 - 4*t**2 + 8*t - 1).
```

The two factors of this image cannot lift to factors of P. In `sympy/polys/factortools.py`, `dmp_zz_wang_test_points` (757–780) checks for a nonvanishing leading coefficient, square-freeness and suitable divisors for leading-coefficient reconstruction. These conditions allow such a split. Conversely, an irreducible image of full degree certifies irreducibility here, since P is primitive in the main variable and any two positive-degree factors would both retain their degrees.

In `dmp_zz_wang` (1050–1119), the zero point loses the leading term. The random search keeps configurations tied for the smallest factor count seen, discarding previous ones when that count drops. The loop stops as soon as the configured count is reached.

```python
eez_num_configs = query('EEZ_NUMBER_OF_CONFIGS')
# ...
while len(configs) < eez_num_configs:
    for _ in range(eez_num_tries):
        A = [ K(randint(-mod, mod)) for _ in range(u) ]
        # ...
        _, H = dup_zz_factor_sqf(s, K)

        rr = len(H)
        # ...
        if r == 1:
            return [f]

        configs.append((s, cs, E, H, A))

        if len(configs) == eez_num_configs:
            break
```

The default is three configurations (`sympy/polys/polyconfig.py`, 17–20). Among those three, the smallest `dup_max_norm(s, K)` wins. For seed 1020 the norms were 48, 2500 and 12288. Agreement on the number of factors gives no guarantee that any split lifts.

## Where the time goes

In `dmp_zz_wang_hensel_lifting` (953–1002), the variables are restored one at a time. Each nonzero correction requires a Diophantine solve and a new product. The final test follows the outer loop.

```python
d = max(dmp_degree_list(f, u)[1:])

for j, s, a in zip(range(2, n + 2), S, A):
    # ...
    dj = dmp_degree_in(s, w, w)

    for k in range(0, dj):
        # ...
        if not dmp_zero_p(C, w - 1):
            C = dmp_quo_ground(C, K.factorial(K(k) + 1), w - 1, K)
            T = dmp_zz_diophantine(G, C, I, d, p, w - 1, K)
            # ...
            h = dmp_sub(s, dmp_expand(H, w, K), w, K)
            c = dmp_ground_trunc(h, p, w, K)

if dmp_expand(H, u, K) != f:
    raise ExtraneousFactors  # pragma: no cover
```

Here `d = 4` even though each coefficient variable has degree one. At each level `dmp_zz_diophantine` solves at the evaluation point and can recurse again for each of `range(0, d)` correction orders (915, 926–946). Both this recursion and the product checks use dense multiplication. In `sympy/polys/densearith.py`, `dmp_expand` calls `f = dmp_mul(f, g, u, K)` (2083), and `dmp_mul` convolves coefficient lists recursively (836–840).

```python
for i in range(0, df + dg + 1):
    coeff = dmp_zero(v, K)

    for j in range(max(0, i - dg), min(df, i) + 1):
        coeff = dmp_add(coeff, dmp_mul(f[j], g[i - j], v, K), v, K)
```

For seed 1020 I counted 3320 calls to `dmp_zz_diophantine`, including recursive calls. I counted nonzero terms with `dmp_to_dict` after each variable's last correction. The products grew from 5 to 12, 90, 760, 6,743 and finally 60,925 terms. The final candidates had 1251 and 3751 terms, with degree four in each of `a0` through `a3`. Their product was computed at both lines 996 and 999. Of 2063 CPU stack samples taken every 5 ms during the lift, 1928 contained `dmp_mul`.

## Evidence by check

I used Python 3.13 with Python ground types at `3de2294ddc`. I wrapped `dup_zz_factor_sqf` and `dmp_zz_wang_hensel_lifting` to log the images, retained configurations, call stacks and elapsed times. Each row had three retained two-factor images. Times are for the lift in the direct Wang call or the ODE call.

| Checks | Selected tail point | Factor degrees | Time |
|---|---|---|---|
| `factor` and Wang, 1020 | (−2, −1, −3, 3, −2, 3) | 1, 3 | 10.36 s |
| `factor` and Wang, 2549 | (3, −1, −1, 3, 2, −2) | 2, 2 | 14.48 s |
| Wang, 2020 draws for 4 | (−5, −1, 3, −4, 1, 9) | 1, 3 | 9.80 s |
| Wang, 2020 draws for 16 | (−3, −1, 0, 0, 1, 2) | 1, 3 | 9.65 s |
| `classify_ode`, 177 | (−5, 2, −3, 3, 3, −2) | 1, 3 | >159 s |

Both `factor` calls reached `dmp_zz_factor` (1201, `H = dmp_zz_wang(g, u, K)`) with the exact dense list from the issue. All four direct runs raised `ExtraneousFactors` at line 1000. Each retry found an irreducible image and returned `[g]`. Total time outside the lift was under 11 ms per call. The restart in `dmp_zz_wang` (1124–1127) explains why the eventual result is correct.

```python
    factors = dmp_zz_wang_hensel_lifting(f, H, LC, A, p, u, K)
except ExtraneousFactors:  # pragma: no cover
    if query('EEZ_RESTART_IF_NEEDED'):
        return dmp_zz_wang(orig_f, u, K, mod + 1)
```

For the historical `fact_17` equation, the stack went through `homogeneous_order` (`sympy/solvers/ode/ode.py`, 2379), which scales x by a dummy t, then `_separatevars` (`sympy/simplify/simplify.py`, 172, `expr = factor(_expr).subs(reps)`). I compared the dense input to P in the order `(x, a0, a1, a2, a3, a4, t)`. They matched. This puts the degree-four variable last in the lift. At the 160 s cutoff it was multiplying at line 996 on the first correction for that variable, after 3906 base-level Diophantine calls.

As an isolation test I raised `ExtraneousFactors` on entry to the observed lift, letting the normal retry run. All six polynomial checks returned the expected values in under 30 ms each, and classification found `separable` in 2.4 s. No control required this intervention. I did not run the slow ODE lift to completion, reproduce the full CI job, or test other arithmetic backends.

## Why the original integer seeds pass

At `b3cae120da` (the report date), `sympy/testing/randtest.py` used `return Random(seed).randint` for integer seeds. Both reported seeds exceeded two seconds there. For that checkout on Python 3.13 I supplied `packaging.version.Version` in place of the missing `distutils.version.LooseVersion` for dependency checks. On master, `sympy/core/random.py` (34–43, 210–212) binds `randint = rng.randint` and `uniform = rng.uniform` to the same generator. The integer branch of `_randint` uses

```python
elif isinstance(seed, int):
    rng.seed(seed)
    return randint
```

Tracing `sympy/polys/galoistools.py` showed that factoring the second accepted image called `gf_random` (1446) through `gf_edf_zassenhaus`. It consumed three `uniform` draws for 4 and one for 16. In both cases the third accepted image was irreducible. Routing just those uniform draws to an independent generator restored the same three split images as the list replays. The changed sequence explains the passing integer checks while other seeds still trigger the slowdown.

## Related issues

I searched the SymPy issue bodies and comments for Wang and Diophantine function names, multivariate Hensel lifting, the ODE test name, issue references and combinations of factorization, intermittent failures, seeds and slowdowns. I also screened titles for slow or hanging polynomial operations. Two reports describe the same intermittent failure on sparse irreducible integer polynomials.

**#7540 is a duplicate.** The loop calls `factor` on six-term subsets. I ran the subset identified in comment 972508357, beginning `a**2*b*g*m**2 + 2*a**2*c*f*m**2`. It is primitive linear in g since the remaining terms share no factor of `a**2*b*m**2`. With `sympy.core.random.seed(0)` and seed 2, a quadratic image in a stayed irreducible and `factor` returned the input. Seed 1 produced three split quadratics and selected `a*(3*a + 1)` up to sign. At four seconds the lift was still solving corrections at variable seven of ten. Forcing the retry at lift entry returned the original expression in 57 ms. This accounts for the loop appearing to hang at different iterations. I did not enumerate all subsets.

**#31081 is a duplicate.** I built the five-variable degree-eight polynomial in the reproducer with the stated generator order and ran `dmp_zz_wang(f, 4, ZZ, seed=n)`. Seed 0 found an irreducible degree-eight image and returned `[f]`. The leading coefficient is the constant 9 and the integer content is one, so that full-degree image also certifies irreducibility. Seeds 5 and 7 each produced three splits of degrees 1 and 7. Both timed out at four seconds in the product at line 996, inside `dmp_mul`. Forcing the retry returned `[f]` in under 40 ms each. The polynomial and application differ, but the same random choice leads to the same wasted lift.

I also traced the Kerr component in #31081, seeding the setup with 0. I could not reproduce the exact timing by seed or confirm that the bottleneck was the same five-variable polynomial. With `rng.seed(1)` before `simplify(R)`, the path through `trigsimp` and `factor` reached a seven-variable polynomial with 83 terms. Three two-factor images led to a lift of degrees 2 and 10. I interrupted it and evaluated the same Wang input at (6, −5, −8, −6, −7, −6) using `dmp_zz_wang_test_points` and `dup_zz_factor_sqf`. The image was irreducible of degree 12, confirming that this split was also spurious. I did not compute the whole tensor or wait for the slow lifts in either related issue to finish.

### Other candidates

- **#6355** also reached a spurious split when I ran the fixed sequence from `test_issue_6355`. The reported bug was incorrect exponents after restarting with a modified polynomial (commit `6b728c5c4a`, old tracker number 3256). The current test returned the original polynomial. The delay here precedes the restart.
- **#7079** stopped in the GCD inside `dmp_sqf_part`. Its traceback shows Wang on the next unexecuted line. **#31282, L16** names Wang, but my seven-second samples of the full limit and the first smaller variant both stopped in heuristic GCD work. Neither entered the lift. **#31289, T9** profiles subresultant GCD work over Gaussian coefficients.
- **#19196** involves a product over an algebraic extension. With seeds 0 and 1 I interrupted `f.factor_list()` after eight seconds in the resultant for `dmp_sqf_norm`, before any lift. **#19360** and **#19688** concern the square-free norm of repeated factors over extensions.
- **#21528** traces to univariate Zassenhaus factorization. **#22690** factors a numerical expression, and **#23766** describes constructing a huge polynomial from powers of E. I found no evidence of random split images in those reports.
- **#3416** traces to `kronecker_mv`. **#3572** and **#3573** reported hangs in 2007, before `dmp_zz_wang` appeared in `factortools.py` in 2009 (`31c9aa43ff`).

I relied on the tracker traces or history for the exclusions without experiments above. I did not search mpmath or discussions, inspect every generic simplification timeout, or establish what later stages of the interrupted calculations would do.
