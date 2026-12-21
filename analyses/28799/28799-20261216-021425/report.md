There are two independent failures. In example 4, calling `diff` on the function class makes the first argument the expression being differentiated. In example 5, the array chain rule raises on a dependent matrix argument and the exception escapes before SymPy can leave the derivative unevaluated.

The line numbers below refer to `3de2294ddc`. I used `L = Function("L")`, 3×3 matrix symbols `X` and `Y`, a 3×1 matrix symbol `v` and a scalar symbol `x`. I recorded the arguments at function entry with `sys.setprofile` and checked the innermost traceback frames.

## Example 4 — the uncalled function

This accounts for all three wrong results, `L.diff(X)`, `diff(L, X)` and `L.diff(x)`.

In `sympy/core/function.py`, `Function.__new__` (486–487) returns a class created by the metaclass `UndefinedFunction`, whose default base for the new class is `AppliedUndef` (940).

```python
if cls is Function:
    return UndefinedFunction(*args, **options)  # type: ignore
```

I verified that `L.diff is Expr.diff` is true. Access through the class leaves this ordinary instance method unbound. Access through the instance binds it, as shown by `L(X).diff.__self__ is L(X)`. The public `diff` wrapper in `sympy/core/function.py` (2700–2701) also takes the unbound path for `L`.

```python
if hasattr(f, 'diff'):
    return f.diff(*symbols, **kwargs)
```

In `sympy/core/expr.py`, `Expr.diff` (3642–3644) forwards its receiver as the operand.

```python
def diff(self, *symbols: Basic | int | tuple[Basic, int | Expr], **assumptions: bool) -> Expr:
    assumptions.setdefault("evaluate", True)
    return _derivative_dispatch(self, *symbols, **assumptions)
```

| Call | `self` | `symbols` | Observed result |
| --- | --- | --- | --- |
| `L.diff(X)` and `diff(L, X)` | `X` | `()` | Rank-four identity |
| `L.diff(x)` | `x` | `()` | `1` |
| `L.diff(x**2, x)` | `x**2` | `(x,)` | `2*x` |
| `L(X).diff(X)` | `L(X)` | `(X,)` | Exception in example 5 |

By the time `_derivative_dispatch` runs in the first row, it has no reference to `L`. In `sympy/core/function.py`, `Derivative.__new__` (1324–1325) infers the sole free symbol.

```python
if not variables:
    variables = expr.free_symbols
```

Indeed, `L.diff(X, evaluate=False)` gave `Derivative(X, X)`. With evaluation on, I saw the `MatrixSymbol` rule of `array_derive` receive `(X, X)`. In `sympy/tensor/array/expressions/arrayexpr_derivatives.py` (139–146), the branch `if expr == x:` permutes the axes of `_array_tensor_product(Identity(m), Identity(n))` into order `[0, 2, 1, 3]`. This gives the correct entry at indices (i, j, k, l), equal to 1 exactly when i = k and j = l. The control verified all 81 entries against the reshaped 9×9 identity. Passing `L` explicitly to either `Derivative(L, X)` or `_derivative_dispatch(L, X, evaluate=True)` instead reached the `isinstance(expr, Basic)` check at 1313–1314 and raised `TypeError`. The wrong result originates before array dispatch.

## Example 5 — the applied function

All four exceptions arise at the same line for `L(X).diff(X)`, `Derivative(L(X), X).doit()`, `L(v).diff(v)` and `L(x, X).diff(X)`.

Here `L(X).is_scalar` is true. The matrix variable selects `ArrayDerivative` in `sympy/core/function.py` (2005–2008 for `_derivative_dispatch`, 1428–1435 for direct construction). `Derivative.doit` (1702–1703) sets `hints['evaluate'] = True` and calls `self.func(expr, *self.variable_count, **hints)`, so it evaluates through the same class.

In `sympy/tensor/array/array_derivatives.py`, `ArrayDerivative._dispatch_eval_derivative_n_times` (95–99) selects `_call_derive_scalar_by_matexpr` (55–59).

```python
if expr.has(v):
    return _matrix_derivative(expr, v)
else:
    return ZeroMatrix(*v.shape)
```

In `sympy/matrices/expressions/matexpr.py`, `_matrix_derivative` (550–553) calls the array evaluator directly.

```python
array_expr = convert_matrix_to_array(expr)
diff_array_expr = array_derive(array_expr, x)
diff_matrix_expr = convert_array_to_matrix(diff_array_expr)
return diff_matrix_expr
```

I checked that conversion preserved each applied function and that `array_derive.dispatch(type(array_expr))` was the handler registered for `Function`. In `sympy/tensor/array/expressions/arrayexpr_derivatives.py`, this handler (69–85) scales each argument derivative by a **scalar** partial. It checks that assumption before calling `fdiff`.

```python
for i, arg in enumerate(expr.args):
    if not arg.free_symbols & x.free_symbols:
        continue
    if get_shape(arg) != ():
        raise NotImplementedError(
            "derivative of a function of a non-scalar argument is not supported")
    darg = array_derive(arg, x)
```

The intersection is `{X}` or `{v}` and the shape is `(3, 3)` or `(3, 1)`. In `L(x, X)` the independent first argument is skipped. All four traces ended at line 80, before `fdiff` or conversion back to a matrix. Directly calling `array_derive(L(X), X)` reproduced the exception. The trace control reached `fdiff` because `get_shape(Trace(X))` was `()`. Differentiation by `Y` returned a zero matrix before array conversion.

The exception bypasses the normal unevaluated result. In `Derivative.__new__` (1533, 1546–1553, 1562–1566), the test for an unhandled derivative is `if obj is None:`, followed by `unhandled = variable_count[i:]` and ultimately `expr = Expr.__new__(cls, expr, *unhandled)`. In a separate process I temporarily made `_call_derive_scalar_by_matexpr` return `None` for these direct arguments of `L`. All four calls then produced the corresponding formal derivatives with shapes 3×3, 3×3, 3×1 and 3×3. The bare call still produced the rank-four identity.

Both `L(X).fdiff()` and `L(X).diff(X, evaluate=False)` construct the formal 3×3 derivative on unmodified master. In `sympy/core/function.py`, `Function.fdiff` (823–826) uses `return _derivative_dispatch(self, A)` for the sole argument. This leaves evaluation at the constructor default, `evaluate = kwargs.get('evaluate', False)` (1437). Neither control enters the array chain rule. Since the only argument is `X` itself, this partial is already the requested gradient.

### Historical distinction

The report gives no revision or exception message. On `f456634765`, the last first-parent commit before the filing time, I reproduced both symptoms, but the second had a different traceback. The then-current `Function` rule returned `_array_tensor_product(expr.fdiff(), dexpr)`. I measured six axes of length 3 from the two gradient axes and four identity axes. Conversion back treated the derivative as a scalar factor and `MatMul.as_coeff_matrices` raised about noncommutative scalars. On `6e62929c77` the six-axis product itself escaped. Commit `bd761f4f58` introduced the shape check seen on master. The original exception class alone cannot identify the reporter's path.

## Related issues

I searched SymPy issue titles, bodies and comments for bare calls to `diff` and `.diff`, function declarations, uncalled functions, matrix gradients, `MatrixSymbol`, `ArrayDerivative`, `array_derive`, exception text and cross-references. I compared the operands and the branch reached, including historical runs where symptoms differed.

### Matches

- **#21655, duplicate of example 4.** The comments identify an uncalled function and numerical derivatives. With `f = Function('f')`, I got `1` for `diff(f, x)` and `0` for `diff(diff(f, x), x)` on 1.8 and master. The first call passed `x` as `self` with no variables. This is the scalar version of the same unintended self-derivative. I reconstructed the calls from the text because the screenshot was unavailable. For 1.8 under Python 3.13 I substituted pip's vendored `packaging.version.Version` for missing `distutils.version.LooseVersion` in three import sites.
- **#23144, duplicate of example 4 for the bare calls.** On 1.9 and master, `f.diff(x)` and `f.diff(x, x)` both returned `1`. I observed `self=x` with `()` and `(x,)` respectively. Likewise `f.diff(x, 2)` passed only `(2,)` as variables and raised `ValueError`. The separate Sage integer regression discussed there is excluded.
- **#16282, same cause in comment 473620979 only.** I reproduced the comment's `dsolve` detection error. The traced `f.diff(x)` became `1`, leaving `1 - 2*cos(x)*cos(f(x))` without a derivative. With `f(x).diff(x)`, `_preprocess` detected `f(x)`. The reported symptom in the comment is a downstream solver error. The opening ODE examples already call `f(x)`.
- **#28640, same cause at the array evaluator boundary.** Its general complaint is that an unsupported array derivative raises through `_matrix_derivative` instead of remaining formal. I reproduced this with `Determinant(X**j).diff(X)` on `85675780fc`, where the generic `MatrixExpr` rule raised and the exception escaped the same `array_derive` call. On master that example evaluates to `(j*Determinant(X**j))*X.T**(-1)`. The report covers the wider failure to handle unsupported derivatives. The determinant example itself never relied on the `Function` shape check.
- **#30900, same cause in E4-19.** I ran `exp(X).diff(X)` on `6134f599e1` and master. Both reached the same `Function` shape check as example 5. The matrix exponential is a defined matrix function with its own derivative semantics. Handling undefined functions alone would leave this case open.
- **#30902, duplicate of example 5 in item 16.** With the report's 2×2 `X`, `Function('f')(X).diff(X)` hit line 80 on master. I also reproduced it with 3×3 `X` on the cited `6134f599e1`. This is the same undefined function applied directly to its matrix variable. The item's `exp(X)` also hits that guard. I excluded its other examples from the duplicate designation. For instance, the sum raised in the generic `Expr` rule and the variable matrix powers in the `MatPow` rule.

### Considered and excluded

- **#26950** is an especially close input match. Its comment's `n`×1 matrix symbol now triggers example 5 with both `f(v).diff(v)` and `f(v).diff()`. On 1.13.1 I reproduced the two **reported** outcomes. The explicit-variable call used the generic `Expr` rule returning `ZeroArray(*x.shape)` unconditionally. The omitted-variable call used `Function._eval_derivative` and failed multiplying a noncommutative scalar in `MatMul`. Neither reported failure came from the current shape check.
- **#13802** passed the bare class into `Derivative` and tried to use a property as a set. Its traceback predates the wrapper delegation introduced in `03ffa11604`. **#27163** passed the class directly to `Derivative` and failed later in `.has`. Direct construction now rejects it. **#4787** is a broader design discussion about representing functions as objects.
- **#24229, #25644 problem 2 and #27995** differentiate functions of explicit matrices by a scalar component. I traced `Derivative(f(p), x).doit()`, `Derivative(f(2*x, 3*y, 4*p), x).doit()` and `f(p).diff(x)` with `p = Matrix([x, y, z])`. They used the scalar `Function._eval_derivative` path, outside the failing array rule.
- **#28618** has a scalar determinant argument. I obtained `X.T**(-1)` for `log(X.det()).diff(X)`. **#28708** concerns unevaluated matrix powers. I reproduced its old exceptions in the generic matrix rule on `85675780fc`. Both substituted exponents 0 and −1 now evaluate. **#30900 E4-24** differentiates `exp(x*X)` by a scalar and raised in `MatMul` in my run.
- **#21591** asks for vector-valued functions and uses elementwise application. **#23221** asks for a matrix depending on a scalar. **#26561, #26585 and #27406** report zero derivatives of sums of scalar matrix expressions. None reports either a bare function taking the variable as receiver or a dependent matrix argument reaching the scalar chain rule.

I did not search mpmath or discussions, retrieve linked images, run Sage, or check every release or unrelated item in the large review issues. I stopped the separate full solve of the corrected #16282 equation after it ran long and checked function detection directly. I did not test general matrix chain rules, higher matrix derivatives or the full SymPy test suite.
