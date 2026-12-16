In all three stalls, SymPy substitutes integers for ten variables and gets a quadratic that splits even though the original polynomial is irreducible. Wang’s algorithm then makes millions of recursive multiplication calls trying to reconstruct factors that cannot exist.

## Why the seed matters

The three sums are quadratic in `a`, the first generator. Each is also linear in `n`, with coefficient `-6*a**2*e*i*o`. Its constant term in `n` contains both `b**3*e*m**2` and `-a*f**3*i**2`, so no variable in that monomial coefficient divides the constant term. The polynomial is primitive and linear in `n`, hence irreducible over the rationals. Any split into two factors of positive degree in `a` after substituting for the other variables must be spurious.

In `sympy/polys/factortools.py`, `dmp_zz_factor` passes the primitive square-free part to `dmp_zz_wang` (1195–1202). The latter keeps `a` symbolic and substitutes first zeros, then random integer tuples for the other variables. Each resulting univariate polynomial is an image. `dmp_zz_wang_test_points` (757–780) checks that the leading coefficient survives, the image is square-free and the leading-coefficient conditions hold. A square-free quadratic can still split. These are the relevant lines in `dmp_zz_wang` (1066–1103, excerpts).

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

Here `r` is the fewest factors seen. An irreducible image of full degree rules out a split of the primitive input. Otherwise the algorithm stops once it has three configurations with the best count so far (`sympy/polys/polyconfig.py`, line 18). It compares the largest absolute coefficient of each image and takes the first with the lowest value (1107–1119). Neither the count nor this size comparison establishes that the factors lift.

## Where the time goes

In `dmp_zz_wang` (1122–1127), the restart depends on detecting extraneous factors.

```python
try:
    f, H, LC = dmp_zz_wang_lead_coeffs(f, T, cs, E, H, A, u, K)
    factors = dmp_zz_wang_hensel_lifting(f, H, LC, A, p, u, K)
except ExtraneousFactors:  # pragma: no cover
    if query('EEZ_RESTART_IF_NEEDED'):
        return dmp_zz_wang(orig_f, u, K, mod + 1)
```

All three calls pass the leading-coefficient step. In `dmp_zz_wang_hensel_lifting` (963–1000), each stage restores another variable. Corrections solve polynomial equations recursively in the preceding variables. The common bound `d` is 3 here. At each level `dmp_zz_diophantine` first recurses at the evaluation point (915), then can recurse again for each nonzero correction up to order `d` (926–946). The provisional factors accumulate terms. The lifting routine multiplies them to compute the residual at the start of each stage (977) and after corrections (990–997), with the final product test at 999–1000.

```python
                T = dmp_zz_diophantine(G, C, I, d, p, w - 1, K)
                # ...
                h = dmp_sub(s, dmp_expand(H, w, K), w, K)
                c = dmp_ground_trunc(h, p, w, K)

    if dmp_expand(H, u, K) != f:
        raise ExtraneousFactors  # pragma: no cover
```

In `sympy/polys/densearith.py`, `dmp_expand` calls `f = dmp_mul(f, g, u, K)` (2083). The convolution in `dmp_mul` recurses on coefficient polynomials at the next level (834–842).

```python
    for i in range(0, df + dg + 1):
        coeff = dmp_zero(v, K)

        for j in range(max(0, i - dg), min(df, i) + 1):
            coeff = dmp_add(coeff, dmp_mul(f[j], g[i - j], v, K), v, K)
```

This explains the repeated multiplication frames in the report. The level decreases at each recursive call. A single attempted lift can already be extremely expensive before any restart.

## Measurements

I ran the seven cases on `3de2294ddc` with Python ground types. I reset `sympy.core.random.seed` before each `factor` call. I wrapped the point test, leading-coefficient and lifting routines to record the accepted images, chosen factors and lift count. The following triples are coefficients in descending powers of `a` after removing content and normalizing the sign.

| Failing check | First three accepted images | Chosen factorization | Fourth image in a separate run |
| --- | --- | --- | --- |
| Loop subset 1702, seed 18 | (6,−1,0), (6,−1,0), (11,27,0) | `a*(6*a - 1)` | (8,27,96) |
| Loop subset 2169, seed 13 | (6,−7,1), (6,5,−1), (4,21,0) | `(a + 1)*(6*a - 1)` | (6,1,64) |
| Comment, seed 1 | (3,1,0), (99,247,0), (12,11,0) | `a*(3*a + 1)` | (36,145,−8) |

Each entered its first lift within 0.04 seconds. I counted calls through `densearith.dmp_mul` during that lift, including recursive calls, and counted nonzero terms in the two inputs to the outermost Diophantine corrections using `dmp_to_dict`. At six seconds all three stacks were still in the first lift, multiplying inside `dmp_expand`. The counts are snapshots with instrumentation overhead.

| Check | Terms in the two factors at a correction | Calls to `dmp_mul` by interruption | Lifting line on stack |
| --- | --- | ---: | ---: |
| 1702 | 157 and 258 at stage 7 | 2,785,504 | 996 |
| 2169 | 513 and 514 at stage 6 | 1,942,365 | 996 |
| Comment | 397 and 688 at stage 7 | 2,466,361 | 977 |

The three seed-0 controls found irreducible images on accepted points 3, 2 and 2 respectively. The five-term seed-1 control did so on the first accepted point. None needed to lift the input. To isolate the stopping decision, I repeated the failing calls with the same seeds under `sympy.polys.polyconfig.using(EEZ_NUMBER_OF_CONFIGS=4)`. The first three images matched exactly. The fourth had discriminant −2343, −1535 or 22177 respectively, all nonsquares. All three returned the input unchanged in 0.027–0.038 seconds with no lift.

I also followed a shorter lift to completion. Subset 1928 replaces the comment's `6*a*e**2*i*j*o` with `-2*b**2*e*f*i*m`. With seed 41, the lift raised `ExtraneousFactors` after 758,880 multiplication calls. The retry returned the input unchanged in about 2.05 seconds total.

I did not run the three failing lifts to completion, prove nontermination, exhaust all subsets or seeds, or test the historical Python and SymPy versions. I verified the subset indices with `PYTHONHASHSEED=0`. The seeds in the checks reproduce individual calls independently of the earlier iterations.

## Related issues

I searched SymPy tracker titles for slow or hanging factorizations and the item text for Wang, Hensel lifting, the routine names above, dense multiplication traces and references to the issue numbers. I counted a report as a duplicate where factoring a multivariate integer polynomial showed the same intermittent stall after three split images. I repeated the point and lift tracing on master. In separate runs without wrappers, each slow example below exceeded six seconds.

- **#20456**. I ran both `factor` on the inverse square root and `dmp_zz_wang(g, 6, ZZ, seed=...)` on the supplied quartic. Its original low-level seeds 4 and 16 now returned quickly. A seed scan found 1020 and 2549, which reproduced the stall through both interfaces. Both selected two factors and reached the last lifting stage. With seed 1020 the direct call spent about 10.6 seconds lifting before `ExtraneousFactors`, then returned `[g]` on retry. Seed 0 skipped lifting. This duplicates the intermittent polynomial factorization problem even though the outer expression has a fractional power.
- **#23713**. I ran `factor(expr, m_e)` on the string in comment 1172646251. Seed 43 selected a quadratic and an octic for the 193-term numerator polynomial and stalled in the product at line 977. Seed 0 took about 0.47 seconds. With the same seed 43 and a diagnostic configuration count of 12, the fourth acceptable image ended the search without a lift and gave the seed-0 result. This duplicates the same freeze within a batch of calls to `factor`.
- **#31081**. I ran `dmp_zz_wang(f, 4, ZZ, seed=...)` on the five-variable polynomial. Seeds 5 and 7 chose a linear and a degree-seven factor, then stalled at line 996. Seed 0 returned `[f]` in about 4 ms. With the diagnostic count of 12, seeds 5 and 7 returned `[f]` on the fifth and fourth accepted images respectively. This is the same spurious split and expensive lift on a higher-degree input.

### Candidates excluded

- **#31282, L16**. I gave the main limit and the `1/x - sin(...)` variant six seconds each with seed 0. Both were in polynomial GCD work with no Wang point tests yet. The second stack included Wang factoring the leading coefficient at line 1039. I have no evidence of an unlucky lift in either.
- **#19196**. The algebraic-field product's `factor_list()` was still computing the resultant in `dmp_sqf_norm` after eight seconds with seed 0 and had made no point tests.
- **#6355** concerned wrong exponents on restart with a modified polynomial (commit `6b728c5c4a`, old issue 3256). **#4697** shows a missing restart raising `NotImplementedError`. **#3150** shows integer overflow inside univariate Zassenhaus factorization. None establishes a stalled lift.
- **#7079**, **#18625** and the factorization traceback in **#17483** stop in square-free GCD work. **#24955** reaches dense multiplication through a GCD subresultant calculation. Sharing an arithmetic routine is insufficient evidence.
- **#19360**, **#19688** and **#31289 F1** describe algebraic-extension square-free norm problems. **#23766** reports expansion into many exponential generators. **#22690** concerns a numerical radical. These reports give no evidence of the three split images.
- **#3416**, **#3572** and **#3573** originally reported slow or hanging tests before Wang factorization entered SymPy in March 2009 (`d13389840f`). **#3599** discusses an earlier coefficient error and later mentions potential efficiency improvements without reproducing this stall.

Apart from the runs specified above I screened candidates by their reports and history. I did not run the full ODE tests in #20456, the unpublished list in #23713 or the tensor calculation in #31081. I did not search mpmath, discussions or external links, or investigate every generic simplification timeout.
