`MatrixExpr.__getitem__` passes negative row and column indices to operations that expect zero-based coordinates. Direct `MatrixElement` construction also stores negative coordinates. These two paths account for 34 failures. The remaining failure is division by zero during flat indexing of a matrix with no columns.

## From a subscript to an entry

In `sympy/matrices/expressions/matexpr.py`, `MatrixExpr.valid_index` (287–293) tests the bounds, including the negative half of each range. The last two lines are

```python
(i >= -self.rows) != False and (i < self.rows) != False) and
(j >= -self.cols) != False and (j < self.cols) != False)
```

An undecidable comparison also passes. For a pair of scalar indices, `MatrixExpr.__getitem__` (304–306) then uses the original coordinates.

```python
i, j = _sympify(i), _sympify(j)
if self.valid_index(i, j) != False:
    return self._entry(i, j)
```

For a single integer, the same method checks that `cols` is an `Integer` (313), then executes lines 317–321.

```python
key = _sympify(key)
i = key // cols
j = key % cols
if self.valid_index(i, j) != False:
    return self._entry(i, j)
```

With positive width, the remainder is a valid column but the quotient of a negative key is still negative. I traced calls and returns with `sys.setprofile` on `3de2294ddc`. Both `Identity(3)[-1]` and `Identity(3)[-1, 2]` passed validation and called `Identity._entry(-1, 2)`. For the 2 by 4 function matrix, key `-5` reached `_entry(-2, 3)`, giving 28 instead of the 30 at (0, 3).

The following 14 failing checks use the coordinates before any symbolic element can interpret them. File names in the table are relative to `sympy/matrices/expressions/` and each method is `_entry`.

| Failing checks | What consumes the coordinate |
| --- | --- |
| All six failing Identity checks, including the symbolic cases | `special.py` 176–182 starts with `eq = Eq(i, j)`. It returns zero for unequal integers and one for equal integers. Thus the reported `[-1, -1]` actually passes. `Identity(n)[-2, 0]` is already zero before substituting 2 for n. |
| FunctionMatrix negative row and the four failing Rectangular checks | `funcmatrix.py` 111 calls `return self.lamda(i, j)`. The function evaluates at the negative inputs. |
| Slice last element | `slice.py` 143–152 normalizes the slice starts, then passes `A_row + i * row_step` and `A_col + j * col_step` to the parent. I traced (−1, −1) becoming (1, 2) with starts (2, 3) and unit steps. Both resulting parent indices are valid. |
| BlockMatrix bottom right | `blockmatrix.py` 520–540 tests `cmp = i < numrows` and `cmp = j < numcols`. Both succeed in the first block. The trace showed `row_block=0`, `col_block=0`, so `return self.blocks[row_block, col_block][i, j]` reads the last element of that block, 4. |
| PermutationMatrix last row | `permutation.py` 86 calls `return KroneckerDelta(perm.apply(i), j)`. The traceback ends at `Permutation.apply` in `sympy/combinatorics/permutations.py` 1746–1748, where `(i < 0) == True` triggers `NotImplementedError`. |

## Stored coordinates and derivatives

Another 18 failures start with subscripting and end in `MatrixSymbol._entry` (`matexpr.py` 676–677), which executes `return MatrixElement(self, i, j)`. These are the failing MatrixSymbol checks, Negative entry self derivative, Substitute positive entry, Transpose, MatMul, MatAdd, the failing Symbolic checks other than Identity and direct construction, Substitute row count and both size-three checks. Transpose swaps the coordinates (`transpose.py` 52), MatAdd passes them to each term (`matadd.py` 84), and MatMul sets `indices[0] = i` (`matmul.py` 96). I traced the product through the dummy summation index to all three terms. Each A factor retained row −1.

The two direct checks, Direct MatrixElement negative row and Symbolic direct MatrixElement, bypass subscripting entirely. Both paths reach `MatrixElement.__new__` in `matexpr.py` 577–579.

```python
    if not getattr(name, 'valid_index', lambda n, m: True)(n, m):
        raise IndexError('indices out of range')
obj = Expr.__new__(cls, name, n, m)
```

I inspected `_hashable_content()` for the two spellings of W's last row. It returned `(W, -1, 0)` and `(W, 1, 0)`. These tuples feed both hashing and equality (`sympy/core/basic.py`, `Basic.__hash__` 351 and `Basic.__eq__` 552–554). The elements compare unequal, fail to cancel and fail to match in substitution.

Substituting `n=5` in `X[-1, 0]` rebuilt the element with parent shape `(5, m)` and row −1. Similarly, the constructor accepted row −2 at size three and rejected it at size one. Substituting an entire dense matrix instead took the `return name[n, m]` branch (569–571), where explicit matrix indexing understood −1.

Even differentiation with respect to the **same** negative element gives zero. In `matexpr.py` 618–620, `MatrixElement._eval_derivative` uses bounded deltas for elements of one parent.

```python
if M == v.args[0]:
    return KroneckerDelta(self.args[1], v.args[1], (0, m-1)) * \
           KroneckerDelta(self.args[2], v.args[2], (0, n-1))
```

In `sympy/functions/special/tensor_functions.py`, `KroneckerDelta.eval` (171–184) tests `if (dinf - i > 0) == True:` and returns zero before testing equality. The trace showed the row delta returning zero for both (−1, 1) and (−1, −1) with bounds (0, 1), and the column delta returning one. Evaluating the unbounded delta at (−1, −1) gave one. The bounded delta at (1, 1) also gave one. The symbolic derivative for row −2 already returned zero before substitution.

## Isolating the paths

I reran the unchanged 58 checks in fresh processes with temporary wrappers, varying the coordinates at one stage per run. The baseline had 35 failures.

* At the calls from `MatrixExpr.__getitem__` to `_entry`, I supplied the dimension plus each known negative coordinate. All 32 original failures involving subscripting a nonempty matrix disappeared. The two direct constructor failures and Flat empty columns persisted.
* In a separate run I changed only validated negative coordinates entering `MatrixElement.__new__` for a `MatrixSymbol`. All 20 failures involving stored coordinates disappeared. The 14 cases in the table and Flat empty columns persisted.
* Both experiments also broke two passing controls. Replacing X by a concrete matrix left a symbolic `n - 1` index, and substituting `n=1` into the second-last row no longer raised. With n unknown, the probes treated −2 as in range. At n=1 the resulting expression n−2 became −1, which passed validation as a new negative index. Restricting the first probe to provably in-range offsets preserved the size-one exception but left all three failures involving −2 and symbolic n.

## Flat empty columns

Only this check fails before validation. Zero is an `Integer`, so line 318 of `MatrixExpr.__getitem__` evaluates `key // cols` with divisor zero. For keys −1 and 0 on shape (2, 0), the traceback ended in `Integer.__floordiv__` (`sympy/core/numbers.py` 2269), at `return Integer(self.p // other.p)`. Neither call reached `valid_index`. On shape (0, 2) both keys reached validation and raised `IndexError`. Pair indexing at (0, 0) on shape (2, 0) also raised `IndexError`.

## Related issues

**#30900, E1-2 and E3-11** share the negative-coordinate path. I ran E1-2's `Identity(3)[-1, 2]`, slice, W derivative and matrix product from the reproducer, plus its exact `FunctionMatrix(3, 3, Lambda((i, j), i+j))[-1, 0]`. The latter traced to `_entry(-1, 0)` and gave −1 versus explicit 2. For E3-11 I used the same identity, the reproducer's four blocks with row and column sizes (2, 1), and permutation [1, 2, 0]. Those gave 0, 4 and an exception versus explicit 1, 9 and 1. Each trace showed a valid negative coordinate reaching the same method as in #31107. E1-3 concerns slice shape and E1-9 loses a dimension during explicit conversion, so neither is included.

I also ran the full reproducer on `d6b9c9ced7`, the first parent of the merge of PR #31006. All 58 output lines matched master, including the slice failure.

I excluded the following candidates.

* **#30999 and #18411** concern clipping slice bounds and negative steps. On a 10 by 10 symbol, `M[-10:-1]` and `M[0:100]` had shapes (9, 10) and (10, 10). For #18411 the reversed slice `A[5:0:-1, 5:0:-1]` of a 4 by 4 symbol agreed with slicing the explicit matrix. These examples take the slice branches at lines 296–303. Here a later scalar access to an already valid slice fails.
* **#2452** fails comparing a symbolic slice coordinate with zero. **#17100** uses `[-1]` on the inverse of an explicit matrix of blocks. **#20862** reaches the flat indexing code through iteration with a symbolic row count and width one. None reports a negative scalar reaching `_entry` or a zero divisor.
* **#30902** concerns array derivative routing and conversion. Its negative axes belong to array contractions and diagonals. Its item 28 differentiates with respect to a nonnegative entry and leaves derivatives unevaluated.
* **#14678, #22321 and #24007** concern array indexing. I got `[2, 4]` for #14678's last column through `DenseNDimArray.__getitem__`. **mpmath #835** uses mpmath's own matrix class.
* **#5983, #6500 and #9456** concern explicit matrix bounds, empty slices and row deletion respectively. **#31791** concerns assumption handlers on empty matrices.

I searched the mirrored SymPy and mpmath issue titles, bodies and comments for matrix classes, negative subscripts, indexing terms, empty dimensions and the relevant method names or code fragments. I did not search discussions or exhaustively follow indirect calls from solvers and other algorithms. I sampled the subclasses in the reproducer and did not investigate user indices of unknown sign. I did not run the full SymPy suite or bisect the history to find the first affected commit.
