All three timeouts occur when SymPy tries to reconstruct factors of an irreducible numerator polynomial from random substitutions that happen to make it factorable. The substitutions are cheap. The ensuing multivariate Hensel lift spends seconds multiplying intermediate factors with thousands of terms before it has even restored all eight variables.

## Which polynomial reaches the slow code

I traced `factor(source, m_e)` on master `3de2294ddc` for all six checks. Even with just `m_e` specified, the coefficients are polynomials. In `sympy/polys/factortools.py`, `dup_factor_list` brings their variables into the polynomial (1501–1504).

```python
elif K.is_Poly:
    f, u = dmp_inject(f, 0, K)

    coeff, factors = dmp_factor_list(f, u, K.dom)
```

The stack continued through `dmp_factor_list` (1580–1581) to `dmp_zz_factor` (1199–1202).

```python
if dmp_degree(g, u) > 0:
    g = dmp_sqf_part(g, u, K)
    H = dmp_zz_wang(g, u, K)
    factors = dmp_trial_division(f, H, u, K)
```

I compared the dense input at `u = 8` with `Poly(P, m_e, *params).rep.to_list()`. They matched in every run involving the numerator. Here `P` is the 193-term polynomial after removing `8*e**6*i**2`, and `params` in order are `s_12, s_13, s_15, s_22, s_23, s_25, s_33, s_35`.

One substitution proves why the lift cannot succeed. I set those parameters to `(0, -1, 0, 1, -2, -1, 0, 1)` and obtained, writing `x = m_e`,

```text
12*x**10 + 80*x**8 + 160*x**6 - 90*x**4 - 230*x**2 - 40
```

This is Eisenstein at 5. The leading coefficient of `P` in `x` is the constant 12, so the leading coefficients of any polynomial factors would also be constants. Both positive degrees would survive substitution, contradicting irreducibility of this image.

## How three split images lead to a timeout

In the same file, `dmp_zz_wang_test_points` (757–780) checks that the leading coefficient survives and the image is square-free, among other conditions. The all-zero point gives `12*x**10` and fails the square-free test. The random search in `dmp_zz_wang` (1066–1105, excerpts) then factors each usable univariate image.

```python
while len(configs) < eez_num_configs:
    for _ in range(eez_num_tries):
        A = [ K(randint(-mod, mod)) for _ in range(u) ]
```

```python
_, H = dup_zz_factor_sqf(s, K)

rr = len(H)
```

```python
if r == 1:
    return [f]

configs.append((s, cs, E, H, A))
```

The search keeps configurations tied for the fewest factors seen, discarding previous ones when the count falls. The default target is three (`sympy/polys/polyconfig.py`, line 18). Three square-free images can all split by coincidence. Among the retained images the code chooses the one with the smallest maximum absolute coefficient (1107–1119), then proceeds at 1123–1124.

```python
f, H, LC = dmp_zz_wang_lead_coeffs(f, T, cs, E, H, A, u, K)
factors = dmp_zz_wang_hensel_lifting(f, H, LC, A, p, u, K)
```

I logged the accepted points, factor degrees from `dup_zz_factor_sqf` and the selected point at lift entry. Each failing run accepted exactly three images, all splitting into degrees 2 and 8. The table gives the quadratic before leading coefficient adjustment. I counted nonzero terms with `dmp_to_dict` just before multiplying the two candidate factors while restoring the fifth variable. They started with 2 and 5 terms.

| Input and seed | Selected point in parameter order | Quadratic | Seconds until lift began | Terms observed at variable 5 |
|---|---|---|---|---|
| Full string, 43 | `(-1,0,1,0,1,-1,1,0)` | `x**2 + 1` | 0.44 | 691 and 3,917 |
| Full string, 95 | `(-1,1,0,-1,-1,1,1,1)` | `x**2 + 3` | 0.41 | 1,876 and 7,501 |
| Numerator, 95 | `(1,1,1,1,-1,0,-1,-1)` | `2*x**2 - 1` | 0.41 | 1,251 and 5,001 |

The lift restores one variable at a time (`w` in the code). It recursively solves for corrections and repeatedly multiplies the candidate factors. In `dmp_zz_wang_hensel_lifting` (990–1000), the full product check comes after the loops.

```python
            T = dmp_zz_diophantine(G, C, I, d, p, w - 1, K)

            for i, (h, t) in enumerate(zip(H, T)):
                h = dmp_add_mul(h, dmp_raise(t, 1, w - 1, K), M, w, K)
                H[i] = dmp_ground_trunc(h, p, w, K)

            h = dmp_sub(s, dmp_expand(H, w, K), w, K)
            c = dmp_ground_trunc(h, p, w, K)

if dmp_expand(H, u, K) != f:
    raise ExtraneousFactors  # pragma: no cover
```

At 10 seconds all three were still in the first lift. The two seed-95 samples were in product expansion (full string) and recursive correction (numerator). Seed 43 was in division inside `dmp_zz_diophantine` (908). All three stacks included recursive dense multiplication in `sympy/polys/densearith.py`, `dmp_mul` (839–840).

```python
for j in range(max(0, i - dg), min(df, i) + 1):
    coeff = dmp_add(coeff, dmp_mul(f[j], g[i - j], v, K), v, K)
```

## Why a retry can work

The full string first goes through Wang's algorithm for the denominator's square-free quadratic, consuming draws from the shared generator (`sympy/core/random.py`, `_randint`, 208–212). With seed 43 the denominator tried four random pairs before the numerator started. Factoring the numerator alone starts at the beginning of that stream. Its third accepted image was irreducible. The full string with seed 0 found an irreducible numerator image on its first accepted point. The denominator alone with seed 95 found a single quadratic at `(1,1)`. All three controls skipped lifting.

I saved `sympy.core.random.rng.getstate()` on entry to the numerator's `dmp_zz_wang` and swapped only this state on repeat runs. Giving the full seed-43 call the numerator-only seed-43 state, and both seed-95 failures the full seed-0 state, produced the same answers as the corresponding fast controls in 0.39–0.47 seconds. Giving the full seed-0 call the full seed-43 state reproduced the same split and term growth and exceeded a four-second cutoff.

On SymPy 1.9 I also repeated the full call with `PYTHONHASHSEED=0` and Python's `random.seed(1)` set once. Calls 1–24 returned. Call 25 entered the same degree-2 and degree-8 lift and exceeded six seconds. This used repeated copies of the posted string. The original list was unavailable. I stopped the uninstrumented master seed-43 run at 100 seconds, so I have no completion time or evidence of an infinite loop for that input.

## Related issues

I searched the SymPy and mpmath tracker text for Wang and Hensel lifting, the factorization function names, references to these issues, and descriptions of intermittent or slow factorization. I compared the following examples on master using the same point and lift tracing. All three are duplicates because the reported intermittent stall occurs when factoring a multivariate integer polynomial and three split images trigger the same spurious lifting step.

* **#7540.** The loop calls `factor` on six-term sums. I ran the specific sum in member comment 972508357. It is primitive and linear in `c` since the coefficient `2*a**2*f*m**2` shares no factor with the constant term in `c`. Seed 0 found an irreducible quadratic in `a` and returned in 0.11 seconds. Seed 1 found three pairs of linear factors, selected `a` and `3*a + 1`, and was multiplying the lifted factors at six seconds. This matches the interrupted stack in the report. I did not enumerate the combinations.
* **#20456.** I verified that the posted dense array represents the polynomial inside the power, in variable order `t,x,a0,...,a4`. It is monic linear in `a0`. The original seeds 4 and 16 triggered degree-1 and degree-3 lifts exceeding six seconds on 1.9. Both direct calls returned in under 0.01 seconds on master. Scanning integer seeds for lift entry on master found 1020. Both `factor` on the power and `dmp_zz_wang` on the array selected the same split after three such images and exceeded eight seconds. With a longer cutoff the direct call raised `ExtraneousFactors` internally, restarted at `factortools.py` lines 1125–1127, and returned the original polynomial as the only factor in 13.3 seconds total. I did not run the ODE test suite.
* **#31081.** I ran `dmp_zz_wang` on the five-variable polynomial. Seed 0 found an irreducible degree-8 image and returned in 0.004 seconds. The leading coefficient is the constant 9. Seeds 5 and 7 each produced three degree-1 and degree-7 splits and both timed out at four seconds in `dmp_expand` at line 996. I limit the match to this reproducer. Reconstructing the Kerr component with seed 1 for setup and seed 2 for the final simplification gave different polynomial degrees on master and the final simplification finished in about 15 seconds.

### Cases excluded

* **#31282, L16.** I traced the main limit for 80 seconds with seed 0. Wang's algorithm ran repeatedly, but there was no Hensel lift. The interruption was in the trigonometric transformation `TR8`. In five-second samples of the three smaller variants I saw polynomial conversion, GCD or square-free work. I did not establish what happens later.
* **#6355** involved restarting with a modified polynomial after lift failure (commit `6b728c5c4a`). **#4697** comment 36993530 hit a missing restart after `ExtraneousFactors` (see the old handler in `ce19861d87`). Neither provides evidence of a costly lift before the restart.
* **#3150** reports overflow in univariate Zassenhaus factorization. **#7079** shows GCD work in `dmp_sqf_part` before Wang's algorithm. **#21528** also stops in univariate factorization. **#23766** concerns constructing a dense polynomial with many exponential generators. **#27320** mentions Wang only to distinguish a different simplification trace. **#22690** gives a numeric radical and no evidence of multivariate lifting. **#16620** is about univariate factorization modulo 2.
* **#19196** timed out in my six-second sample in the resultant for a square-free norm over an algebraic field. **#19360** and **#19688** concern repeated factors in extension-field norm computation. **#23983** and **#26453** discuss expansion and extension-field costs without evidence of a spurious lift.
* **#3416** and **#3941** trace into the older Kronecker implementation. **#3572** and **#3573** predate this Wang implementation. **#3599** reports failed coefficient conversion. **#3960** and **#4442** discuss Wang's algorithm before its availability. **#4667**, **#17780** and **#22805** describe large expansions without evidence that random images trigger the delay.

I screened search hits by title, example and trace. Apart from the runs described above, I did not reproduce historical failures or search for every indirect caller of `factor` in unrelated solver and simplification reports. I did not search external links or attachments.
