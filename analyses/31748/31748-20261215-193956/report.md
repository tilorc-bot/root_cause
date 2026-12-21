# Why a wide matrix gives a false positive for positive definiteness

All five failures come from the same inference. SymPy transfers positive
definiteness from the middle of a product to the whole product when the
outer factors are transposes of each other and have full rank. It never
establishes that the **right factor has independent columns**.

For real matrices, the quadratic form of `A.T*M*A` at `v` is
`(A*v).T*M*(A*v)`. Even with positive definite `M`, this vanishes on the
kernel of `A`. For an m × n matrix of rank min(m, n), the kernel has
dimension n − min(m, n). This is positive for wide matrices and zero for
square or tall ones. Independent symbolic dimensions allow both outcomes.

## Execution path

At commit `3de2294ddc`, the function `_` registered for
`PositiveDefinitePredicate(MatMul)` in
`sympy/assumptions/handlers/matrices.py`, lines 364–374, contains both product rules.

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

The rank query at line 372 is about `A.T`. The transpose handler in the
same file (352–354) correctly preserves rank.

```python
@FullRankPredicate.register_many(Inverse, Transpose, Adjoint, Conjugate)
def _(expr, assumptions):
    return _ask_recursive(Q.fullrank(expr.arg), assumptions)
```

Thus the given `Q.fullrank(A)` suffices to reach line 373 in either
orientation. For a 2 × 3 matrix this certifies rank 2. The error is using
that fact to discard both outer factors even though the product acts on
three-dimensional vectors.

## Experiments

I ran the unchanged `repro.py` against the clean checkout with
`sys.settrace` recording handler returns and recursive queries. In all five
failures the first factor's positive-definiteness query returned `False`,
so the outer product skipped line 369. The rank query returned `True` and
the outer handler returned `True` at line 373.

| Failing checks | What the inner query evaluated | Expected outer result |
| --- | --- | --- |
| `wide 2x3 congruence`, `wide 2x3 recursive congruence` | The one-factor `MatMul(M)` returned `True` at line 369 from the assumption on `M`. | `False` |
| `wide 2x3 Gram` | The empty product `MatMul()` produced `GenericIdentity`. The identity handler returned `True` at line 397. | `False` |
| `symbolically wide congruence` | `MatMul(P)` returned `True` even though the outer right factor has m + 1 columns and m rows. | `False` |
| `unknown shape ordering` | The same inner query returned `True` for independent m and n. | `None` |

The result went straight back through `ask` or `_ask_recursive`
(`sympy/assumptions/ask.py`, lines 544 and 661 respectively). I also ran
`test_positive_definite()` in `sympy/assumptions/tests/test_matrices.py`.
It passed, including the assertion of `True` for wide `Y` at lines 156–157.

To isolate the branch, I temporarily wrapped the handlers module's
`_ask_recursive` in memory, returning `None` only for calls from line 372.
All ten results changed from `True` to `None`, including the five passing
controls. This shows that the same inference accounts for both the valid
and invalid answers. Separately, for unknown dimensions, replacing only
the answer for `Q.positive_definite(S.T)` with `None` left the outer answer
`True`. The first factor's treatment of an unknown square shape did not
cause the false positive.

As an independent check, I used explicit matrices
`A = Matrix([[1, 0, 1], [0, 1, 1]])` and `M = Matrix([[2, 1], [1, 2]])`.
I obtained rank 2 for `A`, `M.is_positive_definite == True` and
`A*Matrix([-1, -1, 1]) == zeros(2, 1)`. Both `A.T*M*A` and `A.T*A` had
rank 2 and `.is_positive_definite` equal to `False`. Reversing the Gram
product gave `A*A.T == M`, which is positive definite.

I did not test complex entries, scalar prefactors, or arbitrary products
in the middle. I did not run the full SymPy suite or compare releases.

## Related issues

**#30900, E4-5, second example** reproduces the same failure. With
`Y` a 2 × 3 and `X` a 2 × 2 `MatrixSymbol`, I ran

```python
ask(Q.positive_definite(Y.T*X*Y), Q.positive_definite(X) & Q.fullrank(Y))
```

The trace showed `Q.fullrank(Y.T)` resolving through `Q.fullrank(Y)`,
then `MatMul(X)` and the outer product returning `True` at lines 369 and
373 respectively. Masking the line 372 query changed the answer to
`None`. Removing either assumption separately also gave `None`.

I excluded the following related reports and examples.

- **#30900, first example of E4-5 and E4-7.** I traced the product of two positive definite square symbols to line 369 and the full-rank product of 3 × 2 and 2 × 3 symbols to `FullRankPredicate(MatMul)` at line 329. Both still returned `True` with line 372 masked.
- **#8803.** I ran the Gram query with an invertible 2 × 2 symbol. It returned `True` through line 373. Invertibility excludes the kernel at issue here. The report concerned a missing inference.
- **#31275, V1.** The orthogonality query on a single square symbol returned `None` on master. It involves no product.
- **#31291.** The principal slice query with a parent assumed not positive definite returned `False` in the `MatrixSlice` handler at line 416. Its rank examples involve slices and powers.
- **#31791.** I reproduced `False` for positive definiteness of an empty `OneMatrix` and full rank of an empty `ZeroMatrix`. These use the special matrix handlers.
- **#16826.** The query asks about Hermitian symmetry of a single positive definite symbol. I obtained `False` with the reported 5 × 5 shape.
- **#18955 and #19547.** Both concern explicit matrix properties, respectively positive definiteness and semidefiniteness. I checked the reports only.

I searched SymPy and mpmath issue text including comments for variants
of “positive definite” and “full rank” and for 31748, then examined the
matrix assumption examples. I excluded pull requests from the matches
and did not search discussions, external links or reports expressed
solely in other terminology.
