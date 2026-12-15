SymPy loses axis orientation when recognizing some Hadamard products and omits free parameters when differentiating elementwise functions. These are independent errors. The former can corrupt a correct array derivative during conversion back to matrices. The latter is already present in the array derivative. The report also covers separate failures in shape handling, evaluation and printing.

I ran the 222 checks at `3de2294ddc` and inspected the 101 failures. I repeated the checks with traceback and local-variable logging in a scratch harness, traced selected successful calls too, and varied intermediate expressions in separate Python processes. Check numbers below refer to the prefixes in `repro.py` and cover the failing checks only unless stated otherwise. Several checks can expose one error. Some measure representation or missing support rather than incorrect mathematical values.

Paths are relative to `sympy/`. The five files `array_expressions.py`, `arrayexpr_derivatives.py`, `from_matrix_to_array.py`, `from_array_to_matrix.py` and `from_array_to_indexed.py` are in `tensor/array/expressions/`. The stages in `matrices/expressions/matexpr.py:550–552`, `_matrix_derivative`, are

```python
array_expr = convert_matrix_to_array(expr)
diff_array_expr = array_derive(array_expr, x)
diff_matrix_expr = convert_array_to_matrix(diff_array_expr)
```

## Wrong entries and transpositions

### 01 — All six failing product and trace checks

In `array_expressions.py:1992,2003`, `_EditArrayContraction.__init__` assigns `args_with_ind[arg_pos].indices[rel_pos] = i` for contractions and `self.args_with_ind[arg_pos].indices[rel_pos] = -1 - i` for diagonals. These are distinct labels. In `from_array_to_matrix.py:1001–1003,1018`, `identify_hadamard_products` uses

```python
def check_transpose(x):
    x = [i if i >= 0 else -1-i for i in x]
    return x == sorted(x)
```

It selects `i.element if check_transpose(i.indices) else Transpose(i.element)`. I logged `D.T*C.T` with labels `[0, -1]` and `G` with `[-1, 0]`. Both comparisons see `[0, 0]`. One factor needs the opposite orientation. The result contains `G.T`, or the shapes disagree at `hadamard_product(*elems)` on rectangular inputs. The same collision occurred for each of `B*X` and `A*X` paired with `C` in the gradient. In a process-local experiment comparing the original signed labels, the round trip returned the input product and both gradient terms contained `C.T`.

I also compared the full array derivative with entrywise differentiation before recognition. It agreed. Both public differentiation paths returned the wrong gradient. For identity factors and all-ones X, the trace is a sum of `X[i,j]**2*C[j,i]`. With the check's C, entry (0,1) uses 3 and should give 6. The converted gradient uses 2 and gives 4.

### 03 — All four parameter checks

In `from_matrix_to_array.py:89–91,105–111`, `convert_matrix_to_array` embeds exponents in `Lambda(b, b ** expr.exp)` for a 1×1 matrix power and `Lambda(d, d**exp)` for a Hadamard power. Both lambdas still had `{X}` as free symbols in my run. The captured multiplier example stayed an `ElementwiseApplyFunction` with the same free symbol.

Both `_get_function_fdiff` methods use `fdiff = function.diff(d)` (`matrices/expressions/applyfunc.py:117–120`, `array_expressions.py:1190–1193`). The two `array_derive` registrations in `arrayexpr_derivatives.py:212–239` combine `fdiff = expr._get_function_fdiff()` with `dexpr = array_derive(expr.expr, x)` or `dsubexpr = array_derive(subexpr, x)`. This accounts only for the derivative through the argument. I printed the partials, which were equivalent to `d**Trace(X)*Trace(X)/d` and `2*d*X[0,0]`. Neither differentiates X inside the function itself.

At X = [[2,3],[1,2]], varying X[0,0] keeps the selected base 3 fixed, also for the bilinear form with a and b selecting row 0 and column 1. Differentiating the exponent contributes `81*log(3)`, and differentiating the multiplier contributes 9. All three checks gave zero. Direct array differentiation also gave zero for the captured entry. Independent parameters and the shifted arguments in 02 passed.

### 10 — Sorted entries for the doc example and rectangular product, and rectangular shape

`ArrayContraction.sort_args_by_name` in `array_expressions.py:1753–1767` remaps the contracted endpoints using `(reordering_map[j], k)` and returns `_array_contraction(c_tp, *new_contr_indices)`. It leaves the free axes in the new factor order. I got factors `(A,D,C,B)` with free slots 4 and 7, then `(A,D,B,C)` with free slots 5 and 6. Thus the B column precedes the C row. The sorted explicit array equalled the original transpose exactly. Replacing C by a 3×2 factor gave shape (2,3). Already ordered A*B passed.

## Derivative dispatch and evaluation

### 00, 05 and 06 — Array properties and three different ways to lose shape

* **00 rank two is nonscalar, 05 repeated linear derivative.** `_ArrayExpr` inherits `is_scalar = True` from `core/expr.py:123`. I inspected the method resolution order of the converted product. Only `Expr` defined this flag. In `tensor/array/array_derivatives.py:95–99,136`, `ArrayDerivative._dispatch_eval_derivative_n_times` recurses on the result and tests `if expr.is_scalar:`. I traced the second call for X*A with a rank-four `PermuteDims` containing I and A. It has no X. The scalar path `_call_derive_scalar_by_matexpr` at lines 55–59 returns `ZeroMatrix(*v.shape)`, losing all four existing axes.
* **05 scalar then matrix.** In `core/function.py:1471–1480`, `Derivative.__new__` sees `elif isinstance(v, Symbol) and v not in free:`, sets `zero = True` and breaks before processing X. I traced `X.diff(s,X)` to `ArrayDerivative._get_zero_with_shape_like` at line 46, `return ZeroMatrix(*expr.shape)`. Here the original X supplies just two axes. Reversing the arguments instead left a formal derivative with four axes.
* **05 successive scalar shape.** `core/function.py:2001–2009`, `_derivative_dispatch`, tests `array_types = (MatrixBase, MatrixExpr, NDimArray, list, tuple, Tuple)`. Neither the intermediate symbolic `PermuteDims` nor x matches. The ordinary `Derivative` stays unevaluated at line 1494, `if not evaluate or not hasattr(expr, '_eval_derivative'):`. I observed no shape on that result. Explicitly constructing an unevaluated `ArrayDerivative` of the same intermediate by x gave (2,2,2,2).
* **00 rank zero commutes, 06 trace matrix factor.** I measured `is_commutative` as true for Trace(A), unknown for the rank-zero contraction and false for the converted sum with 1. `_array_add` in `array_expressions.py:2314–2317` uses `return Add.fromiter(args)` for mixed plain scalars and rank-zero terms. `convert_matrix_to_array` in `from_matrix_to_array.py:67–72` then returns `cast('Expr', base)**expr.exp`. The Pow rule in `arrayexpr_derivatives.py:66` delegates to `Pow._eval_derivative` in `core/power.py:1222–1223`, where `if not self.base.is_commutative:` returns `None`. The tensor product rule at lines 104–111 tests only `if darg == 0:` and passes (None, A) to `ArrayTensorProduct.__new__`, whose `args = [_sympify(arg) for arg in args]` fails at line 323. I inspected that tuple at the exception. Temporarily assigning commutativity to rank-zero arrays and clearing caches made the sum commutative and the product derivative rank four. Differentiating the unconverted scalar power directly also worked. A formal derivative of the scalar alone was allowed in 06.
* **00 composite array is nonatomic** is the atomicity check discussed under 33 below.

### 04 — Square root, evaluation and explicit form

The `MatPow` rule in `arrayexpr_derivatives.py:251–275` treats zero and negative integers specially. For the independent exponent 1/2 it reaches

```python
tp = _array_tensor_product(base**d, dbase, base**(exponent-d-1))
```

and `return ArraySum(pd,(d, 0, exponent-1))`. This enumerates the positions of a differentiated factor in an integer product. The resulting upper limit is −1/2. I obtained the expected derivative by specializing the positive integer control to 2.

`ArraySum.as_explicit` in `array_expressions.py:221–224` requires `i[1].is_Integer and i[2].is_Integer`, hence the ValueError even though both bounds are numeric. `ArraySum.doit` at line 216 delegates via `done = super().doit(**hints)`. I recorded alternating limits (0,−1/2) and (1/2,−1) in `concrete/summations.py:1088–1089`, `eval_sum`. Both have a > b, so `return eval_sum(f, (i, b + S.One, a - S.One))` repeats until the recursion limit.

### 08 — Three singular determinants

`arrayexpr_derivatives.py:150–159`, the `Determinant` registration, uses

```python
arg_inverse = arg.inv()
darg = array_derive(arg, x)
rank_x = len(get_shape(x))
tp = _array_tensor_product(expr, arg_inverse, darg)
```

This inverse formula presupposes invertibility. The constant determinant is zero since 2·½ = 1. The explicit inverse raised before the independence of the argument could matter. The nonsingular constant worked. For H of shape (2,3) and a column v of length 3, the ranks of H.T*H and v*v.T are at most 2 and 1. Both determinants vanish identically. I printed both symbolic gradients successfully and found the inverses of those singular matrices in them. The exception came later when `as_explicit()` requested entries of the inverse (`matrices/expressions/matpow.py:42,52`). In the wide Gram check it was the comparison that requested explicit entries.

### 16, 17 and 27 — Exceptions from distinct derivative rules

`_matrix_derivative` passes through exceptions at `diff_array_expr = array_derive(array_expr, x)`. I recorded the following dispatch destinations in `arrayexpr_derivatives.py`.

| Failing checks | Observed branch |
| --- | --- |
| 16 formal undefined function and exponential | The Function rule at 76–82 tests `if get_shape(arg) != ():` and raises for X, shape (2,2). |
| 16 sum, integral and max | Each reached the Expr fallback at 33–47. With `if expr.free_symbols & x.free_symbols:` true, only a `MatrixElement` gets special handling. The others reach `raise NotImplementedError("algorithm not implemented for this case")`. Evaluating the finite Sum first via `Derivative(...).doit()` gave the identity. |
| 16 piecewise | Function recurses at `darg = array_derive(arg, x)`. The dependent `ExprCondPair` reaches the default at line 30, `raise NotImplementedError(f"not implemented for type {type(expr)}")`. |
| 16 formal trace and entry exponents | The MatPow guard at 255–257 rejects a genuinely varying exponent. I got an identity contraction for the trace derivative and a matrix unit for the entry derivative. |
| 27 unrelated rank three | `ElementwiseApplyFunction` asserts `assert get_ndim(x) == 2` at 214 before checking independence. Its diagonal pairs are fixed at `(0, 4), (1, 5)`. Using `ArrayElementwiseApplyFunc` instead gave `ZeroArray(2,3,4,2,2)`. |
| 27 element sine | Recursing into u[0] reaches the same Expr fallback as the sum. I checked the registered implementation for its type, `ArrayElement`, which differs from `MatrixElement`. |
| 27 element squared | The Pow route at 66 reaches `dbase = self.base.diff(s)` in `core/power.py:1224`. Core `Derivative.__new__` rejects u at `if not v._diff_wrt:` in `core/function.py:1413–1415`. Direct array differentiation of u itself worked. |

**17 constant product canonical zero, scaled trace times X, scaled trace 3x3 and scaled product 3x3.** The Mul rule at 55–61 constructs `return ArrayAdd.fromiter([` over product-rule terms. For 2*k I got two zero arrays in an unevaluated ArrayAdd. Calling its `doit()` produced a single ZeroArray. The unsimplified sum survived inside a tensor product until `from_array_to_matrix.py:296–297`, the ArrayContraction branch of `_array2matrix`, did

```python
newexpr = _array_contraction(_array2matrix(subexpr), *contraction_indices)
contraction_indices = newexpr.contraction_indices
```

I inspected `newexpr` there. It had collapsed to a ZeroArray, which has no such field. Replacing the zero sum by its evaluated value and evaluating the intermediate array before conversion let all three patterns convert in a 2×2 probe.

**17 exponent double, negative and square.** The MatPow test is `if not isinstance(dexponent, ZeroArray) or (dexponent == 0) == True:`. Both 2*k and −k gave the unevaluated zero sum above. The derivative of k² was a ZeroMatrix. All three fail the type test despite independence. The control k+1 gave a ZeroArray unequal to scalar zero and passed.

**17 sine of square 3x3.** This recursion happens during recognition of an ArrayDiagonal. In `from_array_to_matrix.py:318–324`, `_array2matrix` tests `if expr == pexpr:` and otherwise calls `return _array2matrix(pexpr)`. I stepped through individual passes. After the first structural change, only the bound summation variable changed. Substituting the old dummy for the new one made consecutive results equal. I traced the fresh object through `identify_hadamard_products` → `_EditArrayContraction.to_array_contraction` (`array_expressions.py:2106–2108`, `_array_tensor_product(*args)`) → `ArrayTensorProduct._canonicalize` at 420–432, `replacements = {j: Dummy(str(j)) for j, jlow, jupp in array_sum.limits}`. Rebuilding even a single sum gives it a distinct dummy each time. The equality test never detects convergence.

## Conversion between arrays and matrices

### 09 and 18 — All nine failing trace checks and all three sum checks

In `from_array_to_matrix.py:277–297`, the ArrayContraction branch of `_array2matrix` calls `expr = identify_hadamard_products(expr)` before recursively converting the tensor factors. The recognizer groups arguments by shared indices, even in an ordinary two-factor trace. At 1024 and 1030 it uses `hp = hadamard_product(*elems)` and `hp = Trace(first_element*hp.T)._normalize()`.

I logged the factors. For all three 09 round trips the first element was still an ArrayAdd, even when the sum originally came second. In the exponential case the other element was already a matrix `ElementwiseApplyFunction`. For the left sum, `as_coeff_matrices()` gave `(ArrayAdd(A, B), [C])`. In `matrices/expressions/matmul.py:126–131,205–209`, `scalars = [x for x in self.args if not x.is_Matrix]` treats the array as a coefficient and `_eval_trace` returns `factor * trace(mmul.doit())`. That explains the missing cross terms in explicit entries and the factored result from `doit()`. Printing followed a different path through precedence, sign extraction and negation. The negative product reached `if coeff.is_commutative is False:` and raised the noncommutative scalar error.

For the rectangular trace in 18, ignoring the 2×3 array leaves only R, of shape 3×2, inside Trace. For the two Hadamard cases, ArrayAdd instead went directly to `HadamardProduct.__new__` (`matrices/expressions/hadamard.py:77`, `raise TypeError("Mix of Matrix and Scalar symbols")`). I replaced the array sums in the intermediate expressions with their separately converted matrix forms. All six inputs then converted, including `Trace((H + R.T)*R)` and the gradient `HadamardProduct(A + B, C.T)`.

### 12, 19 and 20 convert vector — Singleton dimensions

These checks reach different assumptions in `from_array_to_matrix.py`.

* **12 singleton next to rank three.** The tensor product branch of `_remove_trivial_dims` at 461–476 decides from `elif 1 in get_shape(newargs[-1]):` and `if newargs[-1].shape[1] == 1:` that it can form `newargs[-1] = newargs[-1]*arg`. The preceding T3 is a (1,1,3) array. I obtained a MatMul whose only matrix factor was x1. Its shape was (1,1) and its sole entry contained the entire T3.
* **12 order of remaining axes.** The other branch at 475 forms `arg*newargs[-1]`. The 1×1 applied exponential had reduced to a scalar at 647. I logged the list at 522 as `[x1, T, exp(I[0,0])*S123]`. In `_a2m_tensor_product` at 871–897 that last Mul goes to `scalars.append(arg)`, then `arrays = [scalar] + arrays`. When the tensor constructor splits the coefficient back out, S123 is now ahead of x1 and T. I observed this before Kronecker recognition. The second flattened entry used S123[0,0,0] and T[0,1] instead of S123[0,0,1] and T[0,0].
* **19 diagonal vector diff.** The array stage agreed with the explicit Jacobian. At 446–452 the tensor pass can execute `newargs.append(rarg)` and `continue` for a nonmatrix without clearing the pending vector. I found a pending cosine column, an intervening rank-four Reshape and then w. At 500–514, `elif pending == k:` uses `prev = newargs[-1]`, now the Reshape, while counting the earlier column's axis as removed. I ran the pass on the inner tensor alone. It reported removed axes [1,7] but still returned eight axes, with w transposed. The contraction then reported [1,5] removed but still had shape (3,1,3,1,1,3). The diagonal pass at 619–631 remaps with `j - shifts[j]`. It discards the empty group and changes (0,4) to (0,3), pairing lengths 3 and 1. The false removal count precedes the empty group.
* **20 convert vector.** In `_find_trivial_kronecker_products_broadcast` at 218–225 the branch with a leading singleton tests `elif 1 not in shape and len(newargs) > 0 and get_shape(newargs[-1]) == (1, 1):` and calls `KroneckerProduct(newargs[-1], arg)`. Unlike the opposite order, it has no matrix type test. I traced the rank-one ArraySymbol into Kronecker validation, which rejected it.

### 20 — Remaining conversion and second-pass checks

* **Singleton diagonal.** `_array_diag2contr_diagmatrix` at 753–774 maps both axes to x1. It records `contr_indices.append(((pos2_outer, pos2_inner), (len(args)-1, pos1_inner)))` and then replaces the first operand with `OneArray(arg1.shape[pos1_in2])`. The two operands alias the same slot. I logged the rebuilt factors [OneArray(1), v, x1] with contraction (1,3) at 816. Position 1 now belongs to v, of length 3, paired with length 1.
* **Applied contraction.** `identify_removable_identity_matrices` at 1040 constructs `_EditArrayContraction(expr)`. In `array_expressions.py:1954,1983–1992`, `mapping = _get_mapping_from_sub_ndim_list(_get_sub_ndim_list(base_array))` uses the [2,2] of the enclosed product. The outer apply-function wrapper is one object, so the editor sets `args = [expr]`. I saw axis 2 map to argument 1, slot 0. The assignment `args_with_ind[arg_pos].indices[rel_pos] = i` indexed past the one-element list.
* **Row sum, both failures.** The contraction branch of `_array2matrix` in `from_array_to_matrix.py:282–294` uses `ret2 = ret2*OneMatrix(shape[1], 1)`. It converts a length-three row sum to a (3,1) matrix. The other addend remains (3,). At 386–387 and 908, `_a2m_add` calls `return _array_add(*args)`, and `ArrayAdd.__new__` rejects the unequal ranks at `array_expressions.py:569`.
* **Permutation, both failures.** In `_array2matrix` at 335–353 the positions of the first factor are [1,0,2]. They fail `elif pos == sorted(pos):` and `elif len(pos) == 2:`, so execution reaches `raise NotImplementedError()`. This branch can transpose a matrix but cannot perform the indicated permutation inside a rank-three factor.

I isolated the second calls by including a contracted Identity(1) in the row sum and an Identity(2) contracted into A in the permuted product. The first calls preserved all entries and produced precisely the problematic sum and permuted tensor. Reapplying the converter to those outputs raised in the same branches as the direct checks.

### 21 — Kronecker diff

In `array_expressions.py:1463–1491`, `ArrayContraction.split_multiple_contractions` assumes two axes when it computes `other_arg_pos = 1-rel_ind`. Its classification starts with `if ((1 not in mat.shape) or` and the remaining exclusions also fail for the reshaped Kronecker derivative. I inspected group (3,4,6). Its middle “vector” after classification was a Reshape of shape (1,1,2,2), with relative index 3. The call `v.element = diagonalize_vector(v.element)` led to `if vector.is_ZeroMatrix:` in `matrices/expressions/diagonal.py:331`, `DiagMatrix.doit`. That attribute is absent. This is the current AttributeError, distinct from the assertion reported earlier. The array before recognition agreed with the explicit weighted matrix product.

### 22 — Both products and trace differentiation

`from_matrix_to_array.py:44–45` constructs the tensor product of the converted factors. `ArrayTensorProduct._canonicalize` in `array_expressions.py:477–481` strips diagonal wrappers and computes

```python
ndims2 = [_get_sub_ndim(arg) if isinstance(arg, ArrayDiagonal) else get_ndim(arg) for arg in args]
cumulative_ndims2 = list(accumulate([0] + ndims2))[:-1]
```

The helper at 2247–2248 returns `sum(_get_sub_ndim_list(expr))`, counting axes inside contractions. I recorded [6,4] while the first underlying contraction exposes only four axes. The combined object had eight axes. The second pair of groups became (6,8) and (7,9) instead of (4,6) and (5,7). `ArrayDiagonal._validate` rejected index 8. The trace case took the same path before differentiation. Removing the internal matrix product made conversion succeed.

## Array construction, evaluation and printing

### 11 and 26 — Operators and sums

**11 addition, multiplication, tensor with addition, scaled argument and scaled summand.** I inspected the bound methods. They resolve to `Expr.__add__` and `Expr.__mul__` in `core/expr.py:270–271,290–291`, `return Add(self, other)` and `return Mul(self, other)`. Both results lack shape. In `array_expressions.py:2283–2286`, `get_shape` falls back to `return ()`. Thus `ArrayTensorProduct.__new__` at 347, `shapes = [get_shape(i) for i in args]`, kept just N's two axes. The ArrayAdd control kept five. `ArrayElementwiseApplyFunc.shape` at 1188 returned `get_shape(self.expr)`, giving (). `ArraySum.shape` at 247 instead used `return self.function.shape`, raising on Mul.

**11 symbolic sum and 26 symbolic geometric sum.** Both bypass the finite integer loop in `ArraySum.doit` at 201–219 and reach `done = super().doit(**hints)`. For constant A2, `concrete/summations.py:1084–1085`, `eval_sum`, uses `return f*(b - a + 1)`, producing the shapeless Mul (n+1)*A2. For M**i I followed `eval_sum_symbolic` at line 1300 into Gosper summation. The term ratio was M. Polynomial conversion of that noncommutative matrix reached `polys/polyutils.py:388` and raised PolynomialError. Concrete limits 0 through 2 worked for both sums.

### 13 — Negative, repeated and overlapping axes

`ArrayContraction._validate` in `array_expressions.py:1344–1352` checks `len({shape[j] for j in i if shape[j] != -1}) != 1` per group. Python accepts a negative tuple subscript and the set discards repetitions. The shape calculation at 1275 tests `if not any(i in j for j in contraction_indices)` for nonnegative positions. Thus −1 reads the last dimension but fails to remove that axis. I got shape (2,) and a second entry equal to the sum of row 0 alongside the trace.

`ArrayDiagonal._validate` at 1042–1050 checks `j >= len(shape)` and `len(set(i)) != len(i)` within each group. Its free-axis calculation at 1143 has the same negative-index problem. I obtained a 2×2 array instead of a two-entry diagonal. Neither validator tracks axes used across groups. For (0,1),(1,2) both constructors succeeded and both explicit operations then raised “dimension specified more than once”. A repeated axis inside one group was rejected only by ArrayDiagonal.

### 23, 24, 25 and 26 — Representation boundaries

* **23 after substitution.** `Reshape.doit` in `array_expressions.py:1867–1868` groups MatrixBase and NDimArray together and calls `return expr.reshape(*self.shape)`. A matrix needs rows and columns. The target (4,) passed one argument. The explicit Array control worked, and `as_explicit()` on the substituted matrix also worked because that branch converts matrices to arrays first.
* **23 contraction and scalar.** In `Reshape.as_explicit` at 1872–1880 the full contraction became a scalar Add, which reached `return ee.reshape(*self.shape)`. A bare x failed earlier in `Reshape.__new__` at 1847 on `Mul.fromiter(expr.shape)`. Neither scalar has the required attribute.
* **24 product and identity contraction, product diagonal and product permutation.** In `tensor/array/arrayop.py:184,266,424`, `tensorcontraction`, `tensordiagonal` and `permutedims` select symbolic operations by `isinstance(array, (_ArrayExpr, MatrixSymbol))` or the equivalent test on expr. MatMul and Identity fall through. `_arrayfy` at 16–23 leaves them unchanged and `_util_contraction_diagonal` at 108 reads `ndim = array.ndim`. The permutation path at 427–435 uses `expr = ImmutableDenseNDimArray(expr)`. I measured shape () for that wrapping of M*N, so `perm.size != expr.ndim`. A MatrixSymbol alone worked, and `tensorproduct(M*N,P)` selected the symbolic branch because P is a MatrixSymbol.
* **25 rebuild, subs and xreplace.** `ArrayDiagonal.__new__` at 972 and 979 validates with keyword arguments but stores only `obj = Basic.__new__(cls, expr, *diagonal_indices)`. The test `if not kwargs.get("allow_trivial_diags", False) and len(i) <= 1:` at 1047 rejects the stored singleton group on reconstruction. I traced both substitutions to `self.func(*args)` in `core/basic.py:1353,1471`. Direct reconstruction failed identically. The class's own `doit` explicitly passes `allow_trivial_diags=True` at 1035 and returned an ordinary diagonal.
* **26 nest fixed last.** `PermuteDims._nest_permutation` at 899–903 uses `cycles = permutation.cyclic_form` and `newpermutation = Permutation(newcycles)`. I logged [[0,1]] becoming ((0,3),). The new permutation inferred size four from its largest moved index. The inner tensor has six axes, so the size check at 747 failed. Moving the last axis in the control retained the full size.

### 32, 33, 34 and 00 composite array is nonatomic

**32 indexed half, matrix and identity.** In `from_array_to_indexed.py:24–27,88–90`, `_ConvertArrayToIndexed.do_convert` partitions the indices among tensor factors. Only an `_ArrayExpr` gets `return expr.__getitem__(tuple(indices))`. The fallback calls `_get_array_element_or_slice`, whose entire body at `array_expressions.py:2321` is `return ArrayElement(expr, indices)`. I saw an empty index tuple on 1/2, an ArrayElement in place of a MatrixElement despite identical printing, and an unevaluated identity entry instead of the Kronecker delta from direct matrix indexing. The ArraySymbol control matched.

**33 expand coefficient and common coefficient, 00 atomicity.** `_ArrayExpr` in `array_expressions.py:45` sets `is_Atom = True` even on a composite tensor product. `Expr._expand_hint` in `core/expr.py:3667` requires `if deep and expr.args and not expr.is_Atom:`. In `simplify/cse_main.py:743–747`, `tree_cse._find_repeated` returns early for `expr.is_symbol or expr.is_Atom or expr.is_Order`. I temporarily disabled this flag and cleared caches. The coefficient expanded to x²+2x+1 and CSE found one shared (x+1)² instead of zero. The scalar operation count was already two on master.

**33 slice.** `_ArrayExpr.__getitem__` calls `ArrayElement._check_shape(self, item)` at line 76. At line 138, `if any((i >= s) == True for i, s in zip(indices, name.shape)):` compares a Python slice to a SymPy Integer. I saw the exception there before any element was constructed. Three integer indices worked.

**34 default symbol and derivative.** I traced both objects through `printing/repr.py:41–45`, `ReprPrinter.emptyPrinter`, which emits `expr.__class__.__name__ + '(%s)' % ', '.join(l)`. The matrix name also passes through `_print_Str` at 220–221, `return "%s(%s)" % (s.__class__.__name__, self._print(s.name))`. The actual classes include Str and ArrayDerivative. Neither name was in `sympy.__all__`. Evaluating the two generated representations in that namespace raised NameError for Str and ArrayDerivative respectively. Providing the two class bindings restored both round trips.

## Related issues

I found partial overlaps, no duplicate of the whole report. I searched the local SymPy issue bodies and comments for the array classes, conversion and derivative function names, matrix differentiation examples, tensor operations, summation traceback fragments and combinations of srepr with MatrixSymbol, Str and ArrayDerivative. I also searched titles for summation limits, recursion, indexing and printing, and checked the reports cited in #30902. I compared the actual branches reached, using small concrete dimensions where necessary. For older examples whose symptom has changed, the links below specify the part I could establish.

### Shared causes

* **#26479 and #26818, unindexed addition (11).** I ran (u+q)[0] for two length-two ArraySymbols. `Expr.__add__` produced a shapeless Add and indexing raised TypeError. `ArrayAdd(u,q).as_explicit()[0]` gave u[0]+q[0]. For shapes (3,) and (3,3), the same inherited method constructed Add without comparing shapes. ArrayAdd rejected those ranks. The separate mixed concrete-array example in #26818 raised an operand TypeError and is outside the link.
* **#16510, the original scalar flag (00, 05).** I checked out `967df3b9dc`, the parent of `342be98bec`, in a scratch worktree. With Python compatibility shims for old imports, `MatrixSymbol('A',3,3).is_scalar` was true and the only class defining it in the inheritance chain was `Expr`. That is exactly the default I measured for today's symbolic array product. The intervening commit added `is_scalar = False` on MatrixExpr. Today's MatrixSymbol returns false.
* **#28799 input 5, #26950 first comment and #17972 first example (16).** I ran `L(X).diff(X)` with a 3×3 matrix, `f(x).diff(x)` with an n×1 column and `exp(MatMul(A,B)).diff(A)` with m×n and n×p matrices. Each traceback ended at the non-scalar argument test in the Function registration, `arrayexpr_derivatives.py:80`. This reproduces #28799's exception for the called function. For #26950 and #17972 the connection is the present failure of those inputs. I have no evidence that the older zero and mixed-type error arose at that line. The two elementwise examples of #17972 evaluated with 2×2 factors.
* **#8467, name reconstruction on current master (34).** I formed the mutable explicit matrix of A, set its first entry to 6 and compared `S(srepr(B))` with B. Equality failed. Even supplying MatrixElement alone reconstructed `Function('Str')(Symbol('A'))` where the original had `Str('A')`. Supplying Str as well restored equality. This isolates the missing Str binding within that example. The historical output in #8467 used a plain string name, so the link excludes its original missing-parent exception.
* **#30900, E4-18 and parts of E4-19 (17 and 16).** I ran the sine derivative of X*X in dimension two and X**2 in dimension three. X*X canonicalized to a power. Both recursed, and following the two-dimensional expression through the editor showed the same fresh dummy creation as the three-dimensional trace. The diagonal Sum and exp(X) examples of E4-19 reached lines 46 and 80 respectively. The Hadamard examples now pass. **The srepr example** from its discussion of #8467 failed for a bare MatrixSymbol and passed with Str alone. **E3-5** overlaps the now passing 02. On 1.14.0 I differentiated the shifted exponential applied to x*M. `ElementwiseApplyFunction._get_function_fdiff` returned bare exp via `if isinstance(fdiff, Function):` followed by `fdiff = type(fdiff)`. Master retained the shift. This older loss of the function argument differs from 03's missing parameter derivative.

### Candidates excluded

* **#30527, #26561, #24021, #27406 and #28615.** I tested the squared shifted trace, a constant added outside a square, the two sums of traces and the Frobenius norm. #30527's unexpanded base is now classified noncommutative as in 06, but it stays formal and the expansion gives (2 Trace(X) − 6)I. I could not attribute the reported wrong zeros to the failure on (None,A). The other examples evaluated, including the norm without an additive constant.
* **#28640, #28708, #28618 and #28838.** I obtained evaluated gradients for the determinant of X**j, powers 0 and −1 after substitution, log(det(X)), k times a determinant and its reciprocal. None supplied a dependent exponent, a composite zero derivative rejected by the guard, or a necessarily singular argument. **#15650 and #28622** concern support for symbolic powers in general. **#16623** describes passing a float to range for a 1×1 form, a different operation from 04's fractional ArraySum.
* **#28617, #26288 and #17229.** I reproduced the formal derivatives of independent inner products and independent columns. They retained the derivative axes. The matrix of matrix units in 07 agrees with `test_issue_17229`. These are allowed representations in the recorded checks. **#15667** returned a rank-four ArrayAdd for Trace(A)*A, without the second derivative dispatch in 05.
* **#21062, #24637 and #28818.** I got expressions back from differentiating an elementwise exponential of a matrix-vector product, a product with OneMatrix and the expanded log of the transformed normal density. None repeated the dummy-variable cycle or the removal error in 19.
* **#21960, #21961 and #21962.** Both ordinary Hadamard trace examples converted to traces. Splitting the identity contraction preserved rank three and splitting the vector contraction retained a OneArray axis. Neither classified a rank-four object as a vector. **#28834** asks about the preferred representation of singleton products.
* **#22057, #29966 and #29967.** I ran the identity/vector tensor examples with dimension two. The four-factor cases returned a permuted diagonal, and the three-factor helper returned a surviving diagonal with group (2,3). These involve remapping a second group after a replacement. The failing singleton example here aliases two axes of the same operand in the first group. **#28823** flattened its nested diagonals successfully. **#28633 and #28634** ask about recognizing matrix forms for diagonal extraction.
* **#22814, #26946, #30970 and #15461.** The first three probes retained shape (2,1,2,1), produced the expected zero shape (3,2,2), and differentiated the product with OneArray, respectively. #15461 concerns the direction of an explicit permutation. The lost free-axis order in 10 and missing trailing fixed points in 26 involve different operations.
* **#16989, #28289, #5822 and #6756.** Summing the explicit matrix power over (1,1) succeeded. #28289 discusses the same reversed-bound code but gives no fractional recursion example. The latter two concern a singular evaluation of a sum and support for nonunit steps. **#10259** concerns a Python argument-count limit in generated code. **#30844** describes an array element's LaTeX grouping. Neither is a missing constructor binding.

### Limits

I did not rerun the original random searches, verify every reported release or locate the introducing commits for each failure. I tested representative small matrices and the particular symbolic shapes noted above. I did not check every permutation, singular matrix family or complex differentiation convention, or infer a unique canonical form from a failed structural comparison. I did not run the full SymPy test suite. The tracker search covered textual SymPy issue data, not images, external links, private review threads or the mpmath tracker. I did not reproduce every search hit or verify the historical cause of every changed symptom.
