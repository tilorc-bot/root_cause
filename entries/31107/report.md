SymPy accepts negative matrix indices as offsets from the end but uses them as ordinary coordinates when evaluating or storing an element. This accounts for 34 of the 35 failures on `3de2294ddc`. The remaining failure is division by zero during flat indexing.

## From a key to an entry

Paths in this section are relative to `sympy/matrices/expressions/`. In `matexpr.py`, `MatrixExpr.valid_index` (287–293) tests bounds. Its last two lines are

```python
                (i >= -self.rows) != False and (i < self.rows) != False) and
                (j >= -self.cols) != False and (j < self.cols) != False)
```

This accepts both `-1` and `2` for a dimension of three. It also accepts an undecided bound. In `MatrixExpr.__getitem__`, the two scalar access paths (304–306 and 317–321) pass the accepted pair unchanged.

```python
            i, j = _sympify(i), _sympify(j)
            if self.valid_index(i, j) != False:
                return self._entry(i, j)
```

```python
            key = _sympify(key)
            i = key // cols
            j = key % cols
            if self.valid_index(i, j) != False:
                return self._entry(i, j)
```

For positive width, a negative flat key gives a negative row and a nonnegative column. With Python call tracing I saw `Identity(3)[-1]` validate and pass `(-1, 2)`, and the rectangular function matrix `R[-4]` pass `(-2, 2)`. In contrast, `MatrixExpr.as_explicit` (363–365) builds its entries over `range(self.rows)` and `range(self.cols)`. A subsequent negative lookup indexes the finished dense matrix.

| Failing checks | What the receiving method does |
| --- | --- |
| Example 1 and symbolic shape, penultimate row of Identity | `special.py:176–182`, `Identity._entry`, starts with `eq = Eq(i, j)`. It returns zero immediately for unequal integers. Thus `(-1, 2)` and `(2, -1)` give 0. The reported `(-1, -1)` already gives 1 because the raw coordinates agree. None of these reaches the fallback delta. |
| Example 2 and bounds, lowest valid row and flat index | `funcmatrix.py:110–111`, `FunctionMatrix._entry`, executes `return self.lamda(i, j)`. For `R[-4]` this computes `-2 + 10*2 = 18` instead of 20. Both `R[-2, 0]` and `R[-6]` evaluate at `(-2, 0)`. |
| Example 3 | `slice.py:143–152`, `MatrixSlice._entry`, computes `A_row + i * row_step` and `A_col + j * col_step`. The starts are already correct. With starts 2 and 3, local `(-1, -1)` selects parent `(1, 2)`, or `(0, 1)` at stride two. I traced the latter pair into `MatrixSymbol._entry`. Both parent coordinates are valid, so no bounds check there detects the error. |
| Example 5 | `matmul.py:94–112`, `MatMul._entry`, sets `indices[0] = i` and `indices[-1] = j`. I traced `A[-1, _i_1]` and `B[_i_1, 0]` before summation. The dummy visits 0, 1 and 2 correctly. The outer row or column persists in all three terms. |
| BlockMatrix | `blockmatrix.py:520–540`, `BlockMatrix._entry`, tests `cmp = i < numrows` and `cmp = j < numcols`. Both succeed immediately. At `return self.blocks[row_block, col_block][i, j]` the traced block was `(0, 0)` and local key `(-1, -1)`, giving 4 from that block instead of 9 from the whole matrix. |
| PermutationMatrix | `permutation.py:84–86`, `PermutationMatrix._entry`, calls `return KroneckerDelta(perm.apply(i), j)`. I traced the exception to `Permutation.apply` in `sympy/combinatorics/permutations.py:1746–1748`, where `(i < 0) == True` rejects the row before any delta is formed. |

## Stored coordinates, substitution and differentiation

This covers example 4, the symbolic shape failures involving matrix symbols, and the factors in example 5. In `matexpr.py:676–677`, `MatrixSymbol._entry` executes `return MatrixElement(self, i, j)`. For a matrix symbol, `MatrixElement.__new__` (577–580) again validates and stores the supplied coordinates.

```python
            if not getattr(name, 'valid_index', lambda n, m: True)(n, m):
                raise IndexError('indices out of range')
        obj = Expr.__new__(cls, name, n, m)
```

I inspected `_hashable_content()` for the two entries of W. It returned `(W, -1, 0)` and `(W, 1, 0)`. These arguments drive equality and hashing (`sympy/core/basic.py:351–363,552–554`). The difference's `as_coefficients_dict()` had two distinct keys with coefficients 1 and −1. The same distinction persists for `-1` versus `n - 1`, and even `-n` versus 0.

Direct construction bypasses bracket indexing. In `W[i, 0].subs(i, -1)`, only the initial symbolic lookup uses brackets. I traced the substitution straight into the constructor via `Basic._subs` (`basic.py:1353`, `rv = self.func(*args)`). Substituting five rows in `X[-1, 0]` changed the parent shape to `(5, m)` but left `indices == (-1, 0)`. Calling `doit()` on either side repeats the lookup via `return args[0][args[1], args[2]]` (592). Substituting an explicit matrix instead returned 3 because the constructor delegates integer coordinates to `return name[n, m]` (569–571).

I traced both concrete and symbolic derivatives into `MatrixElement._eval_derivative` (618–620).

```python
        if M == v.args[0]:
            return KroneckerDelta(self.args[1], v.args[1], (0, m-1)) * \
                   KroneckerDelta(self.args[2], v.args[2], (0, n-1))
```

The row delta alone gives 0. In `sympy/functions/special/tensor_functions.py:171–176`, `KroneckerDelta.eval` returns zero when `(dinf - i > 0) == True`. The lower bound is 0 and the row is negative.

For positive integer `n`, whether `-2` is in range is undecided. I found that `X[-2, 0].subs(n, 3)` retained row −2, while substitution of 1 raised `IndexError` on reconstruction. Two operations lose the dimension even earlier. Both `X[-2, 0].diff(X[n-2, 0])` and `Identity(n)[-2, 0]` were already scalar zero before substitution. Using row `n-2` gave `X[1, 0]` at three rows, derivative 1 there, and identity entry 1 at two rows.

## Independent zero-width failure

Only `bounds: flat index with zero columns` takes this path. In `MatrixExpr.__getitem__` (313–320) the check `if not isinstance(cols, Integer):` lets integer zero through. The trace stopped at `i = key // cols` (318), inside `Integer.__floordiv__` (`sympy/core/numbers.py:2269`, `return Integer(self.p // other.p)`), before remainder or validation. Both −1 and 0 raised `ZeroDivisionError` on shape (2, 0). The pair `(-1, 0)` there and both flat keys on shape (0, 2) raised `IndexError`.

## Isolation experiments

I reran the unchanged 56 checks in separate processes. For these experiments only, I replayed an accepted negative coordinate as its position from the start when the dimension plus the coordinate was provably nonnegative. I varied where the replay occurred.

| Replay point | Failures | What remained |
| --- | ---: | --- |
| None | 35 | Baseline on the clean checkout |
| Immediately before the two calls to `_entry` in `__getitem__` | 6 | Direct construction, substitution of a negative row, three penultimate-row cases, zero width |
| Only on entry to `MatrixElement.__new__` for matrix symbols | 17 | Examples 1–3, block and permutation matrices, two lowest valid bounds, penultimate derivative and identity, zero width |
| Both | 3 | Penultimate derivative and identity, zero width |

The constructor alone accounts for the direct and substitution failures in example 4. It sees a concrete dimension after substitution in the penultimate element check. In the other two penultimate cases the zero has already been computed. All 21 baseline passes still passed in each run.

I also ran the identity and symbol lookups in detached worktrees at `b0d4186ab6` and its child `cd9c398102`. The latter expanded the accepted range. `Identity(3)[-1, 2]` and `Identity(3)[-1]` changed from `IndexError` to 0, and `W[-1, 0]` from `IndexError` to a raw element. Direct construction stored −1 and zero-width flat access divided by zero on both commits. All five main examples already behaved as on master at `d6b9c9ced7`, immediately before the slice changes in PR #31006.

I did not test every matrix subclass, unknown-sign index expressions in general, or the full SymPy suite. The experiments do not establish a preferred representation when a symbolic bound is undecidable.

## Related issues

**#30900, E1-2 and E3-11 are duplicates.** I ran E1-2 with its `i + j` lambda, a 10 by 10 parent, two-row W and 3 by 3 factors. The function gave −1 versus explicit 2, the identity 0 versus 1, the slice `Xs[1, 2]` versus `Xs[4, 5]`, the derivative 0 versus 1 and the product row −1 versus 2. For E3-11 I reconstructed the four blocks as in the script and used permutation `[1, 2, 0]` since the item abbreviates the inputs. I got 4 versus explicit 9 and `NotImplementedError` versus explicit 1. Each pair passed validation, and the equivalent nonnegative positions agreed with the explicit matrices. These are the same element lookups and failures, including the same incorrect block selection. The rest of the review is outside this identification.

I searched the offline SymPy issue titles, bodies and comments for matrix expression classes, negative index spellings and literals, flat indexing, empty shapes, division errors, `valid_index`, and references to #31107 and #30900. I excluded these nearby reports.

- #30999 and #18411 concern clipping and reversing slices. I got shape (9, 10) for `Xs[-10:-1:]` and rows and columns 3, 2, 1 for a 4 by 4 symbol sliced with `5:0:-1` on both axes. #2452 concerns truth testing a symbolic slice bound. Example 3 fails after construction of a correctly shaped slice.
- #14678 concerns a dense array column. I got `[2, 4]` through `sympy.tensor.array.dense_ndim_array`. #22321 requests indexing support for `ArrayElement`. #30902 item 13 concerns contraction axes, and item 28 concerns matrix derivative dispatch with nonnegative coordinates.
- #22676 concerns a newly invalid positive index. Replacing a 2 by 2 symbol by a 1 by 1 symbol in entry (1, 1) raised `IndexError`. #7421 concerns symbolic differentiation through a sum. Its example gave a sum with a delta on master. #10162 concerns eager evaluation of a product at flat index 0. I got the same sum as with an explicit `MatrixElement(...).doit()`.
- #20862 concerns unbounded iteration with symbolic height and width one. #15464 and #24007 discuss what single indexing means. #27064 reports division inside explicit matrix construction, where `Matrix([[], []])` now gave shape (2, 0). #6500 concerns a column slice on an explicit zero-row matrix.
- #2749 involved an empty factor list for an inverse, and #16278 nested block structure during explicit expansion. Both tracebacks involve indexing during expansion over nonnegative positions.
- #5983 concerns an out-of-range positive row in an explicit matrix slice, #9456 row deletion, #14958 the container returned by slicing, and #18637 flat versus row slicing of explicit matrices.
- #9922 concerns evaluating a matrix power after substitution, #12362 constant testing, and #22272 the attributes and free symbols of indexed expressions. #31791 concerns predicates on empty matrices. None depends on a negative element coordinate or flat division by a zero width.

I did not search mpmath, discussions or external links, inspect omitted pull requests, or rerun all historical reports. Text searches can miss reproductions expressed only in images or with unrelated terminology.
