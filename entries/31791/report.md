# Why ask rejects the empty matrix in #31791

On SymPy `3de2294ddce790c550e4439ec7a61b4a0c094bfd`, nine type-specific predicate handlers give definite answers based on rules for **positive** square sizes. Each accounts for two failing checks, one with size `0` and one with `n = Symbol("n", integer=True, nonnegative=True)`.

## Which code decides each check

All nine functions are named `_(expr, assumptions)` in `sympy/assumptions/handlers/matrices.py`. The table gives their registration through return lines. Each occupied cell identifies both the `0x0` and `nxn` checks for that class and predicate.

| Predicate | ZeroMatrix | OneMatrix |
| --- | --- | --- |
| Q.invertible | 147–149 | 151–153 |
| Q.orthogonal | 251–253 | — |
| Q.unitary | 315–317 | — |
| Q.fullrank | 344–346 | 348–350 |
| Q.positive_definite | 399–401 | 403–405 |
| Q.diagonal | — | 574–576 |

**ZeroMatrix (10 failures).** All five registrations have the same body, shown here for invertibility.

```python
@InvertiblePredicate.register(ZeroMatrix)
def _(expr, assumptions):
    return False
```

The result is independent of size. A zero matrix of positive square size has a nontrivial kernel. At size zero it is the identity, has full rank zero and equals its own inverse, transpose and adjoint. Positive definiteness holds because there is no nonzero vector to test. An unknown nonnegative size admits both cases.

**OneMatrix (8 failures).** All four registrations repeat this test.

```python
@InvertiblePredicate.register(OneMatrix)
def _(expr, assumptions):
    return expr.shape[0] == 1 and expr.shape[1] == 1
```

At size zero the first comparison rules out the empty identity, which also has no off-diagonal entries. For symbolic size, `==` checks structural equality. The symbol differs structurally from `1` even though it can take that value. The first comparison therefore returns Python `False` for both inputs. Size 1 gives the identity, while size 2 has off-diagonal ones and annihilates `(1, -1)`. All four properties depend on the size.

## How the result reaches ask

In `sympy/assumptions/assume.py`, `AppliedPredicate._eval_ask` (153–154) calls `self.function.eval(self.arguments, assumptions)`. In `Predicate.eval` (346), `result = self.handler(*args, assumptions=assumptions)` dispatches on the matrix class. In `sympy/assumptions/ask.py`, `ask` (542–547) accepts a definite answer immediately.

```python
res = key(*args)._eval_ask(assumptions)
if res is not None:
    return bool(res)

# using satask (still costly)
res = satask(proposition, assumptions=assumptions)
```

## Experiments on clean master

- I used `sys.setprofile` to record handler returns during each failing `ask` call. Each hit exactly one matrix handler, at the lines in the table. Its return value, a direct call to `predicate.handler.dispatch(type(matrix))(matrix, S.true)`, and the public answer all gave `False`. None of the 18 calls entered `satask`, `lra_satask`, `_is_empty_or_1x1`, `_eval_determinant` or `_eval_inverse`.
- In nine separate trials I temporarily replaced one registration in memory using `predicate.handler.add((cls,), lambda expr, assumptions: None)`, ran all 54 checks, then restored the original function. Each trial reduced the failure count from 18 to 16. Only that cell's two failures disappeared, with both queries returning `None`. Restoring all registrations reproduced the original 18 failures.
- I substituted 0, 1 and 2 into both symbolic matrices before calling `as_explicit()`. I checked determinant, rank, products with the transpose and adjoint, `is_positive_definite` and `is_diagonal()`. Both empty matrices passed all six tests. At sizes 1 and 2 every definite answer from `ask` agreed with the explicit calculation. For the symbol itself, `n.is_zero` was `None`, `n == 1` was `False` and `Eq(n, 1)` remained unevaluated.
- For `Identity(0)` the six handlers returned `True`. The diagonal handler shared with `ZeroMatrix` returned `True` at line 593. For empty `OneMatrix`, orthogonality and unitarity had no matching handler. Both calls reached the SAT and linear arithmetic fallbacks and returned `None`, an allowed outcome under #27445.

I did not test the nine registrations with rectangular inputs, extra assumptions or composite symbolic dimensions. I did not run the full SymPy suite or compare releases.

## Related issues

I found no other issue with evidence of the same failing registrations. I searched the mirrored SymPy and mpmath issue titles, bodies and comments for the six predicate names, handler names, matrix class names and variants of zero, all-ones and empty matrix terminology. I also checked references to #31791 and #31231. I excluded pull requests, including #31793, from the issue list.

- **#30900 E3-23 and E4-10** concern the same empty matrices. Tracing `.det()` and `.inverse()` showed calls to `_eval_determinant` and `_eval_inverse` in `sympy/matrices/expressions/special.py` with no matrix predicate handlers. Both determinants were 1 and each inverse equalled its input. The production changes in merge `453f9ca27a` (#31231) were confined to that file.
- **#30900 E1-8 and E4-9** also gave `False` for symbolic dimensions. I traced the square test to line 39 and the other queries on a 2-by-`n` symbol to `MatrixSymbol` registrations. **E4-11** uses `ZeroMatrix(2, 3)`, but its diagonal query returned `True` at line 593. The disagreement concerns implications of diagonality for rectangular matrices.
- **#30900 E4-5, E4-7, E4-8 and E4-15**, **#31748** and **#31291 H1–H3, H14** concern other expression types. I traced representative queries on products, powers, a sum, a slice and an explicit matrix. For example, the wide congruence in #31748 returned `True` in the `MatMul` handler at line 373, and #31291 H14 used the `MatrixBase` rank comparison at line 170. None reached the nine registrations.
- **#31275** and **#30900 E4-6** concern inferring positive definiteness from orthogonality. Both `ask` and `_ask_recursive` gave `None` on a square matrix symbol. **#30278** calls `satask` directly on a rectangular symbol. Its singularity query gave `True` without calling a matrix handler.
- **#31355** and **#31366** use zero blocks. Both triangular determinants queried invertibility only of the diagonal matrix symbols. The upper triangular inverse stayed unevaluated without a matrix predicate call. **#21866** and **#22238** report inverse signs with positive-size blocks, where the zero blocks really are singular.
- **#10383** and **#28067** concern explicit empty matrices. I got 1 from `Matrix(0, 0, []).det()` and an empty row from `Matrix([]).diagonal()`, both without predicate calls. **#19109** concerns Python truth testing, **#17131** the scalar attribute `is_zero`, and **#24149** dimension validation during multiplication. None describes these predicate queries.

I did not search discussions, external links or attachments. I screened the block sign, truth testing, scalar attribute and multiplication validation reports by reading their examples. I did not rerun every example in the multi-part reviews or trace unrelated operations that might call these predicates indirectly.
