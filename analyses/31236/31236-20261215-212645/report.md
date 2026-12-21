# Matrix arithmetic and its declared types

On SymPy `3de2294ddc`, the arithmetic succeeds. Here `M` is `Matrix([[1, 2], [3, 4]])`, `sparse` is `SparseMatrix(M)` and `X` is `MatrixSymbol("X", 2, 2)`. The declarations on the explicit matrix describe a narrower set of results than the runtime dispatch can produce. The symbolic matrix overrides leave both the operand and the result untyped. I ran `repro.py` against the clean tree and grouped its 12 failures below. The labels omit the common `typed` prefix.

| Checks | Runtime result | What the signature check finds |
| --- | --- | --- |
| `M * X`, `sparse * X` | `MatMul` | `MatrixBase.__mul__` promises the mutable receiver type |
| `X * M`, `X.T * M` | `MatMul` | The direct method is untyped and `MatrixBase.__rmul__` promises the mutable receiver type |
| `M + X`, `X + M`, `M - X`, `X - M`, `sparse + X` | `MatAdd` | The explicit method excludes `X` and the symbolic method has no typed signature |
| `X + X`, `X - X`, `X * X` | `MatMul`, `ZeroMatrix`, `MatPow`, respectively | Only the untyped `MatrixExpr` overrides apply |

## Why the symbolic methods run

I traced calls with `sys.setprofile`, recording the function wrapped by each `binary_op_wrapper`, its operand types and the operator bodies entered. The explicit dense and sparse matrices have priority 10.01 (`sympy/matrices/matrixbase.py`, line 130). `X` and `X.T` have priority 11.0 (`sympy/matrices/expressions/matexpr.py`, line 66). In `sympy/core/decorators.py`, `call_highest_priority` preserves the declared callable type at lines 83–84 but can delegate the entire operation at lines 113–118.

```python
if hasattr(other, '_op_priority'):
    if other._op_priority > self._op_priority:  # type: ignore
        f: Callable[[T1], T3] | None = getattr(other, method_name, None)
        if f is not None:
            return f(self)
return func(self, other)
```

For `M * X`, the wrapper on `MatrixBase.__mul__` called `MatrixExpr.__rmul__` without entering the explicit multiplication body. Calling `M.__mul__(X)` directly gave `MatMul`, while `inspect.unwrap(MatrixBase.__mul__)(M, X)` gave `NotImplemented`. For `M + X`, the wrapper called `MatrixExpr.__radd__` and produced `MatAdd`, while the unwrapped explicit method returned `NotImplemented`. For `M - X`, the trace showed delegation to `MatrixExpr.__rsub__`. The sparse cases followed the same route. For `X * M` and `X.T * M`, the trace went directly to `MatrixExpr.__mul__`. The script consults `M.__rmul__` for a declared result in those cases. Python never invoked it in either expression.

## Explicit matrix declarations

In `sympy/matrices/matrixbase.py`, the relevant aliases and selected overloads are at lines 110–112, 3082–3090 and 3310–3316.

```python
Tmat = TypeVar('Tmat', bound='MatrixBase')
SExpr = Expr | complex

@overload
def __mul__(self, other: SExpr) -> Self: ...
@overload
def __rmul__(self, other: SExpr) -> Self: ...
```

I checked class membership and inspected the overloads with `typing.get_overloads`. Both `MatrixSymbol` and `Transpose` inherit from `MatrixExpr`, which inherits from `Expr`. Neither `X` nor `X.T` is a `MatrixBase`, so the earlier explicit matrix overloads cannot match. Both satisfy `SExpr`, just as a scalar `Symbol` does. Here `Self` means `MutableDenseMatrix` or `MutableSparseMatrix`. The resulting `MatMul` is outside both classes.

To isolate that match, I temporarily restricted the last overload's `other` annotation to `Symbol` in memory and reran the unchanged script. Changing `__mul__` affected only `M * X` and `sparse * X`. The script now found no matching typed signature. Changing `__rmul__` had that effect only on `X * M` and `X.T * M`. Restoring each annotation restored the original output. Both scalar controls and all three operations between explicit matrices passed throughout. The trace showed those operations entering the explicit matrix bodies.

The corresponding addition and subtraction signatures at lines 3048, 3298, 3362 and 3366 have no `SExpr` alternative.

```python
def __add__(self: Tmat, other: Tmat) -> Tmat:
def __radd__(self, other: MatrixBase) -> MatrixBase:
def __rsub__(self, a: MatrixBase) -> MatrixBase: # type: ignore
def __sub__(self: Tmat, a: Tmat) -> Tmat:
```

Even the upper bound of `Tmat` excludes `X`. In both operand orders the only remaining candidate is on the symbolic side.

## Symbolic matrix declarations

In `sympy/matrices/expressions/matexpr.py`, the local `_sympifyit` decorator converts the other operand before calling the operator (lines 24–37).

```python
def _sympifyit(arg, retval=None):
    # This version of _sympifyit sympifies MutableMatrix objects
    def deco(func):
        @wraps(func)
        def __sympifyit_wrapper(a, b):
            try:
                b = _sympify(b)
                return func(a, b)
```

The operators at lines 108–141 use that decorator. Selected lines show the unannotated parameters and calls to `.doit()`.

```python
def __add__(self, other):
    return MatAdd(self, other).doit()
def __sub__(self, other):
    return MatAdd(self, -other).doit()
def __mul__(self, other):
    return MatMul(self, other).doit()

@_sympifyit('other', NotImplemented)
@call_highest_priority('__mul__')
def __rmul__(self, other):
    return MatMul(other, self).doit()
```

The trace showed the inner methods receiving `ImmutableDenseMatrix` or `ImmutableSparseMatrix` after sympification. I inspected all six direct and reflected methods on `MatrixSymbol`. They resolve to `MatrixExpr` overrides with no overloads and empty annotations even after unwrapping. The local decorator itself has no declared callable type. The annotations on `Expr` at `sympy/core/expr.py` lines 268–296 belong to different methods.

I temporarily assigned a deliberately broad test signature (`other: MatrixSymbol`, return `object`) to each unwrapped direct method in turn. Only the corresponding check with two symbolic operands changed to OK each time. This isolates missing metadata. I also called `.doit()` on `MatAdd(X, X)`, `MatAdd(X, -X)` and `MatMul(X, X)`. They became `2*X`, the zero matrix and `X**2`, explaining why the constructor names alone do not predict the result classes.

Neither Pyright nor mypy was installed. I verified the declarations and runtime paths only. The script cannot establish how either checker infers types through decorators, chooses reflected methods or produces the reported `Any`, `Unknown` or union types. I did not test other SymPy versions.

## Related issues

I found no other issue with evidence of the same cause. I searched both tracker copies' issue titles, bodies and comments for matrix names alongside typing terms, checker names and diagnostics, and separately for the qualified operator names and references to 31236. The direct reference in #31293 is a pull request.

- #30823 concerns the parameter of `MatrixBase.cross`. I ran its two-vector example and obtained `[-3, 6, -3]` as a column. The current signature accepts `MatrixBase | MatrixExpr`.
- #30830 concerns the overloads of `simplify`. Its example returned `Matrix([[1]])`. I inspected those overloads and found parameters for `Expr`, `Boolean`, `Set` and `Basic`, a separate restriction on the function argument.
- #27296 and #28078 involve scalar symbols. I checked `x * 2` and `x * x` for a scalar `Symbol`. Its multiplication method is `Expr.__mul__`, with a declared `Expr` result.
- #17945 discusses matrix indexing and alias typing, #23647 the chained `Matrix` alias, #27354 symbol creation and #28806 factorization arguments. None of those examples depends on these arithmetic signatures.
- #31008 concerns `cacheit` and `Pow` construction. #31653 concerns an untyped Smith decomposition function. Neither uses the matrix operator declarations at issue here.
- #27556 concerns a possibly missing list index, #27845 old annotation syntax and #26702 the representation of a union involving `Function`. #31069 concerns scalar `pow` and `Integer` calls. Each involves different code.
- #15665 concerns runtime construction of nested products. I obtained `MatMul` for `Mul(-1, Mul(X, Y))` with two matrix symbols. #30900's typing-related norm example concerns a changed runtime default.
- #23364, #27225 and #29382 mention reflected operators in runtime tracebacks for differentiation, rounding and linear programming respectively. Their failures occur during execution without consulting the annotations.

The mpmath issue #704 discusses access to its own matrix class for conversion and type checks. It does not use these operators.

I did not search separate discussions, external links or attachments, or rerun historical checker environments. I screened the remaining hits by title and relevant passages. I did not rerun unrelated tracebacks.
