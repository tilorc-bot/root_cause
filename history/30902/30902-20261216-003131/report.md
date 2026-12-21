Several independent defects affect derivative dispatch, differentiation and conversion between matrices and arrays. In particular, Hadamard recognition loses axis orientation, while elementwise differentiation loses dependence on the variable inside the function. Both produce incorrect entries even for 2×2 matrices.

## Scope and method

I used SymPy `3de2294ddce790c550e4439ec7a61b4a0c094bfd`. The clean run had 108 failures in 221 checks. I repeated the run with traceback logging in a scratch copy of the driver, traced selected line events and local variables, and varied individual intermediate values or dispatch rules in separate Python processes. The groups below use the item numbers in `repro.py`. A heading covers all failing checks of that item unless it names a subset. A failed comparison can mean a representation difference, incomplete evaluation or an unimplemented operation. It need not mean a mathematically false answer.

Paths are relative to `sympy/`. The four files `array_expressions.py`, `arrayexpr_derivatives.py`, `from_matrix_to_array.py` and `from_array_to_matrix.py` are in `tensor/array/expressions/`. I identify each singledispatch implementation by its registered type. The relevant path in `matrices/expressions/matexpr.py`, `_matrix_derivative` (550–553), is

```python
array_expr = convert_matrix_to_array(expr)
diff_array_expr = array_derive(array_expr, x)
diff_matrix_expr = convert_array_to_matrix(diff_array_expr)
return diff_matrix_expr
```

I compared intermediate arrays and final results with scalar derivatives of explicit entries, with variable axes first. For matrix recognition I allowed singleton axes to disappear. The stage at which values first disagree is particularly informative here.

## Derivatives and evaluation

### Item 1 — opposite orientations become identical

The array stage gives the correct product and trace gradient. In `array_expressions.py`, `_EditArrayContraction.__init__` (1989–1992, 1999–2003) labels contractions with `indices[rel_pos] = i` and diagonals with `indices[rel_pos] = -1 - i`. In `from_array_to_matrix.py`, `identify_hadamard_products.check_transpose` (1001–1003, 1018) uses

```python
x = [i if i >= 0 else -1-i for i in x]
return x == sorted(x)
```

and the caller selects `i.element if check_transpose(i.indices) else Transpose(i.element)`. I recorded `D.T*C.T` with indices `[0, -1]` and `G` with `[-1, 0]`. Both tests see `[0, 0]`. The factors have opposite orientations but enter the product unchanged. Transposing the combined product leaves `G.T` in place of `G`. The rectangular case fails shape validation at the same call.

In the gradient I saw the same two lists on `B*X` and `C`, then on `A*X` and `C`. This explains both differentiation entry points and the off-diagonal check. With only `C[1,0]=1` nonzero and `A=B=I`, the trace is `X[0,1]**2`, yet the returned partial is zero. In a diagnostic run I assigned the negative labels distinct sort keys above 100. Both round trips succeeded and both gradient terms contained `C.T`. A symmetric weight masks the defect.

### Item 3 — only the derivative with respect to the dummy is taken

`from_matrix_to_array.py`, `convert_matrix_to_array` (86–92, 105–111), encodes a nonliteral power of a 1×1 matrix as `Lambda(b, b ** expr.exp)` and the Hadamard power here as `Lambda(d, d**exp)`. Both reach the `ArrayElementwiseApplyFunc` rule in `arrayexpr_derivatives.py` (227–239). The captured-coefficient example reaches the `ElementwiseApplyFunction` rule (211–224). The former computes

```python
fdiff = expr._get_function_fdiff()
subexpr = expr.expr
dsubexpr = array_derive(subexpr, x)
```

and takes diagonals of the tensor product of that derivative and `ArrayElementwiseApplyFunc(fdiff, subexpr)`. The latter likewise uses `dexpr = array_derive(expr.expr, x)`. Both helpers use `fdiff = function.diff(d)` (`array_expressions.py` 1190–1201 and `matrices/expressions/applyfunc.py` 117–128). This accounts for the variation through the input to the function alone.

I printed the converted functions, their partial derivatives and explicit entries **before** conversion back. For both powers I got `d**Trace(X)*Trace(X)/d`. Varying a diagonal entry while holding the off-diagonal base fixed produced zero instead of `base**Trace(X)*log(base)`. For the captured coefficient I got `2*d*X[0,0]`. The (0,0) output differentiates as twice the square instead of three times, and the (1,1) output loses the entire partial `X[1,1]**2`. An independent coefficient, fixed exponent and shifted exponential all passed. The old argument-loss problem in item 2 is distinguishable by these controls.

### Item 4 — fractional sum and two downstream failures

In `arrayexpr_derivatives.py`, `array_derive(MatPow)` (255–275), the half exponent has zero derivative. It passes the dependence test, bypasses `if exponent.is_Integer and exponent < 0:` and reaches `return ArraySum(pd,(d, 0, exponent-1))`. The finite product rule counts positions in a product of an integer number of factors. The upper limit here is −1/2. In contrast, specializing the symbolic positive integer result to 2 agreed with the entrywise calculation.

* **explicit** — `ArraySum.as_explicit` in `array_expressions.py` (223–224) requires `i[1].is_Integer and i[2].is_Integer`. It reports “symbolic limits” even for this concrete rational.
* **doit** — `ArraySum.doit` (201, 216) uses the same integer test and falls through to `done = super().doit(**hints)`. In `concrete/summations.py`, `eval_sum` (1088–1089), `if a.is_comparable and b.is_comparable and a > b:` leads to `return eval_sum(f, (i, b + S.One, a - S.One))`. I traced alternating bounds (0, −1/2) and (1/2, −1) until recursion failed. Even `Sum(i, (i, 0, -S.Half)).doit()` reproduced this loop.

### Items 5 and 30 — three dispatch decisions and loss of partial progress

* **5, linear second derivative shape** — `tensor/array/array_derivatives.py`, `ArrayDerivative._dispatch_eval_derivative_n_times` (95–99, 136), recurses with `return cls._dispatch_eval_derivative_n_times(result, v, count - 1)`. I saw a rank-four `PermuteDims` in the second call. It inherits `is_scalar = True` from `core/expr.py` (123) through `class _ArrayExpr(Expr)` in `array_expressions.py` (43). The `if expr.is_scalar:` branch calls `_call_derive_scalar_by_matexpr` (55–59). The intermediate contains A but no X, so `return ZeroMatrix(*v.shape)` gives two axes instead of six.
* **5, scalar then matrix shape** — `core/function.py`, `Derivative.__new__` (1465–1480), stops at `elif isinstance(v, Symbol) and v not in free:`. I observed `v=s` and both variables still pending at `return cls._get_zero_with_shape_like(expr)`. The array subclass (42–46) returns `ZeroMatrix(*expr.shape)`, discarding the axes of the later X. Reversing the variables encounters the matrix branch first and preserves four axes.
* **5, successive X then A or scalar** — a fresh call enters a different gate in `Derivative.__new__` (1494–1501), `if not evaluate or not hasattr(expr, '_eval_derivative'):`. I confirmed that the rank-four intermediate lacks the method and traced the return of `Expr.__new__(cls, expr, *variable_count)`. The joint X,A request evaluates, and direct `array_derive` of the first result by A gives the correct entries. These two failures measure incomplete evaluation.
* **30, joint and successive agree** — I called the array dispatcher directly on `Trace(A*X)`. Count one returned `A.T`, count two returned `None`. The second step enters `_call_derive_default` (78–82), where `if expr.has(v):` is false and the method returns `None`. The whole counted request therefore fails to evaluate. In `Derivative.__new__` (1533–1566), `unhandled = variable_count[i:]` keeps the original pair (X, 2). Separate calls already committed the first result and leave `Derivative(A.T, X)`. Both formal objects have the correct shape and represent zero. The discrepancy is structural.

### Item 6 and item 11 trace commutativity — a rank-zero contraction inside Add

In `from_matrix_to_array.py`, `convert_matrix_to_array` (54–72), a trace becomes a contraction. With a constant, `array_expressions.py`, `_array_add` (2314–2317), takes the branch

```python
if any(_is_plain_scalar(i) for i in args) and all(get_ndim(i) == 0 for i in args):
    return Add.fromiter(args)
```

The contraction has shape () and inherited unknown commutativity. In `core/add.py`, `Add.flatten` (392), `noncommutative = noncommutative or not s.is_commutative` puts the sum in the noncommutative part. I observed both 3 and the negative trace contraction there. The resulting base is an ordinary Add with `is_commutative=False`. Conversion returns `cast('Expr', base)**expr.exp`. The Pow rule in `arrayexpr_derivatives.py` (66) delegates to `core/power.py`, `Pow._eval_derivative` (1222–1223), which says `if not self.base.is_commutative: return None`.

All four converted powers returned `None` from `array_derive`. The corresponding unconverted expressions gave the four expected gradients. The unshifted square takes the rank-zero tensor product branch instead. For **square times matrix**, the tensor product rule (104–111) only skips `if darg == 0:`. It passes the returned `None` into `_array_tensor_product(*args_prev, darg, *args_succ)`. The traceback ends in strict sympification of that argument at `ArrayTensorProduct.__new__` (323).

### Item 8 — determinant differentiation assumes an inverse exists

`arrayexpr_derivatives.py`, `array_derive(Determinant)` (153–159), starts with

```python
arg_inverse = arg.inv()
darg = array_derive(arg, x)
```

It contracts `_array_tensor_product(expr, arg_inverse, darg)`. This uses the inverse form of Jacobi's formula. For the constant singular 2×2 matrix the inversion fails before its derivative is computed. For the two Gram matrices symbolic inversion succeeds initially. I saw the inverse in both results, then `NonInvertibleMatrixError` on substituting a full-row-rank 2×3 matrix and on making the vector result explicit. The ranks are at most two and one respectively in dimension three, so these determinants are identically zero and the inverse is nowhere defined. The ordinary square and diagonal determinant controls passed.

### Items 16 and 27 — unsupported arguments take different paths

The calls at `matexpr.py` 550–553 propagate exceptions. I recorded the following endpoints in `arrayexpr_derivatives.py` for the eight item 16 failures.

| Checks | Dispatch and observation |
|---|---|
| undefined function, exponential | `array_derive(Function)` (79–81) raises on `if get_shape(arg) != ():`. The argument is the whole 2×2 X. |
| trace exponent, entry exponent | `array_derive(MatPow)` (255–257) tests `if not isinstance(dexponent, ZeroArray) or (dexponent == 0) == True:`. I got a contraction and a matrix unit respectively. These exponents really vary. |
| finite sum, integral, maximum | `array_derive(Expr)` (35–46) sees `if expr.free_symbols & x.free_symbols:`, handles matrix elements specially, then reaches `raise NotImplementedError("algorithm not implemented for this case")`. Evaluating the finite sum through `Derivative(...).doit()` gives the identity. |
| piecewise | The function rule recurses at `darg = array_derive(arg, x)` (82). Its first `ExprCondPair` reaches the generic `raise NotImplementedError(f"not implemented for type {type(expr)}")` (30). |

For **27, independent rank three variable**, the matrix elementwise rule asserts `assert get_ndim(x) == 2` (214) before testing dependence. The independent trace via the array API returned a shaped zero. For **square of array entry**, the Pow delegation above calls `dbase = self.base.diff(s)` in `core/power.py` (1224). I checked `u._diff_wrt` is false, so `Derivative.__new__` in `core/function.py` (1413–1417) rejects u at `if not v._diff_wrt:`. For **sine of array entry**, line 82 instead recurses into the Expr rule. `u[0]` is an ArrayElement and misses `if isinstance(expr, MatrixElement):`. Calling `array_derive(u[0], u)` directly reproduced line 46, while `array_derive(u, u)` gave the identity. These are distinct limits on support for ArraySymbol.

### Item 17 — three representations of zero

In `arrayexpr_derivatives.py` (50–66) the Add rule uses `return _array_add(*[array_derive(arg, x) for arg in expr.args])`. The Mul rule starts `return ArrayAdd.fromiter([` and constructs a product-rule term for every factor. I measured these exponent derivatives by X.

| Exponent | Result type | Effect of calling doit on the result |
|---|---|---|
| `2*k`, `-k` | ArrayAdd of two ZeroArrays | ZeroArray |
| `k**2` | ZeroMatrix from the scalar Pow rule | ZeroMatrix |
| `k+1` | ZeroArray | ZeroArray |

This explains **canonical independent product** and the three **power** failures. The MatPow type test quoted under item 16 rejects both of the first two representations. The independent product itself has the correct explicit entries.

For **coefficient times trace times X**, **scaled trace** and **scaled square**, the unevaluated sum of zeros survives into a tensor product. In `from_array_to_matrix.py`, `_array2matrix(ArrayContraction)` (295–297), I traced

```python
newexpr = _array_contraction(_array2matrix(subexpr), *contraction_indices)
contraction_indices = newexpr.contraction_indices
```

For the scaled trace the input product contained X and the sum of zeros. After converting its factors the contraction collapsed to `ZeroArray(3,3)`, which has no contraction indices. In an isolated process I evaluated just the Mul rule's result with `.doit()`. All three exceptions disappeared, the trace gave `2*k*I`, and the powers `2*k` and `-k` produced sums. The `k**2` exception remained, separating the ZeroMatrix case.

### Follow-up — sine of a matrix square repeatedly renames a bound variable

`convert_matrix_to_array(X**2)` expands the product, but I observed that conversion of the enclosing elementwise sine keeps `X**2` inside it. The matrix elementwise derivative therefore calls the MatPow rule directly. Its finite ArraySum becomes the operand of an ArrayDiagonal. In `from_array_to_matrix.py`, `_array2matrix(ArraySum)` (253–265) only takes the concrete expansion branch for `isinstance(new_function, MatrixExpr)`. This summand is an array. The diagonal handler (318–324) repeatedly runs

```python
if expr == pexpr:
    return expr
return _array2matrix(pexpr)
```

The tensor product rebuilt during recognition lifts the sum in `array_expressions.py`, `ArrayTensorProduct._canonicalize` (420–432), using `replacements = {j: Dummy(str(j)) for j, jlow, jupp in array_sum.limits}`. I stopped a trace after five visits to the equality test. After the initial contraction conversion, successive pairs passed `dummy_eq` but failed `==`, with a fresh sum index and one more underscore each time. The unrestricted run recursed to the limit. The plain elementwise sine has no embedded sum and passed.

## Matrix and array conversion

### Items 9 and 18 — trace recognition consumes array operands

In `from_array_to_matrix.py`, `_array2matrix(ArrayContraction)` (271–297), `expr = identify_hadamard_products(expr)` precedes `_array2matrix(subexpr)`. In `identify_hadamard_products` (1006–1030) the trace branch uses `first_element = v[0].element`, `hp = hadamard_product(*elems)` and `hp = Trace(first_element*hp.T)._normalize()`. All the labels in the failing plain trace are nonnegative. The collision in item 1 is absent.

* **9, three round trips and three printing failures.** I saw `first_element=ArrayAdd(A, B)` and `hp=C.T`. The reconstructed MatMul contains an array as a coefficient. In `matrices/expressions/matmul.py`, `as_coeff_matrices` (126–131) uses `scalars = [x for x in self.args if not x.is_Matrix]`, and `_eval_trace` (205–209) uses `return factor * trace(mmul.doit())`. This pulls the sum outside the trace. Printing takes a different path through `_print_MatMul`, precedence and sign extraction. Negating and evaluating the product reaches `if coeff.is_commutative is False:` and raises the noncommutative-scalar error. I reproduced both paths with the sum on either side and with the exponential.
* **18.** For the Hadamard trace I recorded `elems=[ArrayAdd(A,B), C]`. That mixture fails the matrix-operand check in `matrices/expressions/hadamard.py`, `HadamardProduct.__new__` (77), as does the trace derivative. For the rectangular trace the unconverted 2×3 sum acts as a coefficient of R. The product thus retains shape (3,2) and `Trace.__new__` rejects it.

In a diagnostic run I passed the inner sums and elementwise applications through the existing matrix converter before calling the same recognizer. I obtained `Trace((A+B)*C)`, a trace with the applied exponential inside, `Trace((U+R.T)*R)`, a trace of a Hadamard product and the gradient `HadamardProduct(A+B,C.T)`. This separated the operand-type error from the orientation error.

### Item 10 — sorting changes the order of free axes

In `array_expressions.py`, `ArrayContraction.sort_args_by_name` (1756–1767), `reordering_map = {i: pos_sorted.index(i) for i, arg in enumerate(args)}` remaps the contracted slots. The method ends with `return _array_contraction(c_tp, *new_contr_indices)`. There is no corresponding record of the original order of free slots.

I traced the input order A,D,C,B and the sorted order A,B,C,D. C's row originally precedes B's column. After sorting, B's column is first. Canonicalization gives A,D,B,C, still in the reversed free order. The explicit off-diagonal entries are exchanged, the rectangular variant changes (3,2) to (2,3), and sorting A*B preserves its value.

### Items 12 and 19 — the wrong neighbor in singleton removal

In `from_array_to_matrix.py`, `_remove_trivial_dims(ArrayTensorProduct)` (445–476), `elif 1 in get_shape(newargs[-1]):` permits a 1×1 factor to multiply an arbitrary preceding array. The two branches assign `newargs[-1] = newargs[-1]*arg` or `newargs[-1] = arg*newargs[-1]`.

* **12, rank three neighbor.** I traced `newargs=[T3]` at the first multiplication. The resulting MatMul treats T3 as a coefficient and reports the 1×1 factor's shape.
* **12, factor order and unequal entries.** The applied 1×1 identity becomes a scalar. Immediately before rebuilding I saw `[X1, T, exp(I[0,0])*S123]`. In `_a2m_tensor_product` (862–897), that ordinary Mul falls into `scalars.append(arg)`. The scalar is moved to the front and the tensor constructor splits its array factor back out. I observed `[exp(I[0,0]), S123, X1, T]` before Kronecker broadcasting. Even with identical nontrivial shapes (2,3) the tested entry contained `S123[0,0,0]*U[1,2]` instead of `S123[0,1,2]*U[0,0]`.
* **19, sine of diagonal product.** Here the nonmatrix branch appends an intervening Reshape and executes `continue` (449–452). The pending vector is still at position 0. At position 2 the `elif pending == k:` branch (501–514) uses `prev = newargs[-1]`, then `newargs[-1] = prev*arg`. I saw `prev_i=0` but `prev` was the rank-four Reshape at position 1. It multiplied that by `w.T` and recorded axes 1 and 7 as removed. The contraction then reported removals [1,5], although its new shape was still rank six, (3,1,3,1,1,3). In `_remove_trivial_dims(ArrayDiagonal)` (617–631), `tuple(j - shifts[j] for j in i)` changed (0,4) to (0,3), pairing dimensions 3 and 1. The other group became empty and was filtered out. The incompatible surviving pair explains the exception. The derivative before recognition passed the scalar check.

### Item 20 — five different converter failures

All five inputs are explicit in the item 20 loop. The following are the first inconsistent states I found in `from_array_to_matrix.py` and its callees.

1. **One by one and vector.** `_find_trivial_kronecker_products_broadcast` (218–225) checks both operand types for a trailing 1×1 factor. In the other direction it uses `elif 1 not in shape and len(newargs) > 0 and get_shape(newargs[-1]) == (1, 1):` followed by `KroneckerProduct(newargs[-1], arg)`. The rank-one ArraySymbol reaches Kronecker product validation as a nonmatrix. The same leading X1 with a MatrixSymbol succeeds.
2. **Diagonal of singleton pair.** In `_array_diag2contr_diagmatrix` (753–775, 791–817) both endpoints refer to factor 0. The routine appends `((pos2_outer, pos2_inner), (len(args)-1, pos1_inner))` to the contractions and sets `args[pos1_outer] = OneArray(arg1.shape[pos1_in2])`. The old second endpoint now refers past the only axis of that replacement. I recorded factors `[OneArray(1), v, X1]` and contraction (1,3), which joins v's dimension 3 to X1's dimension 1.
3. **Contract after sine.** `identify_removable_identity_matrices` (1040) constructs `_EditArrayContraction(expr)`. In `array_expressions.py`, `ArrayElementwiseApplyFunc.__new__` (1175) stores `obj._sub_ndim_list = _get_sub_ndim_list(element)`. The editor (1954, 1983–1992) builds its mapping from that list, but uses `args = [expr]` for a nontensor-product wrapper. I saw axis 2 map to (1,0) with only one argument. Thus `args_with_ind[arg_pos].indices[rel_pos] = i` fails. Direct explicit evaluation produced the sum of sines as expected.
4. **Sum with contracted matrix and convert sum twice.** `_array2matrix(ArrayContraction)` (283–294) uses `ret2 = ret2*OneMatrix(shape[1], 1)`. I saw a (3,1) column and a (3,) array at `_array2matrix(ArrayAdd)` (386–387), which calls `return _a2m_add(*addends)`. The original summands both had rank one. `ArrayAdd.__new__` rejects the new ranks.
5. **Permuted rank three factor and convert permutation twice.** `_array2matrix(PermuteDims)` (334–353) accepts increasing positions or `elif len(pos) == 2:`, otherwise `raise NotImplementedError()`. The first factor's positions [1,0,2] meet neither condition.

I isolated the two repeat failures by starting with an extra contracted Identity(1) in the sum and a permutation inside the first tensor factor respectively. Each first call preserved entries and produced the failing input of the next call. Only the second call raised.

### Item 21 — a rank-four derivative classified as a vector

In `array_expressions.py`, `ArrayContraction.split_multiple_contractions` (1449–1491), `other_arg_pos = 1-rel_ind` assumes two axes. The classification starting with `if ((1 not in mat.shape) or` sends the derivative of the Kronecker factor to the vector list. I recorded a Reshape of shape (1,1,2,2) contracted on local axis 3 between two 2×3 factors. The supposed other axis is −2. The middle factor reaches `v.element = diagonalize_vector(v.element)`. In `matrices/expressions/diagonal.py`, `diagonalize_vector` (347) invokes `DiagMatrix(vector).doit()`, which reads `if vector.is_ZeroMatrix:` (331). Reshape lacks that attribute. On this checkout that fails before the assertion mentioned in the issue. The array-stage derivative has the correct explicit entries.

### Item 22 — the offset includes already contracted axes

`from_matrix_to_array.py`, `convert_matrix_to_array` (44–45), constructs a tensor product of the converted matrix factors. In `array_expressions.py`, `ArrayTensorProduct._canonicalize` (477–481) removes the outer diagonals and computes offsets using

```python
ndims2 = [_get_sub_ndim(arg) if isinstance(arg, ArrayDiagonal) else get_ndim(arg) for arg in args]
```

`_get_sub_ndim` (2247–2248) returns `sum(_get_sub_ndim_list(expr))`. I observed [6,4] for the two operands. The first diagonal encloses a contraction of A, X and B with two axes already consumed. It contributes four visible axes. The rebuilt operand has rank eight, but the second pair of groups is (6,8), (7,9). Both the direct conversion and the trace derivative reach the same validation error at line 1044 before differentiation. Two simple Hadamard products with no inner contraction passed.

## Array operations, representation and tests

### Items 11, 26 and 33 — shape, summation and printing

The **positive rank scalar flag** and **trace commutativity** comparisons in item 11 are covered under items 5 and 6. The remaining checks separate as follows.

* **11, plain sum in tensor product, plain multiple under sine, multiple in summand.** I checked the resolved methods on ArraySymbol. They are `Expr.__add__` and `Expr.__rmul__` in `core/expr.py` (270–271, 295–296), returning `Add(self, other)` and `Mul(other, self)`. Neither result has shape. In `array_expressions.py`, `get_shape` (2283–2286) falls back to `return ()`. I measured () for both expressions. `ArrayTensorProduct.__new__` (347–352) concatenates these shapes, losing three axes. `ArrayElementwiseApplyFunc.shape` (1188) returns `get_shape(self.expr)`. `ArraySum.shape` (247) reads `self.function.shape` directly and raises. An explicit ArrayAdd retained all five product axes.
* **11, symbolic bounds.** The `ArraySum.doit` delegation at line 216 reaches `concrete/summations.py`, `eval_sum` (1084–1085). For an index-independent term it returns `f*(b - a + 1)`. I got a shapeless Mul `(n + 1)*A2`. Integer bounds 0 to 2 select the array-specific path and retain (2,2).
* **26, sum of matrix powers.** The same delegation for an index-dependent term took a different route. I traced `M**i` at `eval_sum_symbolic` in `concrete/summations.py` (1300), through `gosper_sum`, `gosper_term` and `gosper_normal` in `concrete/gosper.py` to `polys/polyutils.py`, `_parallel_dict_from_expr` (388), which raises `PolynomialError('non-commutative expressions are not supported')`. Finite bounds 0 to 2 evaluated to `I + M + M**2`.
* **33, zero multiple and zeroth power canonical form.** `ArraySum.doit` (199–215) evaluates `self.function.doit(**hints)` before `terms.append(function.subs(dict(zip([i[0] for i in limits], values))))`. For the one-term range, `reduce(operator.add, terms)` or `_array_add(*terms)` returns the substituted term itself. I observed `M**0` and `ArrayTensorProduct(0, M)`, then I and ZeroArray after a second evaluation. These are differences in evaluation depth.
* **11, array sum printer.** `class ArraySum(Sum, _ArrayExpr)` (189) inherits the Sum printing path. Method lookup in `printing/printer.py`, `Printer._print` (341–347), reaches `printing/str.py`, `_print_Sum` (954), which hardcodes `return 'Sum(%s, %s)' % (self._print(expr.function), L)`. I verified that the object still has class ArraySum while the text starts with Sum.

### Items 13 and 25 — axis checks and reconstruction

In `array_expressions.py`, `ArrayContraction._validate` (1344–1352) checks `len({shape[j] for j in i if shape[j] != -1}) != 1` per group. It indexes before validating bounds and has no test for reuse. `ArrayDiagonal._validate` (1042–1050) checks `if any(j >= len(shape) for j in i):` and `if len(set(i)) != len(i):` within a group. Neither excludes negative numbers or tracks axes across groups.

For **13**, −1 indexes the last dimension in those checks, but free-axis selection at lines 1275 and 1143 uses `enumerate(shape)` and `not any(i in j for j in ...)` with nonnegative positions. I got a vector for the supposed trace and a rank-two diagonal instead of a vector. The explicit routines also leave a spurious free axis. A repeated contraction axis and overlapping pairs survive construction, then explicit evaluation raises “dimension specified more than once” in `tensor/array/arrayop.py`, `_util_contraction_diagonal`, at `if d in taken_dims:`. Out-of-range contraction raises IndexError at the shape lookup. The corresponding diagonal bounds check and duplicate within one diagonal work.

For **25**, `ArrayDiagonal.__new__` (972, 979) passes `**kwargs` to validation but constructs `obj = Basic.__new__(cls, expr, *diagonal_indices)`. The validator requires `not kwargs.get("allow_trivial_diags", False) and len(i) <= 1` to be false. I saw only `(A3, (0,), (1, 2))` in the arguments. Reconstructing with the extra keyword succeeded. Plain reconstruction and the rebuilds in `Basic._subs` and `Basic._xreplace` all reached the same ValueError. The original diagonal evaluated correctly.

### Items 23, 24 and 26 — shape interfaces and permutations

* **23.** In `array_expressions.py`, `Reshape.doit` (1867–1868) groups matrices and arrays under `return expr.reshape(*self.shape)`. The substituted matrix gets one argument, while `MatrixBase.reshape` takes rows and columns. `.as_explicit()` on that same expression converted the matrix to Array and produced [1,2,3,4]. For the trace, `Reshape.as_explicit` (1872–1880) instead gets an Add, the sum of the two diagonal entries, at `return ee.reshape(*self.shape)`. A plain scalar fails still earlier at `Mul.fromiter(expr.shape)` in `Reshape.__new__` (1847). Neither scalar has a reshape method or shape attribute.
* **24.** In `tensor/array/arrayop.py`, `tensorcontraction`, `tensordiagonal` and `permutedims` (184, 266, 424) dispatch symbolically on `isinstance(array, (_ArrayExpr, MatrixSymbol))` or the equivalent test on expr. MatMul and Identity miss it. `_arrayfy` (16–23) leaves them unchanged and `_util_contraction_diagonal` (108) accesses `ndim = array.ndim`. The permutation path constructs `ImmutableDenseNDimArray(expr)` (428) instead. I measured rank zero for `Array(M*N)`, explaining `if perm.size != expr.ndim:` at 434. Contraction of M alone and tensor product with a MatrixSymbol both passed.
* **26, nest with fixed last axis.** In `array_expressions.py`, `PermuteDims._nest_permutation` (899–903), `cycles = permutation.cyclic_form` omits fixed points. After translating to inner axes, `newpermutation = Permutation(newcycles)` infers size from the largest moved axis. I recorded (0 1) becoming (0 3), hence size four for a rank-six inner product. `PermuteDims.__new__` rejects that size.

### Item 32 — leaf conversion bypasses matrix indexing

In `from_array_to_indexed.py`, `_ConvertArrayToIndexed.do_convert` (88–90), only an `_ArrayExpr` gets `return expr.__getitem__(tuple(indices))`. Other leaves reach `_get_array_element_or_slice` in `array_expressions.py` (2320–2321), which unconditionally executes `return ArrayElement(expr, indices)`. With no indices I got arguments `(1/2, ())`. For A the printed entries coincide but the classes are ArrayElement and MatrixElement. Identity never runs its delta-producing indexer, so even after substituting (0,1) and evaluating I got `I[0,1]` where direct indexing gave 0. The ArraySymbol control uses the first branch and passed.

### Item 33 — traversal and slicing

`_ArrayExpr` in `array_expressions.py` (45) declares `is_Atom = True` even for a tensor product with children. In `core/expr.py`, `Expr._expand_hint` (3667) requires `if deep and expr.args and not expr.is_Atom:`. Both `opt_cse._find_opts` and `tree_cse._find_repeated` in `simplify/cse_main.py` (613, 744) stop at `expr.is_Atom`. Temporarily changing that flag in memory and clearing caches resulted in the expanded quadratic and a CSE replacement for `s+x` where there had been none. The operation count already returned two.

For **array slice shape**, `_ArrayExpr.__getitem__` (76) calls `ArrayElement._check_shape(self, item)` before retrieval. Line 138 evaluates `(i >= s) == True` on a Python slice and an Integer. I reproduced the TypeError there, while the explicit array yielded shape (2,). The retrieval helper quoted for item 32 also only constructs individual elements.

### Items 34 and 35 — printing and verification

**34.** In `printing/repr.py`, `ReprPrinter.emptyPrinter` (41–45) emits `return expr.__class__.__name__ + '(%s)' % ', '.join(l)`. For the derivative that class is ArrayDerivative. `MatrixSymbol.__new__` in `matrices/expressions/matexpr.py` (664) uses `name = Str(name)`, and `_print_Str` (221) emits `"%s(%s)" % (s.__class__.__name__, self._print(s.name))`. Neither constructor name is in the public star-import namespace. I retried evaluation with just ArrayDerivative supplied. The next missing name was Str. Supplying both made both round trips equal to their originals. The scalar derivative already worked.

**35.** In `matrices/expressions/tests/test_derivatives.py`, `_check_derivative_with_explicit_matrix` (52–64), the unconditional `return` at line 54 precedes `assert expr.diff(x).reshape(*diffexpr.shape).tomatrix() == diffexpr`. I passed a deliberately false zero Jacobian for a matrix times an elementwise exponential. It was accepted. Running the explicit differentiation separately produced `diag(exp(x))*A.T`. The actual gradients in the commented transpose and nested-log examples agreed with entrywise differentiation. This failure concerns the test helper.

## Related issues

I searched SymPy issue titles, bodies and comments in the tracker copy for the converter and array class names, derivative dispatch functions, calls such as `.diff(X)`, Hadamard and trace examples, the summation reversal, shape and noncommutativity errors, the test helper and srepr constructor names. I also checked references from #30900 and #30902. I used the actual operation and observed failure path to distinguish matches from other failures in the same subsystem. The duplicate labels below apply only to the indicated parts.

### Duplicates

* **#30900** overlaps in several independently reproducible examples. E4-14 gives the singular wide Gram inverse of item 8. For E4-18, `X*X` evaluates to `X**2` and the sine derivative has the repeated dummy renaming above. E4-19's finite Sum and exp reach the two item 16 dispatch errors. E4-30's `Trace(X).diff(X,2)` stays entirely formal, whereas separate calls give `Derivative(I,X)` through the same independent-matrix branch as item 30. I also reproduced its **rechecks** of the shifted trace square (unevaluated, item 6) and `S(srepr(A)) == A` for a MatrixSymbol (false, item 34).

  Three overlaps are historical controls. I ran them on the report's `6134f599e1` checkout. For E3-5 the derivative of the shifted exponential on `x*M` contained the unshifted exponential. Both old `_get_function_fdiff` methods used `if isinstance(fdiff, Function):` then `fdiff = type(fdiff)`. The determinant and inverse of Hadamard products in E4-19 both reached `arrayexpr_derivatives.py` 313–315, where the HadamardProduct registration executed `raise NotImplementedError()`. E4-21's explicit DiagonalMatrix failed in `diagonal_length` at `if r.is_Integer and c.is_Integer:` on Python integer dimensions. These are exactly the earlier item 2, item 15 and corrected item 8 examples. They now pass on master. I have not included the unrelated block and slice examples from E4-19.
* **#28799, input 5.** With a 3×3 MatrixSymbol, `Function("L")(X).diff(X)` raised the same NotImplementedError at the nonscalar Function guard as item 16 on master and on `6134f599e1`. This duplicates the applied-function report. The unapplied class in input 4 is a different object. The exception site has moved over time. A January 2026 snapshot (`4f3e824d49`) raised during matrix conversion.
* **#26288 and #28617.** These duplicate the independent matrix differentiation complaint in item 30. With matching symbolic column dimensions I got `Derivative(V,W)` but `(V+W).diff(W) == I` for #26288. With a 3×1 v and independent 3×3 X I got formal derivatives for both `v.T*v` and its square root in #28617. I traced the former to the same `_call_derive_default` return of None as the second step of the counted derivative. The catalogue checks accept correctly shaped formal independent derivatives. The joint-versus-successive comparison exposes the additional loss of progress.
* **#30844, MatrixSymbol in the srepr list.** I ran the same public-namespace evaluation of `srepr(MatrixSymbol("X",2,2))`. The missing name was Str, exactly as in item 34. The printer's own test environment explicitly supplies it in `printing/tests/test_repr.py` (33).

### Shared causes with different scope

* **#19592.** I differentiated an array of two functions of x,t by an independent array of two symbols and got [0,0] instead of a 2×2 zero array. I traced both this call and item 5's `X.diff(s,X)` to `core/function.py` 1480 with the variables still pending. Both construct a zero from the expression shape alone. The other issue enters via disjoint array symbols and the NDimArray zero constructor. Here an absent scalar ends a mixed derivative before a matrix variable. The rank-four intermediate case in item 5 takes yet another path.
* **#26818.** A (3,) plus a (3,3) ArraySymbol produced an ordinary Add, as did the same-shape rank-three pair in item 11. I checked that the resolved addition method was `Expr.__add__`. It never applies ArrayAdd's shape validation. The other report exposes acceptance of mismatched inputs, while this report loses the shape of a valid sum in a later operation. I did not include the explicit-array TypeError or addition of indexed scalar entries.
* **#8467.** I repeated the mutable explicit 2×2 example with its first entry replaced by 6. `S(srepr(B)) == B` was false. I traced MatrixElement to the same generic class-name emission as ArrayDerivative. The current expression also contains the very same Str leaves as item 34. Supplying MatrixElement alone to `sympify` still gave inequality, while supplying both MatrixElement and Str restored equality. This is broader than a single missing name and the parser creates undefined functions where eval raises. The original 2014 text predates the Str representation.
* **#31708.** I instrumented `ReprPrinter.emptyPrinter` and observed it emitting the runtime class name for both ArrayDerivative and AccumulationBounds. Evaluating `srepr(AccumBounds(-1,1))` raised NameError, and binding AccumulationBounds to the class exported as AccumBounds restored equality. The fallback assumes the exact class name is available in both cases. The other class has a public alias and no matrix arguments, so restoring either round trip alone would leave the other unresolved.

### Candidates excluded

* **#30527** reports a silent zero. I reproduced it with SymPy 1.14.0. The converted square was a tensor product of two copies of `3-Trace(X)`. The old Expr rule in `arrayexpr_derivatives.py` simply returned `ZeroArray(*x.shape)`. Master preserves a Pow and returns an unevaluated derivative through the commutativity test. Expanding first now works. The historical zero and the current failure to evaluate have different causes.
* **#26561** puts the constant outside the power. `(Trace(X)**2+1).diff(X)` gave `2*Trace(X)*I`. **#27406** gave `2*A` for the sum of two quadratic traces. **#26585** concerns a sum of norms with no shifted power base. None establishes the failed Pow test.
* **#28640** describes escaping NotImplementedError, but its `Determinant(A**j).diff(A)` gave `j*Determinant(A**j)*A.T**(-1)` on master and `6134f599e1`. I also tried `5471254cff` from around the filing date and got a formal derivative. I could not establish the same raising branch. **#28622** and **#15650** ask about general symbolic powers. The simple integer-power control works. **#28838** concerns scalar combinations of determinants. Both the scaled determinant and reciprocal differentiated on master.
* **#26950** reports zero for a function of a vector. I got that zero on 1.14.0 via the old unconditional Expr rule. The current nonscalar Function guard raises instead. **#17972** reports a TypeError for the matrix exponential and recursion for elementwise products. On master `exp(P*Q).diff(P)` hits the item 16 guard, but both elementwise derivatives now evaluate. The historical traces do not establish the fresh-Dummy loop or the present guard as the reason for the reported errors. **#27995** and **#25644** differentiate through explicit vector arguments by scalar variables, a different dispatch path.
* **#21062** gave `P.T*DiagMatrix((P*V).applyfunc(exp))` for the matrix-vector case. **#16588**'s bilinear sine example also converted to a matrix gradient. **#28818**'s transformed normal-density example returned a gradient. I found no instance of item 19's skipped Reshape in those examples.
* **#21960**'s two simple Hadamard traces were recognized as Trace objects. They lack the mixed labels of item 1 and the inner sum of items 9 and 18. **#21961** concerns a diagonal identity, while **#21962**'s split with a real column vector retained shape (2,2,1) in my scaled example. Neither involves item 21's rank-four factor mistaken for a vector.
* **#29967**'s surviving diagonal was remapped to (2,3) in my size-two run. **#29966** and **#22057** concern a remaining diagonal across later factors. I got a permuted diagonal expression, with no same-factor singleton replacement as in item 20. **#28823**'s nested diagonals flattened successfully. **#22814** permutes an outer contraction, a different branch from item 20's permutation of a tensor product. **#15461** concerns permutation direction, distinct from the truncated permutation size in item 26.
* **#26946** differentiates a permutation by a rank-one variable. I got `ZeroArray(3,2,2)` with the variable axes retained. **#30970** gave the expected `ZeroArray(1,1,1)` for OneArray. **#24637**'s OneMatrix derivative also evaluated. None reaches the failing elementwise assertion or ArrayElement dispatch in item 27.
* **#22321** discusses indexing features including ellipsis. **#30999** develops symbolic slice bounds. Neither demonstrates the slice-versus-integer comparison in item 33. **#31107** is about negative matrix entry indices, distinct from axis-group validation. **#28289** discusses reversed integer ranges. **#5822** uses endpoints one integer step apart and **#6756** requests other strides. None reports the two-state recursion observed for item 4.
* **#17663** reports a tensor symmetry assertion during construction. **#13158** reports angle-bracket output and **#16074** asks for qualified names. These fail different expectations from item 34. **#31275** is a large review of tests, but I found no matching claim about the disabled matrix derivative helper.

### Limits

I did not rerun the reporter's random sweeps, test arbitrary symbolic dimensions, or check every version between the sampled commits. The diagnostic changes were local experiments on these inputs, without a full SymPy test run. I did not try to settle a general policy on squeezing, simplification, printer spelling or which formal derivatives must evaluate. The related-issue search covered the local SymPy issue text, including comments, and selected history in the clone. I did not search mpmath, discussions, external links or screenshots, or audit every generic printer failure. I found no evidence of an external numerical backend participating in these failures.
