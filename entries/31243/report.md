# Invalid sign changes in binary quadratic solutions

All five failures have one cause. With `permute=True`, `diophantine` treats a quadratic with exactly one linear term as if it had none. It finds the correct integer pairs, then adds sign variants that change the value of the polynomial.

## Where the symmetry test goes wrong

In `sympy/solvers/diophantine/diophantine.py` at `3de2294ddc`, `diophantine` gets `v, c, t = classify_diop(eq)` at line 1368. For a binary quadratic, lines 1413–1424 initialize `x_coeff = True` and determine whether the mixed coefficient is nonzero. Lines 1425–1443 then select the sign operations (comments omitted).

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

For a linear part `d*x + e*y`, the final `x_coeff` means **both** coefficients are nonzero. Its false value conflates one nonzero coefficient with two zeros. For the reported input the loop reads 1, then 0. With the variables exchanged, it reads 0, then 1 and stays false.

Lines 1490–1498 apply the selected operation to each integer pair.

```python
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

Without a mixed term, the first branch admits every sign combination. With a mixed term, the second preserves the product, so it still admits simultaneous negation. Negating both coordinates preserves the entire quadratic part but changes the polynomial by `-2*(d*x + e*y)`. Neither branch checks the resulting pairs against the equation.

## Experiments on master

I traced `diophantine` with `sys.settrace` on the clean tree, recording the coefficients at line 1432, the flags and `sols` at 1488, and each update at 1493 or 1498. For every failing check, `sols` already equalled the expected set and the result with `permute=False`. Substitution gave zero for every pair in `sols` and **2** for every added pair below.

| Check | Update line | Valid pair → extra pair |
| --- | --- | --- |
| linear x with permute=True | 1493 | `(-1, 0) → (1, 0)` |
| linear y only | 1493 | `(0, -1) → (0, 1)` |
| negative linear x | 1493 | `(1, 0) → (-1, 0)` |
| linear x with nonzero y | 1493 | `(-1, ±1) → (1, ±1)` |
| linear x with cross term | 1498 | `(-1, 1) → (1, -1)` and `(-1, 0) → (1, 0)` |

For the control with both linear terms, `x_coeff` stayed true and neither branch ran. With no linear terms, line 1493 produced only pairs already in `sols`.

I isolated the decision by wrapping only the first `classify_diop` call in each run. I supplied a copy of its coefficient dictionary with the missing linear coefficient set to 1, leaving the actual equation and all subsequent solver calls untouched. With `permute=True`, calls to `permute_signs` dropped to zero and exactly the extra pairs disappeared in all five cases. In a separate run, making `permute_signs` yield only its input also reproduced the original `sols` in all five cases.

I did not test the ternary branch or exhaustively check reducible, indefinite or parametric quadratics.

## Related issues

**#16110 (the result labelled “corrected”) and #31275 (V235)** use the same example, `diophantine(x**2 + y**2 + 3*x - 5, permute=True)`. I traced it on master. The coefficients 3 and 0 leave `x_coeff` false, and line 1493 expands `(-4, ±1)` and `(1, ±1)` into eight tuples. The new pairs `(4, ±1)` give 24 and `(-1, ±1)` give −6. Both isolation experiments above removed exactly these four pairs.

- **#16110** originally reported an unused loop variable. Its old code read the first coefficient twice. I ran the example at `a302bbeb5f` and its child `3e509e3898` using import compatibility shims for Python 3.13's missing legacy collections and distutils names. The parent returned four valid pairs in both modes. The child read both coefficients and returned eight only with `permute=True`. Only that eight-tuple result shares this cause.
- **#31275 V235** identifies the same eight-tuple expectation introduced in `3e509e3898` and still present in `sympy/solvers/diophantine/tests/test_diophantine.py:563–564`. V236 concerns a ternary form and V237 a parameterized family from a lower-level solver.

I searched the local SymPy and mpmath issue and PR text, including comments, for Diophantine solver names, permutation flags, sign changes and references to #31243. I also searched SymPy issues for the example expressions and quadratic `ImageSet` intersections, since that handler calls `diophantine` with permutations enabled. I excluded PRs, including #31245, from the issue list.

Other candidates I ruled out were as follows.

- **#11956 and #18504** have no linear terms. On master both #11956 examples already had all valid pairs before expansion. All 12 pairs in #18504 were present even with permutations off.
- **#18186 and #18196** involve quartics and missing permutations after variable reordering or negation. I got all eight solutions for both orders and both signs of `x**4 + y**4 - 97`. **#31286 D4** also uses even powers. I traced `x**4 + y**4 - 16` and found an empty base set before permutation. D2 concerns parameter handling in a lower-level solver.
- **#18138** reports an exception inside `diop_solve` with default options. Its equation `x**2 - x - y**2` does exhibit this sign bug on master if I add `permute=True`, but that was a different call from the reported crash.
- **#11955, #18114, #18115, #18122 and #25775** concern parameterized solutions, missing families or exceptions. I ran the underlying quadratics with both settings on master and observed no calls to `permute_signs`. **#18156 and #18628** report missing solutions with both linear coefficients nonzero and default options.
- **#20395 and #29269** concern `syms` index mapping. **#18081 and #19784** involve linear expressions with irrational coefficients. **#18237** uses two linear maps. **#31288 H2–H3** concern variable capture, complex coefficients or extra parameters. The quadratic `I*x**2 - y` raised before any sign expansion in my run.

I did not search discussions or external trackers, rerun every historical report, or trace every indirect caller.
