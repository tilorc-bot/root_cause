All 11 timeouts come from dense Hensel lifting of a split that exists only after specialization. SymPy can choose three evaluation points that all give too many factors. It then builds and repeatedly multiplies large trial factors before checking whether their product is the input.

## How the seed changes the work

I traced master `3de2294ddc` with Python integer ground types. In `sympy/polys/factortools.py`, `dmp_zz_factor` calls `H = dmp_zz_wang(g, u, K)` (line 1201). In `dmp_zz_wang`, `randint = _randint(seed)` (1037) uses the shared generator. In `sympy/core/random.py`, `_randint` (208–212) returns `randint` for `None` and calls `rng.seed(seed)` first for an integer. This explains why seeding before the public calls reproduces the direct calls.

Wang leaves the first variable free and evaluates the others at zero, then at random integers if needed. The initial random range here is −1 through 1. In `dmp_zz_wang_test_points` (757–780), the tests include

```python
if not dmp_eval_tail(dmp_LC(f, K), A, u - 1, K):
    raise EvaluationFailed('no luck')

g = dmp_eval_tail(f, A, u, K)

if not dup_sqf_p(g, K):
    raise EvaluationFailed('no luck')
```

These preserve degree and exclude repeated factors. The further non-divisor test concerns the leading coefficient. A square-free image can still have extra **distinct** factors.

The default `'EEZ_NUMBER_OF_CONFIGS': 3` is in `sympy/polys/polyconfig.py` (18). In `dmp_zz_wang` (1066–1119), a smaller factor count clears the candidates and larger counts are skipped. The stopping conditions are

```python
if r == 1:
    return [f]

configs.append((s, cs, E, H, A))

if len(configs) == eez_num_configs:
    break
```

One irreducible image suffices here because the leading coefficient survives and the input is primitive in the first variable. Conversely, three different points can give the same misleading split. The tie-break compares `dup_max_norm(s, K)`, the size of the image coefficients. It cannot establish that the split lifts.

## Which checks take this path

I logged the accepted points, image factor degrees from `dup_zz_factor_sqf`, and arguments at entry to `dmp_zz_wang_hensel_lifting`. Each row below had three retained two-factor images. The direct lift check bypasses this selection.

| Failing checks | Selected point in generator order after the first | Image degrees |
|---|---|---|
| `wang`, `factor`, `factor_list` seed 5 | (1, 1, 1, 1) | 1, 7 |
| Same three, seed 7 | (−1, −1, 1, −1) | 1, 7 |
| `wang` seed 21 | (1, −1, −1, −1) | 1, 7 |
| `Kerr seven-variable wang` seed 3 | (−1, 0, 6, 1, −1, 3) | 2, 10 |
| `simplify Kerr` seed 1 | (1, −1, 0, 1, 1, −1) | 2, 10 |
| `simplify Kerr` seed 4 | (1, −1, −1, −1, 1, 1) | 2, 10 |

For the five-variable polynomial the constant coefficient in `x0` is

```
x1**8 * (x4**2 - 1) * (5*x3**4 - 2*(x4**2 - 1)**2)
```

Every retained point in the first three rows has `x4 = ±1`. All give the factor `x0`. At the all-ones point its cofactor has constant term 2, so the root is simple. For seed 5 the other two points were (1, −1, −1, −1) and (−1, −1, 1, −1). All three image norms were 9 and the first point won the tie. The original polynomial is primitive and linear in `x2` (I computed coefficient gcd 1). Seed 6 instead gave one degree-eight factor at (1, −1, 0, 0). Adding 1 to the polynomial gave an irreducible degree-eight image at zero for all three public-call controls.

For `simplify` I matched the dense input by equality to `seven_variables()` in the script. The stack passed through `trigsimp`, `_futrig`, and `factor`. **The slow input here had seven variables**, unlike the five-variable example attributed to that step in the issue. I verified 83 terms, degree one in `M`, and content one in `M` treating the four trig generators as independent. At all three selected points and at (−1, −2, −2, 1, −1, −1) from `Kerr seven-variable lift`, both `a` and `cos(theta)` specialize to ±1. Thus `sigma` and `a**2 + r**2` both become `r**2 + 1`. Every term in the script's numerator contains one of them. I saw the resulting quadratic in each image, up to a scalar. Direct seed 2 saw a split but then found a single degree-12 factor.

## Where the time goes

In `sympy/polys/factortools.py`, `dmp_zz_wang_hensel_lifting` restores one variable at a time. The correction order in the new variable is bounded by `dj` (979–981), but the recursive Diophantine calculation for the earlier variables uses a common bound (963, 990)

```python
d = max(dmp_degree_list(f, u)[1:])
# ...
T = dmp_zz_diophantine(G, C, I, d, p, w - 1, K)
```

For the five-variable input this permits order 8 even in `x2`, whose input degree is 1. The loop in `dmp_zz_diophantine` (926–946) recurses for nonzero corrections. After updating the factors the lift computes a full product before reducing the error modulo the prime (996–1000)

```python
        h = dmp_sub(s, dmp_expand(H, w, K), w, K)
        c = dmp_ground_trunc(h, p, w, K)

if dmp_expand(H, u, K) != f:
    raise ExtraneousFactors  # pragma: no cover
```

In `sympy/polys/densearith.py`, `dmp_expand` calls `f = dmp_mul(f, g, u, K)` (2083). For each output coefficient, `dmp_mul` (836–840) repeats the convolution in the next variable

```python
for j in range(max(0, i - dg), min(df, i) + 1):
    coeff = dmp_add(coeff, dmp_mul(f[j], g[i - j], v, K), v, K)
```

I wrapped `dmp_expand` and counted nonzero terms with `dmp_to_dict` on seed 5. The input has 24 terms and degrees (8, 8, 1, 6, 6). With `x4 = 1` the factor `x0` survives restoration of all the earlier variables. Restoring `x4` changes that abruptly.

| Correction order in x4 | Terms in the two trial factors | Terms in the raw product |
|---|---|---|
| 0 | 1 and 7 | 7 |
| 1 | 163 and 391 | 4,483 |
| 3 | 973 and 12,057 | 122,345 |
| 6 | 5,104 and 35,722 | 451,655 |

The last product had degrees (8, 16, 16, 16, 12), already incompatible with the input. The final equality test computed it again. Of 50 stack samples starting at one second and spaced five seconds apart, 48 were inside `dmp_mul` under `dmp_expand`. I stopped at 250 seconds during the final multiplication. For each of the four seven-variable points I separately called the lift with Wang's computed leading coefficients and prime. All exceeded four seconds while restoring the fourth of six variables. At the explicit point the two factors had already grown to 1,562 and 4,514 terms.

## Isolating the cause

In a separate run I raised `ExtraneousFactors` on entry to the target lift for these independently verified irreducible inputs. This exercised the existing handler in `dmp_zz_wang` (1122–1127)

```python
try:
    f, H, LC = dmp_zz_wang_lead_coeffs(f, T, cs, E, H, A, u, K)
    factors = dmp_zz_wang_hensel_lifting(f, H, LC, A, p, u, K)
except ExtraneousFactors:  # pragma: no cover
    if query('EEZ_RESTART_IF_NEEDED'):
        return dmp_zz_wang(orig_f, u, K, mod + 1)
```

All eight failing Wang and public factorization calls then returned the expected factors in under 0.2 seconds each. Both failing Kerr simplifications completed without the script's cancellation cache and gave −299/4374 at the script's test point. This intervention isolates the cost of the lift. It does not test the standalone lift's return value.

I also ran the smaller polynomial obtained by setting `x1 = 1` without forcing exceptions. Seeds 5 and 7 reached the same linear and degree-seven image factors as before. The lift itself raised `ExtraneousFactors`, and Wang retried and returned the original polynomial as its only factor. Seed 6 finished without lifting.

I did not wait for the full-size rejected lifts to finish, establish an asymptotic growth rate, or time the whole Riemann tensor. The last comment supplies a point but omits its polynomial. I used the seven-variable polynomial captured here and cannot verify that it is identical to the one in the external branch.

## Related issues

I searched SymPy issue bodies and comments for Wang and EEZ function names, Hensel lifting, dense product calls, cross-references and intermittent factorization symptoms. I also screened titles for slow or hanging factorization and trigonometric simplification. I required evidence of an extraneous split followed by expensive lifting.

* **#7540.** I ran `factor` on the six-term sum in the first comment. Seed 0 completed without the large lift. With `rng.seed(1)`, all three images split into two linear factors. The chosen image had factors `a` and `3*a + 1`. Four seconds into lifting I interrupted dense multiplication in `dmp_zz_diophantine`. Forcing rejection at lift entry returned the same unfactored sum as seed 0.
* **#20456.** I verified that the posted dense list equals the representation of `sum(a[i]*(t*x)**i for i in range(5))` in order `x, t, a0, ..., a4`. It is monic linear in `a0`. On SymPy 1.7, seeds 4 and 16 selected linear times cubic images and both exceeded three seconds inside the lift. Seed 3 and both forced-rejection runs returned the single factor in under 0.1 seconds. To import 1.7 on Python 3.13 I substituted `packaging.version.Version` for the missing `distutils.version.LooseVersion` in import and interactive helpers. On master no seed from 0 through 704 entered the outer lift. Replaying seed 4's three 1.7 points on master with `mod=11` and a flattened sequence seed selected (−5, −1, 3, −4, 1, 9) and exceeded four seconds in `dmp_expand` inside the lift. I did not reproduce the later ODE test separately.
* **#23713.** I ran the comment's `factor(expr, m_e)`. Seed 0 completed. Seed 43 gave three degree-2 plus degree-8 images of the 193-term integer polynomial. The selected quadratic was `m_e**2 + 1`. At four seconds the lift was multiplying dense factors. Forcing rejection produced the same result as seed 0. I also reproduced the split directly on the captured polynomial with seed 14.

I excluded the following candidates.

* **#6355** concerned the wrong polynomial on restart, as shown by commit `6b728c5c4a`. **#4697** describes an unimplemented retry branch and separate expansion costs. **#3150** reports an integer overflow in the Wang traceback. **#3599** concerns rational coefficients, and **#3960** and **#4442** discuss Wang before its implementation. None establishes a costly spurious lift.
* **#7079** and **#18625** stop in square-free preprocessing before Wang. For **#31282 L16**, I tried the main limit and all three slow variants with seed 0 and a 15-second limit each. The stacks showed polynomial GCD work, including leading-coefficient processing inside Wang. No lift was observed before interruption.
* **#19196** was in the resultant calculation for `dmp_sqf_norm` at ten seconds. **#19360** and **#19688** concern square-free norms over extensions. Their examples finished here without lifting.
* The examples I ran from **#3416**, **#3572/#3573** (the same three-term sum), and **#7705** finished without a lift at seed 0. **#9032** was expanding an expression at ten seconds with no lift. **#16259** describes slow trig simplification without evidence of a seed-dependent split. **#23766** shows the cost of generating many polynomial variables.
* **#10963**, **#17483**, **#23131**, **#23623**, **#24461**, **#24955** and **#25581** mention dense multiplication in powering, GCD, direct multiplication or other profiles without evidence tying it to a spurious Wang split.

I did not exhaust the combinations in #7540, test every seed or historical release, or search mpmath, discussions and external repositories. Reports without recognizable factorization symptoms or stack frames could have been missed.
