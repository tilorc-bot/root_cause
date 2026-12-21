"""Compare declared operator results with the values returned by SymPy."""

from inspect import signature, unwrap
from operator import add, mul, sub
from typing import TYPE_CHECKING, Any, get_overloads, get_type_hints

from sympy import Expr, Matrix, MatrixBase, MatrixExpr, MatrixSymbol, SparseMatrix, Symbol

M = Matrix([[1, 2], [3, 4]])
X = MatrixSymbol("X", 2, 2)

# Also expose the original expressions to anyone running a static checker.
if TYPE_CHECKING:
    from typing import reveal_type

    reveal_type(M + X)
    reveal_type(X + M)
    reveal_type(M - X)
    reveal_type(X - M)
    reveal_type(M * X)
    reveal_type(X * M)
    reveal_type(X + X)
    reveal_type(X - X)
    reveal_type(X * X)


def declared_result(receiver, method, other):
    """Find the first applicable typed signature for these concrete operands."""
    func = unwrap(getattr(type(receiver), method))
    # matrixbase.py defines these names only under TYPE_CHECKING.
    # Tmat is bounded by MatrixBase. For identical operand classes it
    # binds to that class, otherwise use the bound for compatibility.
    aliases = dict(Self=type(receiver), SExpr=Expr | complex, Expr=Expr,
                   MatrixExpr=MatrixExpr, MatrixBase=MatrixBase,
                   Tmat=type(receiver) if type(receiver) is type(other) else MatrixBase)
    for candidate in get_overloads(func) or [func]:
        hints = get_type_hints(candidate, localns=aliases)
        param = list(signature(candidate).parameters)[1]
        arg = hints.get(param, Any)
        result = hints.get("return", Any)
        if arg is not Any and isinstance(other, arg) and result is not Any:
            return result
    return None


def check(label, left, op, right):
    name = f"typed {label}"
    try:
        value = op(left, right)
        # Check coverage by the direct and reflected signatures. This
        # does not attempt to infer types from unannotated function bodies.
        method = f"__{op.__name__}__"
        declared = declared_result(left, method, right)
        if declared is None and type(left) is not type(right):
            method = f"__r{op.__name__}__"
            declared = declared_result(right, method, left)
        if declared is not None and isinstance(value, declared):
            print(f"OK [{name}]")
            return True
        if declared is None:
            detail = "no matching signature with a declared result"
        else:
            detail = f"{method} declares {getattr(declared, '__name__', declared)}"
        print(f"BUG [{name}] wrong-result: {detail}, expected a type covering {type(value).__name__}")
    except Exception as exc:
        detail = " ".join(f"{type(exc).__name__}: {exc}".split())
        print(f"BUG [{name}] exception: {detail[:500]}")
    return False


S = SparseMatrix(M)
t = Symbol("t")
cases = [
    ("M + X", M, add, X),
    ("X + M", X, add, M),
    ("M - X", M, sub, X),
    ("X - M", X, sub, M),
    ("M * X", M, mul, X),
    ("X * M", X, mul, M),
    ("X + X", X, add, X),
    ("X - X", X, sub, X),
    ("X * X", X, mul, X),
    ("sparse + X", S, add, X),
    ("sparse * X", S, mul, X),
    ("X.T * M", X.T, mul, M),
    ("M + M", M, add, M),
    ("M - M", M, sub, M),
    ("M * M", M, mul, M),
    ("M * scalar symbol", M, mul, t),
    ("scalar symbol * M", t, mul, M),
]
results = [check(*case) for case in cases]
raise SystemExit(0 if all(results) else 1)
