When three sampled images of an irreducible polynomial all split, `dmp_zz_wang` can spend minutes lifting one of those spurious factorizations. With seed 5, a 24-term input produced a 451,655-term intermediate product before the final check rejected the lift. The same mechanism accounts for all 11 timeouts, including one on a different polynomial inside `simplify`.

## How the draw determines the work

I used master `3de2294ddc` with Python 3.13 and Python integer ground types. I logged the points accepted by `dmp_zz_wang_test_points`, the factor degrees from `dup_zz_factor_sqf`, and the arguments to `dmp_zz_wang_hensel_lifting`. For the point survey I stopped at entry to the expensive lifts. I timed the actual lifting separately.

In `sympy/polys/factortools.py`, `dmp_zz_wang_test_points` (757–780) checks the leading coefficient, square-freeness of the image and constraints on its leading coefficient factors. These tests allow extra factors introduced by specialization. In `dmp_zz_wang` (1037–1105, excerpts), the zero point fails for the reported polynomial `p` because its image is `9*x0**8`. The subsequent search starts with coordinates in `{-1, 0, 1}`.

```python
randint = _randint(seed)
...
while len(configs) < eez_num_configs:
    for _ in range(eez_num_tries):
        A = [ K(randint(-mod, mod)) for _ in range(u) ]
        ...
        _, H = dup_zz_factor_sqf(s, K)
        ...
        if r == 1:
            return [f]

        configs.append((s, cs, E, H, A))
```

The loop keeps only configurations with the smallest factor count seen so far (1086–1095). The defaults in `sympy/polys/polyconfig.py` (17–20) are three configurations, five draws per radius and a radius increment of two. Once three configurations survive, lines 1107–1119 choose the image with the smallest coefficient max-norm, breaking ties by taking the first. After adjusting leading coefficients, line 1124 calls `factors = dmp_zz_wang_hensel_lifting(f, H, LC, A, p, u, K)`. In `sympy/core/random.py`, `_randint` (208–212) returns the shared `randint` for both `None` and integer seeds, calling `rng.seed(seed)` first for an integer.

For `p`, I enumerated all 81 initial points. Of these, 59 failed the tests, 16 gave degrees 1 and 7, two gave 2 and 6, and only four gave a single degree-eight factor. With seed 5 the accepted points were `(1,1,1,1)`, `(1,-1,-1,-1)` and `(-1,-1,1,-1)`. All three had degrees 1 and 7 and norm 9. The first won the tie.

| Failing checks on `p` | Selected point in order `x1, x2, x3, x4` |
| --- | --- |
| `dmp_zz_wang`, `factor`, `factor_list` with seed 5 | `(1,1,1,1)` |
| Same three with seed 7 | `(-1,-1,1,-1)` |
| `dmp_zz_wang` with seed 21 | `(1,-1,-1,-1)` |
| `dmp_zz_wang` with seed 22 | `(-1,-1,-1,1)` |
| Kerr replay of 1.14 seed 0, call 1 | `(1,-1,1,-1)` |
| Kerr replay of 1.14 seed 2, call 2 | `(-1,1,1,1)` |

Both public functions reached `dmp_zz_factor` line 1201, `H = dmp_zz_wang(g, u, K)`, with the same dense input as the direct calls. The replays restore the random stream observed at entry to `dmp_zz_wang` on SymPy 1.14.0. Every row selected the factor `x0` and a degree-seven factor. All other direct seeds through 23, both passing replays and both checks adding `7*x1**8` found a one-factor image. Feeding the three seed-5 points directly as a flat `seed` sequence reproduced the stall at line 996. Feeding just `[1,1,0,0]` returned `[f]` in under 2 ms.

## Why the lift grows

The constant term of `p` in `x0` is

```text
x1^8 (x4^2 - 1) (5 x3^4 - 2 (x4^2 - 1)^2).
```

It vanishes at every selected point in the table. The coefficient of `x0` there is nonzero. Thus the apparent factor `x0` is simple and survives the square-free test. But `p` has content one and constant leading coefficient 9 in `x0`. Any nontrivial factorization would survive at `(1,1,1,2)` modulo 7, where I verified irreducibility of the degree-eight image `h` by checking `X^(7^8) = X mod h` and `gcd(h, X^(7^4) - X) = 1`.

For seed 5, `x0` remains a factor until the last variable, `x4`, is restored. At `x4 = 1` the cofactor at `x0 = 0` is `2*x1**6*x2*x3**6`. The derivative of the constant term in `x4` there is `10*x1**8*x3**4`. Their quotient, the required first correction to the monic linear factor, is `5*x1**2/(x2*x3**2)`. It has no polynomial expression in the remaining variables.

In `dmp_zz_wang_hensel_lifting` (953–1002), the correction solver works locally about the evaluation point. The bound `d` is 8 even for the variable `x2` of degree 1. The recursive `dmp_zz_diophantine` loop (926–946) takes up to `d` orders in each earlier variable. I extracted the first corrected factor from the call at line 996. It matched the following polynomial exactly, including the two truncated inverse series.

```text
x0 + (x4 - 1) 5 x1^2
     * sum((1 - x2)^j, j=0..8)
     * sum((k + 1) (1 - x3)^k, k=0..8)
```

I checked the corresponding sign changes at all six selected points. Each first correction produced factors with 163 and 391 nonzero terms from a 24-term input.

```python
    d = max(dmp_degree_list(f, u)[1:])
    ...
                T = dmp_zz_diophantine(G, C, I, d, p, w - 1, K)
                ...
                h = dmp_sub(s, dmp_expand(H, w, K), w, K)
                c = dmp_ground_trunc(h, p, w, K)

    if dmp_expand(H, u, K) != f:
        raise ExtraneousFactors  # pragma: no cover
```

Here the local `p` in the code is the prime modulus. Each correction forms the full product before reducing the residual. In `sympy/polys/densearith.py`, `dmp_expand` (2082–2083) calls `f = dmp_mul(f, g, u, K)`. The nested coefficient convolution in `dmp_mul` (836–840) recurses via `coeff = dmp_add(coeff, dmp_mul(f[j], g[i - j], v, K), v, K)`.

I timed the outer products and counted nonzero terms with `dmp_to_dict` in a complete seed-5 run. The first three variables took about 0.026 s in total. The last variable gave the following growth.

| Correction order | Terms in first factor | Terms in second | Terms in product |
| --- | ---: | ---: | ---: |
| 1 | 163 | 391 | 4,483 |
| 3 | 973 | 12,057 | 122,345 |
| 6 | 5,104 | 35,722 | 451,655 |

The last product at line 996 and its repetition at line 999 took about 68 s and 50 s respectively, including measurement overhead. At 180 s the comparison raised `ExtraneousFactors`. The handler in `dmp_zz_wang` (1125–1127) then executed `return dmp_zz_wang(orig_f, u, K, mod + 1)` and returned the correct `[f]` within another 0.03 s.

## The live Kerr call

For `Kerr component: simplify seed 2` I used the exact expression reconstructed in `repro.py` from the 1.14.0 Christoffel symbols. The stack went through `simplify` (`sympy/simplify/simplify.py` line 741, `expr = trigsimp(expr, deep=True)`) and `_futrig` (`sympy/simplify/trigsimp.py` line 1286, `lambda x: _eapply(lambda i: factor(i.normal()), x, trigs),`) into the same integer factorization path.

The slow call on master was the second occurrence of a **seven-variable** polynomial with 42 terms and degree list `(8,8,1,3,7,1,3)`. I compared the dense inputs with the five-variable `p` and found no match on the way to this timeout. Of the 729 initial points for the seven-variable input, 633 failed the tests and **all 96** accepted points split into degrees 2 and 6. Seed 2 got three such images with norms 68, 156 and 10. The chosen point `(1,0,-1,1,-1,1)` gives the primitive image `(X^2 + 1)(3X^6 + 7X^4 + 2X^2 - 1)`. By the fourth restored variable the product already had 117,911 terms. I stopped this run after 65 s.

I repeated seed 2 with a fixed point sequence **only for that second call**, supplying five all-zero draws followed by `(-1,-3,1,3,-2,3)` once the radius reached 3. That point gives one irreducible degree-eight image, ruling out the proposed split. The entire simplification finished in 2.32 s and the symbolic remainder in the check was zero. Seeds 0, 1, 3 and 4 completed without intervention. The separate 1.14.0 replays in the table explain why seed 0 can still expose the original problem even though the current simplification takes a different path.

I did not time every slow lift to completion, compute the entire Kerr tensor, or establish an asymptotic complexity bound. The measurements show intermediate growth on these inputs. I did not test other ground types or the implementations discussed in the comments.

## Related issues

I searched SymPy issue titles, bodies and comments for Wang and Hensel routines, dense polynomial stack frames, seed-dependent timing, factorization hangs, Kerr examples and references to the matching reports. I classify these three as **duplicates**. Each reports intermittent stalls factoring a multivariate integer polynomial. In each case I saw three split images lead to a dense lift on an input for which another draw found a single factor of full degree. The following timeouts on master used a three-second alarm with the original factorization routines.

- **#7540**. I passed the six-term sum from the member's comment to `factor`. With `rng.seed(0)` it took 0.035 s. With seed 1 all three images of the main quadratic split into linear factors. The alarm caught the seventh lifting stage in `dmp_zz_diophantine` called at line 990. The issue's own traceback catches the product at the equivalent of line 996.
- **#20456**. I used the posted dense list `g` in `dmp_zz_wang(g, 6, ZZ, seed=n)`. On the issue-date checkout `8bf808e8bc`, seeds 4 and 16 exceeded four seconds lifting a linear and a cubic factor, while seed 0 took 0.009 s. I supplied a local version comparator for the missing Python 3.13 `distutils.version.LooseVersion` import on that checkout. On master, 4 and 16 both found an irreducible third image within 6 ms. Scanning seeds on master found 1020, which gave three linear/cubic splits and timed out in the sixth lifting stage. The change in which seeds trigger the problem explains why the original two seeds alone are inconclusive.
- **#23713**. I reconstructed the posted rational expression and ran `factor(expr, m_e)`. With `rng.seed(0)` it took 0.26 s. With seed 43 the 193-term polynomial of degree 10 had three splits of degrees 2 and 8. The alarm caught the product at line 977 in the sixth lifting stage. This supports the collaborator's suggested link to #20456.

### Matches I excluded

- **#31282, L16** mentions Wang in a limit calculation. I tried the reported sum and its `1/x` variant with seed 1. At ten seconds the variant was still processing leading coefficients without an accepted point and the main example had yet to enter Wang. In a separate 16-second run per example, the only lift I saw was bivariate and returned before the timeout.
- **#19196** was in `dmp_sqf_norm` at `dmp_ext_factor` line 1433 when my seed-0 run timed out at 16 s. **#19688** and **#31289, F1** also describe algebraic extension norm computations. **#19360** identifies an error in `dmp_ext_factor`. **#23623** profiles Gaussian integer and extension factoring without evidence of a spurious lift.
- **#7079** and **#18625** show GCD work in `dmp_sqf_part` before Wang. **#13029** concerns square-free decomposition with partial generators. **#3150** and **#21528** show univariate Zassenhaus work, **#22400** concerns factoring a univariate resultant, and **#16620** uses a univariate polynomial over a finite field.
- **#6355** concerns a wrong result from restarting with a modified input (commit `6b728c5c4a`). **#4697** describes a missing restart that raised `NotImplementedError`. Neither identifies a time-consuming lift.
- **#3416** shows the older `kronecker_mv` routine and **#3572** and **#3573** report hangs from that period without evidence of Wang lifting. **#3599** fails converting coefficients. **#22690** concerns a numeric radical and **#23766** concerns generator construction after expanding an exponential.
- **#3960** and **#4442** discuss implementing Wang's algorithm in the context of module migration and polynomial GCDs. Neither reports a slow lift.
- **#31083** and **#31198** mention Kerr calculations but concern a Gröbner-method exception and dictionary handling in `Factors`, respectively.

I did not search mpmath, discussions or external links for duplicates, exhaustively rerun unrelated performance reports, or test every expression in the loops and lists of the matching issues.
