# Why simplify accepts matrices that its overloads reject

Every declared input type of `sympy.simplify` is `Basic` or a subclass of it. Mutable dense and sparse matrices fall outside that hierarchy. At runtime, `simplify` converts them to immutable matrices that do belong to it. This accounts for both failures, `MutableDenseMatrix argument type` and `MutableSparseMatrix argument type`.

## Where the two paths diverge

At `3de2294ddc`, `sympy/simplify/simplify.py` lines 440–449 declare the following signatures.

```python
@overload
def simplify(expr: Expr, **kwargs) -> Expr: ...
@overload
def simplify(expr: Boolean, **kwargs) -> Boolean: ...
@overload
def simplify(expr: Set, **kwargs) -> Set: ...
@overload
def simplify(expr: Basic, **kwargs) -> Basic: ...

def simplify(expr, ratio=1.7, measure=count_ops, rational=False, inverse=False, doit=True, **kwargs):
```

Static overload resolution uses only the decorated signatures. The unannotated implementation provides no extra candidate. The call must match with the argument's original type, before any conversion in the function body.

`Matrix` and `SparseMatrix` name the mutable classes (`sympy/matrices/__init__.py`, lines 18–26). Both inherit from `MatrixBase`, which derives from `Printable` (matrixbase.py, line 126). Only the immutable pair also inherit through `ImmutableRepMatrix` to `MatrixExpr`, then `Expr` and `Basic` (immutable.py, lines 30, 86 and 144, and expressions/matexpr.py, line 40).

The implementation runs this conversion and dispatch in `sympy/simplify/simplify.py`, lines 617 and 628–630.

```python
    expr = sympify(expr, rational=rational)
    # ...
    _eval_simplify = getattr(expr, '_eval_simplify', None)
    if _eval_simplify is not None:
        return _eval_simplify(**kwargs)
```

For a mutable input, `sympify` searches the class hierarchy for a registered converter (`sympy/core/sympify.py`, lines 415–422). It finds this registration in `sympy/matrices/immutable.py`, lines 15–19.

```python
def sympify_matrix(arg):
    return arg.as_immutable()


sympify_converter[MatrixBase] = sympify_matrix
```

The converted matrix inherits `MatrixBase._eval_simplify` (`sympy/matrices/matrixbase.py`, lines 2862–2865), whose body is `return self.applyfunc(lambda x: x.simplify(**kwargs))`.

## Experiments

I ran the eight checks against the clean master tree. All four one-entry matrices simplified to `Matrix([[1]])`. I also traced the calls with `sys.settrace` and compared the original argument with the local `expr` immediately after line 617. I resolved the overloads with `typing.get_overloads` and `get_type_hints`, supplying the type-only imports `Boolean` and `Set`. All four signatures bound one positional argument with `inspect.signature(...).bind(arg)`. Checking the parameter classes with `issubclass` gave these results.

| Input class | Matching parameter types at entry | Receiver of `_eval_simplify` |
| --- | --- | --- |
| MutableDenseMatrix | none | ImmutableDenseMatrix |
| MutableSparseMatrix | none | ImmutableSparseMatrix |
| ImmutableDenseMatrix | Expr, Basic | same object |
| ImmutableSparseMatrix | Expr, Basic | same object |

The trace entered `sympify_matrix` only for the mutable inputs. Swapping each matrix for its equal counterpart with the opposite mutability reversed the match outcome and preserved the simplified value.

I ran the unchanged script in separate worktrees at `295626982f` and its child `42fc9d9d2f`. The parent had no overloads and an unannotated `expr`, which the script treats as `Any`. All eight checks passed. The child introduced the `Expr` and `Basic` overloads without changing the body of `simplify`. Exactly the two mutable argument checks began failing. The later `Boolean` and `Set` overloads in `c66711178d` also require subclasses of `Basic`.

Pyright and mypy were unavailable. I verified the declared parameter types directly. I did not test diagnostic wording, inferred return types or third-party matrix classes.

## Related issues

I found no other issue reporting the same failure. I searched SymPy issue titles, bodies and comments for combinations of `simplify`, matrix class names, typing terms, checker names and diagnostics such as `reportArgumentType`. I also searched for references to #30830 and #30834. The latter is a pull request for this issue.

- #27642 involves these same overloads. Sphinx displays four signatures regardless of which argument classes they accept.
- #30823 concerns the parameter of `MatrixBase.cross`. I ran its example on master and got the column vector `(-3, 6, -3)`. Its signature now admits `MatrixBase | MatrixExpr`. #31236 concerns arithmetic operator signatures for explicit matrices and `MatrixSymbol`. Neither example calls `simplify`.
- #23647 concerns mypy's treatment of a chained `Matrix` alias definition. Here the caller's concrete class is known. #28806 discusses general annotation coverage and matrix arguments to factorization functions.
- #14688 concerns the runtime change of class, which I also observed with `simplify(eye(2))`. That conversion already occurred before the overloads existed. #3479 asked about runtime support for simplifying matrices. #30900 includes runtime simplification failures for symbolic matrix expressions.
- #2647, #15381 and #22569 concern the in-place method. On the dense example I got `None` from `m.simplify()` and found `1` in `m[0, 0]`. That method has a separate signature and implementation.

I did not search mpmath, GitHub Discussions or image attachments, or reproduce the other issues in their original environments.
