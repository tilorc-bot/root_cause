With `permute=True`, SymPy's `diophantine` treats a binary quadratic with one linear term as if it had none. It then changes the sign of the variable in that term and returns pairs that fail the equation. This accounts for all four failing checks, including the one with an `x*y` term.

## Where the extra pairs enter

In `sympy/solvers/diophantine/diophantine.py` at `3de2294ddc`, `diophantine` classifies the expression at line 1368. For `binary_quadratic` with two variables, it initializes `xy_coeff` and `x_coeff` to `True` (1416–1417). The former tests the single mixed term. The latter combines **both** linear coefficients (1425–1443, with comments omitted).

```python
var_mul = list(subsets(v, 1))
for v1 in var_mul:
    try:
        coeff = c[v1[0]]
    except KeyError:
        coeff = 0
    x_coeff = bool(x_coeff) and bool(coeff)
if not any((xy_coeff, x_coeff)):
    do_permute_signs = True
elif not x_coeff:
    permute_few_signs = True
```

For a linear part `d*x + e*y`, the loop computes `bool(d) and bool(e)`. Its false result conflates three cases, namely only `x` present, only `y` present and neither present. The first two cases have a sign restriction that the third lacks.

After `solution = diop_solve(base, param)` (1462) and the merge into `sols` (1476), the flags control which integer tuples enter the result (1489–1498).

```python
for sol in sols:
    if all(int_valued(s) for s in sol):
        if do_permute_signs:
            permuted_sign = set(permute_signs(sol))
            final_soln.update(permuted_sign)
        elif permute_few_signs:
            lst = list(permute_signs(sol))
            lst = list(filter(lambda x: x[0]*x[1] == sol[1]*sol[0], lst))
            permuted_sign = set(lst)
            final_soln.update(permuted_sign)
```

Without a mixed term, all sign choices pass. With a mixed term, the filter preserves the product, so it still accepts simultaneous negation. Both branches preserve the quadratic part but negating both coordinates changes the polynomial by `-2*(d*x + e*y)`. Neither branch checks the resulting pair against the equation before returning `final_soln` at line 1506.

## Experiments on master

I used `sys.settrace` on the clean checkout to record the coefficient reads at 1432, flags at 1444, `solution` and `sols` at 1488, and sign variants at 1493 and 1498. I substituted every output into the original polynomial. With integer symbols and `f = x**2 + x + y**2`, the following were the only additions. Every added pair gave **2**.

| Failing check | Expression | Linear coefficients | From the merged solutions | Added by sign expansion |
|---|---|---|---|---|
| reported equation: permute=True | `f` | (1, 0) | (-1, 0) | (1, 0) |
| linear term in y only | `x**2 + y**2 + y` | (0, 1) | (0, -1) | (0, 1) |
| both signs of y valid with a linear term in x | `f - 1` | (1, 0) | (-1, ±1) | (1, ±1) |
| linear term in x with a mixed quadratic term | `f + x*y` | (1, 0) | (-1, 0), (-1, 1) | (1, 0), (1, -1) |

In every row, `diop_solve` and the merged set agreed and contained exactly the expected roots. The first three ran line 1493. The fourth ran line 1498, preserving products 0 and -1 respectively. As an isolation experiment, I kept `permute=True` and temporarily replaced the module's `permute_signs` with `lambda sol: iter([sol])` in memory. All four results then matched both the expected sets and the separate `permute=False` runs.

The controls distinguish the two meanings of `x_coeff`. For `f + y` both coefficients were 1, so neither flag was set. For `x**2 + y**2 - 1` both were zero, so line 1493 ran and every sign variant was valid. I did not test the three-variable coefficient loop or establish completeness of the underlying solver for general quadratics.

## Related issues

**#31275, V235 is a duplicate.** It identifies the eight-pair expectation in `sympy/solvers/diophantine/tests/test_diophantine.py:563–564`. I traced `diophantine(x**2 + y**2 + 3*x - 5, permute=True)`. The coefficients (3, 0) again produced false `x_coeff` and false `xy_coeff`. Line 1493 expanded the four valid pairs (-4, ±1) and (1, ±1) to include (-1, ±1) and (4, ±1), with residuals -6 and 24 respectively. The same isolation experiment returned only the four valid pairs. I also enumerated integers from -5 to 2 for x and -3 to 3 for y, which covers all possibilities by `(2*x + 3)**2 + 4*y**2 = 29`. This is the same invalid reflection of a binary quadratic with one linear term, recorded in a test.

I ruled out the following candidates.

- **#16110** uses the V235 equation but reports an unused loop variable and calls the eight-pair set correct. I checked commit `3e509e3898c`. The old loop read `c[var[0]]` twice. That commit changed the lookup to `c[v1[0]]` and added the eight-pair assertion. The current trace reads both coefficients correctly.
- **#18504** concerns valid symmetries with permutations disabled. For `x**2 + y**2 - 225` I saw all 12 pairs before expansion. **#11956** reports missing roots for two forms with no linear terms. I got both roots of the first and all four of the mixed form with either flag.
- **#18186** concerns losing `permute` on reordering symbols and **#18196** concerns classifying a negated quartic. I obtained eight solutions for both signs of `x**4 + y**4 - 97` in both symbol orders. These use the even-power path.
- **#18138** reports an `xreplace` exception inside the quadratic solver with permutations off. I got the correct two roots for its `x**2 - x - y**2` by default. Enabling permutations does add (-1, 0) today, but that is a different call and symptom. **#18628** reports a missing root with both linear coefficients nonzero. I got (16, 4) with either setting. **#26783** concerns positivity filtering with permutations off. Its three candidate pairs satisfy the polynomial.
- **#31286 D2** gives a bad parameterized family directly from `diop_quadratic(x**2 + x*y + 2*x)`, which I reproduced without calling `diophantine`. **D4** gave an empty set for `x**4 + y**4 - 16` with either flag, leaving no tuples to expand. **#31275 V236–V237** concern a ternary form and a parameterized family respectively.
- I checked for indirect calls through `ImageSet` intersection. **#18114, #18115 and #18122** concern missing or malformed parameterized solutions. I got the same symbolic families for `x**2 - 1 - y` and `x**2 - y` with either flag. **#18081 and #19784** use linear expressions with irrational coefficients. **#31288 H2–H3** concern symbol capture and unsupported coefficients or parameters. Its `I*x**2 - y` example raised `IndexError` with either flag.

I searched both tracker copies' issue texts and comments for permutation options, sign flags and Diophantine terminology, and screened SymPy issue titles, references to #31243 and quadratic `ImageSet` intersections. I did not search pull request or discussion threads systematically, rerun historical versions for the rejected issues, or test every indirect caller.
