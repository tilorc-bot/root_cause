The `MatMul` handler for `Q.positive_definite` treats full rank of `A.T` as sufficient to transfer positive definiteness from `M` to `A.T*M*A`. For wide `A`, this loses the nonzero kernel of `A`. The same branch accounts for all five failures, including both `A.T*A` checks.

## Where the inference goes wrong

In `sympy/assumptions/handlers/matrices.py:364–374`, the function named `_` registered for this predicate and type is

```python
@PositiveDefinitePredicate.register(MatMul)
def _(expr, assumptions):
    factor, mmul = expr.as_coeff_mmul()
    if (all(_ask_recursive(Q.positive_definite(arg), assumptions)
            for arg in mmul.args) and factor > 0):
        return True
    if (len(mmul.args) >= 2
            and mmul.args[0] == mmul.args[-1].T
            and _ask_recursive(Q.fullrank(mmul.args[0]), assumptions)):
        return _ask_recursive(Q.positive_definite(
            MatMul(*mmul.args[1:-1])), assumptions)
```

For the wide cases the first test stops at `A.T`, which is rectangular. The second test matches the outer factors. The transpose handler for `FullRankPredicate` (lines 352–354) answers the rank query with `return _ask_recursive(Q.fullrank(expr.arg), assumptions)`. This correctly preserves rank under transpose. The error occurs when lines 370–374 discard both outer factors without distinguishing full row rank of `A` from full column rank.

For real `A` and positive definite `M`, the quadratic form at `v` is `(A*v).T*M*(A*v)`. It is strictly positive for every nonzero `v` exactly when `A` is injective. A full-rank m by n matrix with m < n has nullity n − m. Every vector in that kernel also lies in the kernel of both products.

## Experiments on master

I used `sys.settrace` on the unchanged reproducer at `3de2294ddce7` to record recursive queries and handler returns. In all five failures, positive definiteness of the transpose returned `False`, its full rank returned `True`, and the outer product handler returned `True` at line 373.

- For the 2×3 and 3×5 `A.T*M*A` checks and the recursive `Y.T*X*Y` check, the middle expression was a one-factor `MatMul`. The assumption on `M` (or `X`) made its sole factor positive definite, so the inner call returned `True` at line 369.
- For the 2×3 and 3×5 `A.T*A` checks, the middle slice was empty. `MatMul()` returned `GenericIdentity` (`sympy/matrices/expressions/matmul.py:41–45`). The `Identity` handler returned `True` at `handlers/matrices.py:397`.

The public queries returned directly at `sympy/assumptions/ask.py:544`, before SAT inference. The recursive check returned at line 661. It reproduces the assertion in `sympy/assumptions/tests/test_matrices.py:156–157`, which expects `True` for a 2×3 `Y`.

To isolate the branch, I temporarily wrapped the handler module's `_ask_recursive` in memory, returning `None` only for calls from line 372 and delegating every other call unchanged. All five wrong answers changed to `None`. The four correct answers for square and tall real matrices also changed from `True` to `None`. The same branch therefore supplies the answer on both sides of the shape boundary. Independently, omitting only `Q.fullrank(Y)` on unmodified master gave `None` for both wide products.

As an exact check I used `Matrix([[1, 0, 1], [0, 1, 1]])` for `A` and `Matrix([[2, 1], [1, 2]])` for `M`. SymPy found rank 2 for `A` and confirmed that `M` was positive definite. Both 3×3 products had rank 2, annihilated `Matrix([-1, -1, 1])`, and returned `False` from `.is_positive_definite`. I did not test symbolic dimensions, complex entries, or older releases.

## Related issues

**#30900, E4-5, second example only, is a duplicate.** With 2×2 `X` and 2×3 `Y`, I ran `ask(Q.positive_definite(Y.T*X*Y), Q.positive_definite(X) & Q.fullrank(Y))`. It returned `True` at the same outer handler line 373 after the same transpose rank query. Masking line 372 changed it to `None`. This is the reported wide product with different symbol names.

I excluded the first example in E4-5 and E4-7 of #30900. I traced the former with two positive definite 2×2 factors `X*Z`. It returned `True` at line 369 before testing for transposes. The latter, asking for full rank of `W*Y` with full-rank 3×2 and 2×3 factors, returned `True` in the separate `FullRankPredicate` handler at line 329. Both results persisted when I masked line 372. E4-14 concerns differentiation of a singular Gram determinant.

Other candidates I ruled out were

- **#8803** asks about `X*X.T` for invertible `X`. I got the requested `True` for a 2×2 symbol. The same branch runs, but invertibility precludes the kernel at issue here.
- **#31275 V1** concerns an implication from orthogonality for a single symbol. Its recursive query returned `None` on master without a product. **#16826** asks whether positive definiteness implies Hermitian symmetry.
- **#31291 H2 and H3** concern inheritance of properties by slices and powers. **#31791** concerns the handlers for empty zero and one matrices.
- **#30278** asks about `satask` and singularity of a rectangular symbol. **#21968** concerns inconsistent handler dispatch for explicit matrices. **#10265** concerns setting assumptions on matrix elements.
- **#7146** and **#28232** concern determining rank or rank conditions from entries. **#19547** concerns the semidefiniteness algorithm for explicit matrices.

I searched the cached SymPy and mpmath issue bodies and comments for predicate and handler names, full rank, positive definiteness, Gram matrices and related shape and assumptions terms. I screened the hits for matrix predicate queries. I did not search discussions or external links, run every example in the review issues, or treat pull requests as candidate issues.
