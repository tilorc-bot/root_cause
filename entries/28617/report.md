All four failures come from `ArrayDerivative._call_derive_default`. When a symbolic matrix expression omits the matrix variable, this method returns `None`. SymPy interprets that as an unhandled derivative and leaves the expression unevaluated, even though its matrix differentiation routine can compute the zero array.

## Where evaluation stops

Both `sqrt(a.T*a)` and `a.T*a` are 1×1 matrix expressions (`MatPow` and `MatMul` respectively) with `is_scalar == False`. For either variable, `X` (3×3) or `Y` (2×4), `_derivative_dispatch` selects `ArrayDerivative`. The early check for independent symbols in `Derivative.__new__` skips the zero shortcut for matrix variables (`sympy/core/function.py`, lines 1465–1467).

In `sympy/tensor/array/array_derivatives.py`, `ArrayDerivative._dispatch_eval_derivative_n_times` takes lines 124–125.

```python
elif isinstance(expr, MatrixExpr) and isinstance(v, MatrixExpr):
    result = cls._call_derive_default(expr, v)
```

The decisive branch is at lines 78–82.

```python
def _call_derive_default(expr: Expr, v: Expr) -> Expr | None:
    if expr.has(v):
        return _matrix_derivative(expr, v)
    else:
        return None
```

In all four cases `expr.has(v)` correctly returns `False`. Lines 131–132 propagate `None` to `Derivative.__new__` in `sympy/core/function.py`. The constructor records the unhandled variables and builds the unevaluated `ArrayDerivative` (lines 1533, 1546–1553 and 1562–1566, excerpted).

```python
obj = cls._dispatch_eval_derivative_n_times(expr, v, count)
# ...
if obj is None:
    # ...
    unhandled = variable_count[i:]
    break
# ...
if unhandled:
    # ...
    expr = Expr.__new__(cls, expr, *unhandled)
```

## Confirmation on master

I ran the eight checks against `3de2294ddc` and used `sys.settrace` to record the branches taken. All four failures reached line 82 and then lines 132, 1552 and 1566. None entered `_matrix_derivative`. The controls distinguish the two conditions governing this path.

* Extracting `expr[0, 0]` selects `_call_derive_scalar_by_matexpr`, which returns `ZeroMatrix(*v.shape)` at line 59 for the same absent variable.
* Adding `a.T*X*a` makes `expr.has(X)` true. Line 80 then calls `_matrix_derivative`, and both sums give `a*a.T`.

I called `_matrix_derivative(expr, v)` from `sympy/matrices/expressions/matexpr.py` directly. Both expressions gave `ZeroArray(3, 3, 1, 1)` for `X` and `ZeroArray(2, 4, 1, 1)` for `Y`. Each agreed after explicit expansion with `derive_by_array(expr.as_explicit(), v.as_explicit())`. In a separate process I wrapped `_call_derive_default` to substitute that direct calculation only when the original returned `None`. All eight checks passed. This isolates the failure to the dispatch decision before array conversion and differentiation.

The existing `test_matrix_derivative_trivial_cases` in `sympy/matrices/expressions/tests/test_derivatives.py` (lines 105–108) records this behavior for two independent matrix symbols. The experiment confirms that the current array machinery can represent the zero mentioned there.

```python
# TODO: find a way to represent a four-dimensional zero-array:
assert X.diff(A) == ArrayDerivative(X, A)
```

## Related issues

I searched SymPy issue titles, bodies and comments for matrix and array differentiation, calls such as `X.diff(Y)`, `ZeroArray`, the dispatch code and references to #28617 and #26288. I repeated the line tracing and the in-memory experiment above for the following matches.

* **#26288, duplicate.** For independent n×1 symbols with positive integer `n`, `diff(X, Y)` stopped at line 82 and returned `Derivative(X, Y)`. The experiment gave `ZeroArray(n, 1, n, 1)`. The reported comparison `diff(X + Y, Y)` took line 80 and gave `Identity(n)` in both runs. A bare column symbol triggers the same failure as the products here.
* **#30900, E4-30, duplicate.** With independent 2×2 symbols, `Z.diff(X)` and `Identity(2).diff(X)` both stopped at line 82. So did `Trace(X).diff(X, 2)` once the first derivative produced `Identity(2)`. All three gave `ZeroArray(2, 2, 2, 2)` in the experiment. The quadratic trace control has first derivative `2*X.T`, so its second step took line 80.
* **#30902, item 30, duplicate.** Differentiating `Y`, `ZeroMatrix(2, 2)` and `Identity(2)` by `X` gave three unevaluated derivatives via line 82. The experiment gave rank-four zeros for all three. Both `Trace(A*X).diff(X, 2)` and `Trace(A*X).diff(X).diff(X)` reached that branch with `A.T`. The recursive call at line 136 propagates the second step's `None` for the whole count in the first form. The chained form leaves only `Derivative(A.T, X)`. Both evaluated to the rank-four zero in the experiment.
* **#30902, part of item 5, same cause.** For scalar `s`, `X.diff(X, s)` reached line 82 with a zero matrix and returned `Derivative(0, X)`. The experiment gave a rank-four zero. `ZeroMatrix(2, 2).diff(X, 2)` stopped there on its first step. Bypassing that stop exposed a separate problem. The second step treated the rank-four zero as a scalar at line 95 and returned a 2×2 zero matrix instead of a rank-six array. These mixed and repeated derivatives involve additional ordering and rank questions.

### Exclusions and limits

* In the rest of #30902 item 5, `X.diff(s, X)` took the early zero shortcut, `(X*A).diff(X, 2)` took the scalar branch on its second step, and the chained product examples stopped at `function.py` line 1501. None hit line 82. The independent explicit arrays in #19592 also took the early shortcut at line 1480.
* #14305 concerns differentiation by the matrix itself. I traced `A.diff(A)` through line 80. #24742 concerns an explicit matrix operand in a different dispatch branch. #26946 and #30970 call `array_derive` directly, bypassing this dispatcher.
* I tested the sums of traces in #24021, #26585 and #27406, the square root in #28615, the zero exponent in #28708 and the unexpanded square in #30527. All took the dependent scalar path at line 57. Even the unevaluated result in #30527 came from inside `_matrix_derivative`. In #28799, `L.diff(X)` reached line 80 with `X` on both sides and `L(X).diff(X)` reached line 57.
* In #16623 the powered dot product contains the vector being differentiated. The products in #15651 and #17972 likewise contain the variable. The examples in #15614, #16398 and #17229 involve a matrix or vector differentiated with respect to itself or its entries. These lack the independence that triggers line 82.
* The reported functions in #26950, trace sums in #23492 and determinant in #28640 depend on the matrix argument. #28641 concerns substitution into a derivative. #21195 and #23221 use scalar differentiation variables.

I did not search mpmath, discussions or image-only examples, replay historical releases, or run the full SymPy suite. The experiment tested the selected expressions only. It does not establish how every matrix class handles an absent variable.
