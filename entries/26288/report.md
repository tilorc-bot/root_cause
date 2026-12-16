SymPy leaves the derivative of an independent matrix expression unevaluated because the matrix dispatcher returns `None` when the variable is absent. The two coefficient failures are separate. For the 3 × 1 column, `coeff` requests a first power that fails the square-matrix check before matching starts. For a product of sums, `expand` leaves a nested product that hides the factor from `coeff`.

## Independent vectors

This accounts for `derivatives: diff(X, Y)`, `derivatives: length 3` and `derivatives: a*X with respect to Y`. Each entry of the first vector is constant with respect to every entry of the second. Dropping the two singleton axes as in the matrix derivatives documentation gives an n × n zero matrix.

In `sympy/core/function.py`, `Derivative.__new__` explicitly skips the early zero result for a matrix variable (1465–1467).

```python
elif isinstance(v, MatrixExpr):
    zero = False
    break
```

In `sympy/tensor/array/array_derivatives.py`, `ArrayDerivative._dispatch_eval_derivative_n_times` sends two symbolic matrix expressions to `_call_derive_default` (124–125). Lines 78–82 make the decision solely on containment.

```python
def _call_derive_default(expr: Expr, v: Expr) -> Expr | None:
    if expr.has(v):
        return _matrix_derivative(expr, v)
    else:
        return None
```

The dispatcher propagates `None` at 131–132. Back in `Derivative.__new__` (1546–1566), the `if obj is None:` branch records `unhandled = variable_count[i:]`. The line `expr = Expr.__new__(cls, expr, *unhandled)` then constructs the unevaluated `ArrayDerivative`.

I wrapped `_call_derive_default` to record its arguments, containment test and return value on master at `3de2294ddc`. All three failures logged `False` and `None`. For `X+Y` and `a*X+b*Y` the same call logged `True` and returned `Identity(n)` and `b*Identity(n)` respectively. The latter path differentiates the whole sum. There is no inferred dependency between X and Y.

**Separate shape observation.** In a separate process I temporarily replaced `_call_derive_default` with a static method that passed both arguments unconditionally to `_matrix_derivative` in `sympy/matrices/expressions/matexpr.py` (550–553). Both the intermediate `array_derive(convert_matrix_to_array(expr), v)` and the final result were `ZeroArray(n, 1, n, 1)` for the two symbolic cases, with 3 replacing n for the concrete case. This isolates the unevaluated result to the earlier dispatch decision. It also shows why bypassing that decision alone did not produce the matrix in the checks.

In `sympy/tensor/array/expressions/from_array_to_matrix.py`, `convert_array_to_matrix` calls `_array2matrix` and then `_remove_trivial_dims` (734–736). The former's `ZeroArray` handler (238–243) says

```python
if get_ndim(expr) == 2:
    return ZeroMatrix(*expr.shape)
else:
    return expr
```

The latter uses its default `return expr, []` (425–426) for these zeros. I called both helpers separately and observed no axes removed. A rank-two `ZeroArray(n, n)` converted to `ZeroMatrix(n, n)`. The three original calls stop before conversion. The related test `test_matrix_derivative_trivial_cases` in `sympy/matrices/expressions/tests/test_derivatives.py` (105–108) explicitly expects `assert X.diff(A) == ArrayDerivative(X, A)` for two square symbols, with a TODO about representing a four-dimensional zero. Those operands have no singleton axes.

## Fixed-length coefficient

For `coefficients: length 3 after expand`, the traceback starts in `Expr.coeff` (`sympy/core/expr.py`, 1565) at `xe = xe**n`. Here `n` is the requested power, default 1. `MatrixExpr.__pow__` (`sympy/matrices/expressions/matexpr.py`, 151) executes `return MatPow(self, other).doit()`. In `sympy/matrices/expressions/matpow.py`, `MatPow.__new__` (17–18) checks the shape before `MatPow.doit` can reach `if exp == S.One: return base` (75–76).

```python
if base.is_square is False:
    raise NonSquareMatrixError("Power of non-square matrix %s" % base)
```

I measured `is_square` as `False` for shape (3, 1) and `None` for (n, 1), consistent with `MatrixExpr.is_square` (178–184). Both linear sums were unchanged by expansion. For length 3, direct `coeff(Y3)`, the call after expansion and `Y3**1` all raised at line 18. With symbolic length, the first power returned Y and both coefficient calls gave b. In a process-local experiment intercepting just the first power of Y3 and supplying Y3 as its value, the original coefficient call returned b.

## Coefficient after one expansion

For `expansion: Y coefficient after one expansion`, I traced `((a+b)*(X+Y)).expand()` with `sys.settrace`. In `sympy/core/mul.py`, `Mul._eval_expand_mul` uses the original product class, here `MatMul` (990, 1006–1013).

```python
plain = self.func(*plain)
# ...
terms = self.func._expandsums(sums)
args = []
for term in terms:
    t = self.func(plain, term)
    if t.is_Mul and any(a.is_Add for a in t.args) and deep:
        t = t._eval_expand_mul()
    args.append(t)
return Add(*args)
```

Both initial factors are sums. The empty list of plain factors becomes `MatMul()`, the generic identity. `Mul._expandsums` forms four terms and `added = Add(*terms)` (957–959) groups them into `(a+b)*X` and `(a+b)*Y`. The first call to `_eval_expand_mul` actually returns a clean sum. The repeated pass in `Expr.expand` (`sympy/core/expr.py`, 3751–3763) visits those individual products. For the Y term, expansion again groups a*Y and b*Y into one product. Constructing `t` with the identity now leaves `MatMul(MatMul(a+b, Y))`. `MatMul.__new__` (`sympy/matrices/expressions/matmul.py`, 43–52) defaults to `evaluate=False` and filters out the identity with `args = list(filter(lambda i: cls.identity != i, args))`. The outer one-argument product survives.

The final evaluation depends on the original receiver. `MatMul.expand` (139–141) ends with

```python
expanded = super(MatMul, self).expand(**kwargs)
return self._evaluate(expanded)
```

Its canonicalizer (472) is `canonicalize = exhaust(typed({MatMul: do_one(*rules)}))`. I passed the resulting **MatAdd** to `MatMul._evaluate` and both wrappers remained. A second expansion starts on `MatAdd` (`sympy/matrices/expressions/matadd.py`, 79–81). I saw the same nested sum before its final evaluation. Applying its `glom(matrix_of, factor_of, combine)` rule (113–119, 153) alone removed both wrappers. Each wrapper has coefficient 1 and its matrix part is the inner product, so `combine` returns that product.

This matters because `Expr.coeff` filters noncommutative sums by immediate factors (`sympy/core/expr.py`, 1620–1623).

```python
xargs = Mul.make_args(xe)
d = Add(*[i for i in Add.make_args(self.as_independent(xe)[1])
    if all(xi in Mul.make_args(i) for xi in xargs)])
rv = d.coeff(xe, right=right, _first=False)
```

After one expansion the dependent term's sole factor was the entire inner product. I observed `xargs == (Y,)` and `d == 0`. Rebuilding the sum with just the outer wrappers removed gave coefficient a+b, as did the second expansion. With `a*(X+Y)`, `plain` was a, the factors of the Y term were already a and Y, and one expansion sufficed.

## Related issues

I repeated the containment and return-value logging and the direct dispatch experiment above on the following reports. I count first derivatives of independent symbolic matrices left unevaluated as duplicates. I separate higher derivatives where the same branch interrupts a sequence of operations.

- **#28617, whole issue, duplicate.** With a 3 × 1 symbol a and a 3 × 3 symbol X, both `(a.T*a).diff(X)` and `sqrt(a.T*a).diff(X)` reached the same false containment test and returned unevaluated derivatives. Direct dispatch produced `ZeroArray(3, 3, 1, 1)` in each case. Both operands are still matrix expressions even though the quantity being differentiated is 1 × 1.
- **#30900, E4-30.** Using independent 2 × 2 symbols Z and X, `Z.diff(X)` and `Identity(2).diff(X)` are duplicates. Both logged `False` and `None`, and direct dispatch produced rank-four zeros. `Trace(X).diff(X, 2)` shares the cause. The first derivative was the identity, then the same branch declined its derivative and the whole second derivative stayed unevaluated. Direct dispatch gave a rank-four zero. The control `Trace(X*X).diff(X, 2)` reached the branch with `2*X.T`, which contains X, and evaluated.
- **#30902, item 30.** I reproduced the duplicate first derivatives with Y, `ZeroMatrix(2, 2)` and `Identity(2)` against X. All three logged the same `False` and `None` and yielded rank-four zeros on direct dispatch. The two second derivatives of `Trace(A*X)` share the cause. The failed call was on `A.T` in both runs. The single call with count 2 retained the original trace under the derivative, while chaining two calls retained only `A.T`. Both gave rank-four zeros on direct dispatch.
- **#30902, item 5, partial match.** `X.diff(X, s)` reached the same branch with a zero matrix and X, as did the first step of `ZeroMatrix(2, 2).diff(X, 2)`. Both stayed unevaluated. Bypassing the branch produced a rank-four zero for the mixed derivative but a rank-two zero for the repeated derivative, which still has the wrong rank. These share the failure to evaluate the independent step. The other examples involve additional dispatch behavior. In particular, `X.diff(s, X)` did not enter this helper and `(X*A).diff(X, 2)` entered it only with a true containment test.

### Candidates excluded

- **#19592** also differentiates independent objects, but they are explicit arrays. I reproduced the short zero vector with zero calls to `_call_derive_default`. **#24742** concerns a repeated explicit matrix type test in a different branch.
- **#14305, #15614, #16398 and #17229** discuss self-derivatives or derivatives involving the matrix's own entries. I got the identity for a column differentiated by itself and a permuted tensor product for a square symbol. **#10989** differentiates a linear sum containing each requested variable.
- **#17972** differentiates a product containing the variable inside an exponential. **#21062** mentions the same helper, but `(M*x).applyfunc(exp)` contains x and its derivative evaluated in my run. **#23423** has a dependent quadratic expression and returned an `ArrayAdd` in my run. **#24021, #26585 and #27406** concern scalar sums involving traces that depend on the variable. I got `2*A` for #27406. **#30970** concerns shapes inside the array rule for `OneArray`.
- **#23519** reported a list/set error in coefficient matching for square symbols. Its example returned `2*I + 2*M2` on master. **#19131** discusses validating a negative power of a zero matrix at construction. It does not involve a first power requested by coefficient extraction.
- **#9052 and #24697** also describe redundant products, but they arise in trace extraction and CSE. Both reported equalities held in my runs. **#10360** reported missing matrix expansion support. **#15444** reported a pretty-printer exception, and I could expand and pretty-print its four terms. **#19544** concerns cancellation after negation and now expanded to zero. **#25554** retained a matrix power after expansion in my run, a different operation from distributing sums. **#23520** concerns pulling a deterministic right factor through expectation. I found no matching issue for either coefficient failure.

### Scope and limits

I searched the local SymPy issue titles, bodies and comments for matrix derivatives and gradients, absent variables, example calls, dispatch names, zero arrays, coefficient calls, nonsquare powers, repeated expansion and nested matrix products. I screened the matches and ran selected examples on the supplied master. I did not search external links, image contents, mpmath or discussions, replay every hit, test older releases or run the full suite. The large coefficient expression from the comment was never supplied. The expansion trace covers the small reproducer in the catalogue.
