"""Independent examples from gh-30902. Run with a local SymPy checkout."""
from itertools import product
import signal
import time
import warnings

import sympy as sp
from sympy import (
    Abs, Adjoint, Array, Derivative, Determinant, DiagMatrix, DiagonalMatrix,
    Function, FunctionMatrix, HadamardPower, HadamardProduct, Identity,
    ImmutableMatrix, Integral, Inverse, KroneckerDelta, KroneckerProduct,
    Lambda, MatPow, MatrixSlice, MatrixSymbol, Max, Piecewise, S, Sum, Trace,
    ZeroMatrix, cos, count_ops, cse, det, diag, exp, eye, log, permutedims,
    sign, sin, sqrt, srepr, symbols, tensorcontraction, tensordiagonal,
    tensorproduct, zeros,
)
from sympy.matrices.expressions.applyfunc import ElementwiseApplyFunction
from sympy.matrices.expressions.special import MatrixUnit
from sympy.tensor.array.expressions import (
    ArrayAdd, ArrayContraction, ArrayDiagonal, ArrayElementwiseApplyFunc,
    ArraySymbol, ArrayTensorProduct, PermuteDims, Reshape, ZeroArray,
    array_derive, convert_array_to_indexed, convert_array_to_matrix,
    convert_matrix_to_array,
)
from sympy.tensor.array.expressions.array_expressions import ArraySum

warnings.simplefilter("ignore", sp.utilities.exceptions.SymPyDeprecationWarning)
failed = False
deadline = time.monotonic() + 50


class TimedOut(BaseException):
    pass


def interrupt(*args):
    raise TimedOut()


signal.signal(signal.SIGALRM, interrupt)


def short(value):
    s = " ".join(str(value).split())
    return s if len(s) <= 200 else s[:197] + "..."


def difference(got, expected):
    if got != expected:
        if short(got) == short(expected):
            return (f"gave {type(got).__name__} {short(got)}, "
                    f"expected {type(expected).__name__} {short(expected)}")
        return f"gave {short(got)}, expected {short(expected)}"


def check(item, label, compute, expected, compare=difference):
    global failed
    group = f"item {item}" if isinstance(item, int) else item
    name = f"{group}: {label}"
    try:
        seconds = min(18, deadline - time.monotonic())
        if seconds <= 0:
            raise TimedOut()
        signal.setitimer(signal.ITIMER_REAL, seconds)
        result = compute()
        error = compare(result, expected)
        if error:
            error = "wrong-result: " + error
    except TimedOut:
        error = "timeout: exceeded check or script time limit"
    except Exception as exc:
        error = f"exception: {type(exc).__name__}"
        if str(exc).strip():
            error += ": " + short(exc)
    finally:
        signal.setitimer(signal.ITIMER_REAL, 0)
    if error:
        failed = True
        print(f"BUG [{name}] {error[:500]}")
    else:
        print(f"OK [{name}]")


def explicit(expr):
    return expr.as_explicit() if hasattr(expr, "as_explicit") else expr


def components(expr):
    """Expand scalar traces and determinants too, including inside powers."""
    expr = explicit(expr)
    if hasattr(expr, "atoms"):
        subs = {q: q.arg.as_explicit().det() for q in expr.atoms(Determinant)}
        subs.update({q: q.as_explicit() for q in expr.atoms(Trace)})
        if subs:
            expr = expr.xreplace(subs)
    return expr


def indices(shape):
    return product(*(range(int(n)) for n in shape))


def entry(obj, index):
    return obj[index] if index else obj


def partials(expr, var):
    """Differentiate scalar entries. Variable axes come first (derive_by_array)."""
    f, z = components(expr), explicit(var)
    fs, zs = tuple(getattr(f, "shape", ())), tuple(getattr(z, "shape", ()))
    values = [entry(f, ij).diff(entry(z, kl)) for kl in indices(zs) for ij in indices(fs)]
    return Array(values, zs + fs) if zs + fs else values[0]


def values(got, expected):
    """Compare in axis order, allowing matrix recognition to drop unit axes."""
    if isinstance(got, Derivative):
        return f"left {short(got)} unevaluated, expected {short(expected)}"
    got, expected = components(got), components(expected)
    gs, es = (tuple(getattr(obj, "shape", ())) for obj in (got, expected))
    if tuple(q for q in gs if q != 1) != tuple(q for q in es if q != 1):
        return f"gave shape {gs}, expected {es} up to singleton axes ({short(got)})"
    for p, q in zip(indices(gs), indices(es)):
        g, e = entry(got, p), entry(expected, q)
        if g != e and (g-e).expand() != 0 and sp.cancel(g-e) != 0:
            return f"at {p} gave {short(g)}, expected {short(e)}"


def value(item, label, compute, expected):
    check(item, label, compute, expected, values)


def gradient(item, label, expr, var, compute=None, *, formal=False):
    # Some operations have no closed-form rule. A preserved Derivative is
    # valid in those cases. Check both its operands and its dimensions.
    def compare(got, unused):
        if formal and isinstance(got, Derivative):
            shape = tuple(getattr(var, "shape", ())) + tuple(getattr(expr, "shape", ()))
            return difference((got.expr, got.variables, getattr(got, 'shape', ())),
                              (expr, (var,), shape))
        return values(got, partials(expr, var))
    check(item, label, compute or (lambda: expr.diff(var)), None, compare)


def roundtrip(expr):
    return convert_array_to_matrix(convert_matrix_to_array(expr))


def array_diff(expr, var):
    return array_derive(convert_matrix_to_array(expr), var)


X, A, B, C, D, E, G, M, N, Y = [MatrixSymbol(r, 2, 2) for r in "XABCDEGMNY"]
a, b = [MatrixSymbol(r, 2, 1) for r in "ab"]
v, w = [MatrixSymbol(r, 3, 1) for r in "vw"]
x, s, k, i, j, t, n, d = symbols("x s k i j t n d")
R = MatrixSymbol("R", 3, 2)
U = MatrixSymbol("U", 2, 3)
X1 = MatrixSymbol("X1", 1, 1)
X3 = MatrixSymbol("X3", 3, 3)
A2 = ArraySymbol("A2", (2, 2))
A3, B3 = [ArraySymbol(r, (2, 2, 2)) for r in ("A3", "B3")]
H = HadamardProduct
TP = ArrayTensorProduct
to_matrix = convert_array_to_matrix
to_array = convert_matrix_to_array

# 1. Tr(H*C) = sum_ij H_ij C_ji. A symmetric C would mask the error.
hprod = H(C*D, G)*E
value(1, "Hadamard then matrix product", lambda: roundtrip(hprod), hprod)
value(1, "before conversion back", lambda: to_array(hprod), hprod)
value(1, "rectangular factors", lambda: roundtrip(H(R*D, R)*E), H(R*D, R)*E)
value(1, "no trailing matrix", lambda: roundtrip(H(C*D, G)), H(C*D, G))
htrace = Trace(H(A*X, B*X)*C)
gradient(1, "trace gradient", htrace, X)
# With A=B=I and C_10=1 as its only nonzero entry the trace is X_01**2.
check(1, "single off-diagonal weight",
      lambda: htrace.diff(X).as_explicit()[0, 1].subs(
          {A: eye(2), B: eye(2), C: ImmutableMatrix([[0, 0], [1, 0]])}).doit(),
      2*X[0, 1])
gradient(1, "trace array stage", htrace, X, lambda: array_diff(htrace, X))
gradient(1, "trace via Derivative.doit", htrace, X, lambda: Derivative(htrace, X).doit())
gradient(1, "symmetric trace weight", Trace(H(A*X, B*X)*(C+C.T)), X)

shifted = X.applyfunc(lambda z: exp(z + 1))
check(2, "shifted exponential entry", lambda: shifted.diff(X).as_explicit()[0, 0, 0, 0],
      exp(X[0, 0] + 1))
gradient(2, "shifted sine scalar variable", (s*X).applyfunc(lambda z: sin(z+1)), s)
gradient(2, "scaled sine", X.applyfunc(lambda z: sin(2*z)), X)
gradient(2, "symbolic shift", X.applyfunc(lambda z: exp(z+s)), X)
gradient(2, "nested applyfunc", shifted.applyfunc(sin), X)
gradient(2, "matrix rule", shifted, X, lambda: array_derive(shifted, X))
gradient(2, "array rule", shifted, X, lambda: array_diff(shifted, X))

gradient(3, "trace exponent on Hadamard power", HadamardPower(X, Trace(X)), X)
check(3, "off-diagonal base and diagonal variable",
      lambda: HadamardPower(X, Trace(X)).diff(X).as_explicit()[0, 0, 0, 1],
      X[0, 1]**Trace(X)*log(X[0, 1]))
gradient(3, "trace exponent on bilinear form", MatPow(a.T*X*b, Trace(X)), X)
gradient(3, "lambda captures a matrix entry", X.applyfunc(lambda z: z**2*X[0, 0]), X)
check(3, "captured coefficient only",
      lambda: X.applyfunc(lambda z: z**2*X[0, 0]).diff(X).as_explicit()[0, 0, 1, 1],
      X[1, 1]**2)
gradient(3, "independent lambda coefficient", X.applyfunc(lambda z: z**2*A[0, 0]), X)
gradient(3, "constant Hadamard exponent", HadamardPower(X, 2), X)

# A sum over an integer index cannot end half a step from its start.
# At X=diag(1,4), the differential H of sqrt solves D*H+H*D=dX,
# with D=diag(1,2). In particular d sqrt(X)[0,1] / d X[0,1] = 1/3.
root = MatPow(X, S.Half)


def root_test(action):
    result = root.diff(X)
    if action == "doit":
        result = result.doit()
    if isinstance(result, Derivative):
        return result
    if action == "explicit":
        return explicit(result)[0, 1, 0, 1].subs(X, diag(1, 4)).doit()
    return result if isinstance(result, Sum) else result.shape


for action in ("diff", "doit", "explicit"):
    check(4, f"square root {action}", lambda: root_test(action),
          (Derivative(root, X), S.One/3 if action == "explicit" else (2,)*4),
          lambda got, allowed: None if got in allowed else
          f"gave {short(got)}, expected a valid square root derivative or formal Derivative")
m = symbols("m", integer=True, positive=True)
value(4, "positive integer power at two", lambda: MatPow(X, m).diff(X).subs(m, 2),
      partials(X**2, X))

# 5. A linear map has a zero second derivative, retaining all six axes.
check(5, "linear second derivative shape", lambda: (X*A).diff(X, 2).shape, (2,)*6)
check(5, "scalar then matrix shape", lambda: X.diff(s, X).shape, (2,)*4)
check(5, "matrix then scalar shape", lambda: X.diff(X, s).shape, (2,)*4)
check(5, "zero matrix second derivative shape",
      lambda: ZeroMatrix(2, 2).diff(X, 2).shape, (2,)*6)
# The single call orders variable axes as listed in ArrayDerivative.shape.
value(5, "joint X and A", lambda: (X*A).diff(X, A), partials(partials(X*A, A), X))
value(5, "successive X then A", lambda: (X*A).diff(X).diff(A),
      partials(partials(X*A, X), A))
value(5, "successive X then scalar", lambda: (x*X*A).diff(X).diff(x), partials(X*A, X))
value(5, "array derivative of first derivative", lambda: array_derive((X*A).diff(X), A),
      partials(partials(X*A, X), A))

square = (3-Trace(A))**2
gradient(6, "square of difference", square, A)
gradient(6, "square of sum", (Trace(A)+1)**2, A)
gradient(6, "reciprocal", 1/(1+Trace(A)), A)
gradient(6, "shifted norm", sqrt(1+Trace(A.T*A)), A)
gradient(6, "square times matrix", (1+Trace(A))**2*A, A)
gradient(6, "unconverted square", square, A, lambda: array_derive(square, A))
for label, expr in (("square of sum", (Trace(A)+1)**2), ("reciprocal", 1/(1+Trace(A))),
                    ("norm", sqrt(1+Trace(A.T*A)))):
    gradient(6, "unconverted "+label, expr, A, lambda: array_derive(expr, A))
gradient(6, "unshifted square", Trace(A)**2, A)

# test_issue_17229 specifies a matrix of partial gradients for MatrixBase.diff.
row = ImmutableMatrix([[X[0, 0], 1]])
check(7, "mixed explicit row", lambda: row.diff(X), ImmutableMatrix([[MatrixUnit(2, 2, 0, 0), ZeroMatrix(2, 2)]]))
check(7, "component matrix", lambda: ImmutableMatrix(X).diff(X),
      ImmutableMatrix(2, 2, lambda p, q: MatrixUnit(2, 2, p, q)))
check(7, "array rule retains row axis", lambda: array_derive(row, X).shape, (2, 2, 1, 2))
gradient(7, "array rule on row", row, X, lambda: array_derive(row, X))
entries = Array([X[0, 0], X[1, 1]])
gradient(7, "array of entries", entries, X, formal=True)
gradient(7, "array rule on entries", entries, X, lambda: array_derive(entries, X))

# Rank bounds force the two Gram determinants to vanish identically.
singular = ImmutableMatrix([[2, 1], [1, S.Half]])
value(8, "constant singular factor", lambda: (Determinant(singular)*Trace(X)).diff(X), zeros(2))
gram = det(U.T*U)
value(8, "wide Gram gradient at full row rank",
      lambda: gram.diff(U).subs(U, ImmutableMatrix([[1, 0, 1], [0, 1, 2]])).doit(), zeros(2, 3))
value(8, "outer product determinant", lambda: Determinant(v*v.T).diff(v).as_explicit(), zeros(3, 1))
value(8, "diagonal determinant", lambda: det(DiagonalMatrix(X)).diff(X), diag(X[1, 1], X[0, 0]))
value(8, "explicit DiagonalMatrix", lambda: DiagonalMatrix(ImmutableMatrix(X)).as_explicit(),
      diag(X[0, 0], X[1, 1]))
gradient(8, "square determinant", det(X), X)

for label, expr in (("left sum", Trace((A+B)*C)), ("right sum", Trace(A*(B+C))),
                    ("sum with exponential", Trace((A+B)*C.applyfunc(exp)))):
    value(9, label + " round trip", lambda: roundtrip(expr).doit(), expr)
    check(9, label + " printing", lambda: bool(str(roundtrip(expr))), True)

cg = to_array(C*D*A*B)
value(10, "docstring before sorting", lambda: cg, C*D*A*B)
value(10, "docstring after sorting", lambda: cg.sort_args_by_name(), C*D*A*B)
check(10, "rectangular free axes", lambda: to_array(R*D*A*B).sort_args_by_name().shape, (3, 2))
value(10, "already ordered factors", lambda: to_array(A*B).sort_args_by_name(), A*B)

# 11. A sum or scalar multiple preserves the shape of an array.
check(11, "symbolic bounds", lambda: getattr(ArraySum(A2, (i, 0, n)).doit(), "shape", None), (2, 2))
check(11, "numeric bounds", lambda: ArraySum(A2, (i, 0, 2)).doit().shape, (2, 2))
check(11, "plain sum in tensor product", lambda: TP(A3+B3, N).shape, (2,)*5)
check(11, "ArrayAdd in tensor product", lambda: TP(ArrayAdd(A3, B3), N).shape, (2,)*5)
check(11, "plain multiple under sine", lambda: ArrayElementwiseApplyFunc(sin, 2*A3).shape, (2,)*3)
check(11, "multiple in summand", lambda: ArraySum(i*A2, (i, 0, 2)).shape, (2, 2))
check(11, "array sum printer", lambda: str(ArraySum(A2, (i, 0, n))).split("(")[0], "ArraySum")
check(11, "positive rank scalar flag", lambda: TP(A, B).is_scalar, False)
check(11, "trace commutativity", lambda: ArrayContraction(A, (0, 1)).is_commutative, True)

T3 = ArraySymbol("T3", (1, 1, 3))
T = MatrixSymbol("T", 2, 2)
S123 = ArraySymbol("S123", (1, 2, 3))
paired = TP(X1, T, S123, Identity(1).applyfunc(exp))
check(12, "rank three neighbor", lambda: tuple(q for q in to_matrix(TP(T3, X1)).shape if q != 1), (3,))
value(12, "preserve tensor factor order", lambda: to_matrix(paired), paired)
# Equal nontrivial shapes make a swap invisible to a shape-only check.
paired_equal = TP(X1, U, S123, Identity(1).applyfunc(exp))
check(12, "equal shapes unequal entries",
      lambda: explicit(to_matrix(paired_equal)).reshape(2, 3, 2, 3)[0, 0, 1, 2].doit(),
      X1[0, 0]*U[0, 0]*S123[0, 1, 2]*exp(1))
value(12, "matrix neighbor", lambda: to_matrix(TP(X1, T)), TP(X1, T))

# The explicit tensor operators require disjoint groups. Accept negative
# indices only if normalized to the corresponding axis from the end.
def axes(cls, arg, *groups):
    try:
        return cls(arg, *groups)
    except ValueError:
        return "ValueError"


def normalized(cls, expected):
    result = axes(cls, M, (-1, 0))
    return None if result == "ValueError" else values(result, expected)


for cls, name in ((ArrayContraction, "contraction"), (ArrayDiagonal, "diagonal")):
    ref = M[0, 0]+M[1, 1] if cls == ArrayContraction else Array([M[0, 0], M[1, 1]])
    check(13, name+" negative axis", lambda: normalized(cls, ref), None,
          lambda outcome, unused: outcome)
    check(13, name+" repeated axis", lambda: axes(cls, M, (0, 0)), "ValueError")
    check(13, name+" overlapping pairs", lambda: axes(cls, A3, (0, 1), (1, 2)), "ValueError")
    check(13, name+" out of bounds", lambda: axes(cls, M, (0, 5)), "ValueError")
    value(13, name+" valid pair", lambda: cls(M, (0, 1)), ref)

# No holomorphic derivative of Abs is assumed. Test the formal fdiff
# convention and a differentiable real restriction separately.
z = X[0, 0]
check(14, "matrix gradient per Abs.fdiff", lambda: Abs(z).diff(X), sign(z)*MatrixUnit(2, 2, 0, 0))
check(14, "unrestricted scalar derivative", lambda: Abs(z).diff(z),
      Abs(x).diff(x).xreplace({x: z}))
real = symbols("r", real=True)
check(14, "real restriction", lambda: Abs(z).diff(X).as_explicit()[0, 0].subs(z, real),
      Abs(real).diff(real))

gradient(15, "Hadamard determinant", det(H(X, A)), X)
gradient(15, "Hadamard inverse", Inverse(H(X, Y)), X)
gradient(15, "sine of Hadamard square", H(X, X).applyfunc(sin), X)
gradient(15, "DiagMatrix of vector product", DiagMatrix(H(v, w)), v)
gradient(15, "DiagonalMatrix of product", DiagonalMatrix(H(X, Y)), X)
gradient(15, "negative first power", MatPow(H(X, Y), -1), X)

# 16. Unsupported cases may stay unevaluated. For functions of an entire
# matrix there is no specified component rule, so test the formal result.
for label, expr in (("undefined function", Function("f")(X)), ("exponential", exp(X)),
                    ("trace exponent", MatPow(X, Trace(X))), ("entry exponent", MatPow(X, z))):
    check(16, label, lambda: expr.diff(X), Derivative(expr, X, evaluate=False))
summed = Sum(X[i, i], (i, 0, 1))
for label, expr in (("finite sum", summed), ("integral", Integral(z*t, t)),
                    ("maximum", Max(z, X[1, 1])),
                    ("piecewise", Piecewise((z, z > 0), (0, True))),
                    ("sine inside trace", Trace(H(X*B, C).applyfunc(sin)*D))):
    gradient(16, label, expr, X, formal=True)
value(16, "sum via Derivative.doit", lambda: Derivative(summed, X).doit(), eye(2))

gradient(17, "coefficient times trace times X", 2*k*Trace(X)*X, X)
value(17, "derivative of independent product", lambda: array_derive(2*k, X), zeros(2))
check(17, "canonical independent product", lambda: array_derive(2*k, X), ZeroArray(2, 2))
for power, sample in ((2*k, 1), (-k, -2), (k**2, 2), (k+1, 1)):
    # Specialize after differentiating, with a positive integral exponent.
    value(17, f"power {power}", lambda: MatPow(X, power).diff(X).subs(k, sample),
          partials(X**power.subs(k, sample), X))
gradient(17, "constant times trace", 2*Trace(X3), X3)
gradient(17, "scaled trace", 2*k*Trace(X3), X3)
gradient(17, "scaled square", 2*k*X3*X3, X3)
gradient("follow-up", "sine of square", (X3**2).applyfunc(sin), X3)
gradient("follow-up", "sine of matrix", X3.applyfunc(sin), X3)

gradient(18, "sum inside Hadamard trace", Trace(H(A+B, X)*C), X)
for label, expr in (("Hadamard trace", Trace(H(A+B, C))),
                    ("rectangular trace", Trace(R*(U+R.T)))):
    value(18, label, lambda: roundtrip(expr), expr)

vector_sine = (DiagMatrix(v)*w).applyfunc(sin)
gradient(19, "sine of diagonal product", vector_sine, v)
gradient(19, "array stage", vector_sine, v, lambda: array_diff(vector_sine, v))

S3 = ArraySymbol("S3", (3,))
vecsum = ArrayAdd(ArrayContraction(R, (1,)), S3)
swapped = PermuteDims(TP(A3, A), [1, 0, 2, 3, 4])
for label, expr in (
    ("one by one and vector", TP(X1, ArraySymbol("T1", (3,)))),
    ("diagonal of singleton pair", ArrayDiagonal(TP(X1, v), (0, 1))),
    ("contract after sine", ArrayContraction(ArrayElementwiseApplyFunc(Lambda(d, sin(d)), TP(A, B)), (1, 2))),
    ("sum with contracted matrix", vecsum),
    ("permuted rank three factor", swapped),
):
    value(20, label, lambda: to_matrix(expr), expr)
# Each first conversion below produces one of the problematic inputs above.
sum_source = ArrayAdd(ArrayContraction(TP(R, Identity(1)), (1,), (2, 3)), S3)
perm_source = TP(PermuteDims(A3, [1, 0, 2]), A)
for label, expr in (("sum", sum_source), ("permutation", perm_source)):
    value(20, "convert "+label+" once", lambda: to_matrix(expr), expr)
    value(20, "convert "+label+" twice", lambda: to_matrix(to_matrix(expr)), expr)

weights = ImmutableMatrix([[2, -1, 2], [2, 3, 3]])
kprod = KroneckerProduct(X1, B)*H(weights, U)
gradient(21, "one by one Kronecker factor", kprod, X1)
gradient(21, "array stage", kprod, X1, lambda: array_diff(kprod, X1))

two_products = H(A*X, B)*H(C, X)
value(22, "matrix to array", lambda: to_array(two_products), two_products)
gradient(22, "trace derivative", Trace(two_products), X)
value(22, "two simple products", lambda: to_array(H(A, B)*H(C, X)), H(A, B)*H(C, X))

data = ImmutableMatrix([[1, 2], [3, 4]])
value(23, "flatten substituted matrix", lambda: Reshape(M, (4,)).subs(M, data).doit(),
      Array([1, 2, 3, 4]))
value(23, "reshape trace", lambda: Reshape(ArrayContraction(M, (0, 1)), (1, 1)).as_explicit(),
      Array([[M[0, 0]+M[1, 1]]]))
value(23, "reshape scalar", lambda: Reshape(x, (1, 1)).as_explicit(), Array([[x]]))
value(23, "reshape explicit array", lambda: Reshape(Array(data), (4,)).doit(), Array([1, 2, 3, 4]))

mn = M.as_explicit()*N.as_explicit()
value(24, "trace of product", lambda: tensorcontraction(M*N, (0, 1)), mn.trace())
value(24, "trace of identity", lambda: tensorcontraction(Identity(2), (0, 1)), S(2))
value(24, "product diagonal", lambda: tensordiagonal(M*N, (0, 1)), Array([mn[0, 0], mn[1, 1]]))
value(24, "transpose product", lambda: permutedims(M*N, [1, 0]), mn.T)
value(24, "tensor product", lambda: tensorproduct(M*N, A), tensorproduct(mn, A.as_explicit()))
value(24, "trace of symbol", lambda: tensorcontraction(M, (0, 1)), M.as_explicit().trace())

dg = ArrayDiagonal(A3, (0,), (1, 2), allow_trivial_diags=True)
dg_b = ArrayDiagonal(B3, (0,), (1, 2), allow_trivial_diags=True)
check(25, "reconstruct", lambda: dg.func(*dg.args), dg)
check(25, "subs", lambda: dg.subs(A3, B3), dg_b)
check(25, "xreplace", lambda: dg.xreplace({A3: B3}), dg_b)
value(25, "original diagonal", lambda: dg, Array([[A3[p, q, q] for q in range(2)] for p in range(2)]))

check(26, "sum of matrix powers", lambda: ArraySum(M**i, (i, 0, n)).doit().shape, (2, 2))
value(26, "finite powers", lambda: ArraySum(M**i, (i, 0, 2)).doit(), Identity(2)+M+M**2)
nest = PermuteDims(ArrayContraction(TP(A, B, C), (1, 2)), [1, 0, 2, 3])
value(26, "nest with fixed last axis", lambda: nest.nest_permutation(), nest)

u = ArraySymbol("u", (3,))
Z = ArraySymbol("Z", (2, 2))
Z3 = ArraySymbol("Z3", (2, 3, 4))
check(27, "independent rank three variable",
      lambda: array_derive(ElementwiseApplyFunction(sin, A), Z3), ZeroArray(2, 3, 4, 2, 2))
value(27, "square of array entry", lambda: array_derive(u[0]**2, u), Array([2*u[0], 0, 0]))
value(27, "sine of array entry", lambda: array_derive(sin(u[0]), u), Array([cos(u[0]), 0, 0]))
check(27, "independent trace via array rule",
      lambda: array_derive(Trace(X*X), Z), ZeroArray(2, 2))


def core_array_variable():
    # Core diff explicitly limits the types of permissible variables.
    try:
        return Trace(X*X).diff(Z)
    except ValueError as exc:
        if not Z._diff_wrt and "Can't calculate derivative wrt" in str(exc):
            return "unsupported variable"
        raise


check(27, "core diff variable contract", core_array_variable, "unsupported variable",
      lambda got, allowed: None if got == allowed else values(got, zeros(2)))

offdiag = X[0, 1]
gradient(28, "determinant by entry", det(X), offdiag, formal=True)
gradient(28, "inverse by entry", Inverse(X), offdiag, formal=True)
gradient(28, "trace of inverse by entry", Trace(Inverse(X)), offdiag)
gradient(28, "inverse element by entry", (X**-1)[0, 0], offdiag)
gradient(28, "determinant by matrix", det(X), X)
value(28, "cofactor from array slice", lambda: components(array_derive(det(X), X))[0, 1],
      -X[1, 0])

# Matrix expressions documentation allows reduction of trivial dimensions.
gradient(29, "dot product", a.T*b, a)
gradient(29, "dot product with sine", a.applyfunc(sin).T*b, a)
gradient(29, "singleton sine", X1.applyfunc(sin), X1)
gradient(29, "singleton square", X1*X1, X1)
value(29, "quadratic Hessian", lambda: (a.T*A*a).diff(a, 2), A+A.T)

# test_array_derivative_construction explicitly allows an unevaluated
# derivative of independent MatrixSymbols, with all the variable axes.
for label, expr in (("independent symbol", Y), ("zero matrix", ZeroMatrix(2, 2)),
                    ("identity", Identity(2))):
    gradient(30, label, expr, X, formal=True)
check(30, "independent array rule", lambda: array_derive(Y, X), ZeroArray(2, 2, 2, 2))
gradient(30, "linear trace first derivative", Trace(A*X), X)
check(30, "linear trace second derivative", lambda: Trace(A*X).diff(X, 2).shape, (2,)*4)
check(30, "linear trace successive derivatives",
      lambda: Trace(A*X).diff(X).diff(X).shape, (2,)*4)
check(30, "joint and successive agree",
      lambda: Trace(A*X).diff(X, 2), Trace(A*X).diff(X).diff(X))

# Scalar rules missing from a class are a feature gap. Require a valid
# formal derivative or the componentwise result when a rule is available.
for label, expr in (
    ("Kronecker product", KroneckerProduct(x*A, B)),
    ("inverse", Inverse(x*A)),
    ("adjoint", Adjoint(x*A)),
    ("DiagMatrix", DiagMatrix(x*v)),
    ("DiagonalMatrix", DiagonalMatrix(x*X)),
    ("matrix slice", MatrixSlice(x*X, (0, 1), (0, 2))),
    ("function matrix", FunctionMatrix(2, 2, Lambda((i, j), x*i+j))),
):
    gradient(31, label+" by scalar", expr, x, formal=True)
gradient(31, "Kronecker product by matrix", KroneckerProduct(z*A, B), X)


def scalar_fallback():
    # The proposed private fallback in the report may itself be unsupported.
    from sympy.matrices.expressions.matexpr import _matrix_derivative
    try:
        return _matrix_derivative(KroneckerProduct(x*A, B), x)
    except NotImplementedError:
        return NotImplemented


check(31, "private scalar fallback if supported", scalar_fallback, KroneckerProduct(A, B),
      lambda got, ref: None if got is NotImplemented else values(got, ref))


def indexed(expr):
    return convert_array_to_indexed(expr, [i, j])


check(32, "scalar factor", lambda: indexed(TP(S.Half, A)), A[i, j]/2)
check(32, "matrix leaf", lambda: indexed(A), A[i, j])
check(32, "identity leaf", lambda: indexed(Identity(3)), KroneckerDelta(i, j, (0, 2)))
check(32, "array leaf", lambda: indexed(A2), A2[i, j])
check(32, "numeric identity entry", lambda: indexed(Identity(3)).subs({i: 0, j: 1}).doit(), 0)

# 33. A second evaluation should not be needed for a one-term sum.
def stable_sum(term):
    first = ArraySum(term, (i, 0, 0)).doit()
    return difference(first, first.doit())


for label, term in (("zero multiple", TP(i, M)), ("zeroth power", M**i)):
    check(33, label+" canonical form", lambda: stable_sum(term), None, lambda err, unused: err)

# Array expressions are documented to represent operations lazily.
# Compare the explicit value of each result, allowing a lazy representation.
arr = Array(data)
for label, expr, ref in (
    ("tensor product", TP(arr, arr), tensorproduct(arr, arr)),
    ("contraction", ArrayContraction(arr, (0, 1)), S(5)),
    ("diagonal", ArrayDiagonal(arr, (0, 1)), Array([1, 4])),
    ("permutation", PermuteDims(arr, [1, 0]), Array(data.T)),
    ("addition", ArrayAdd(arr, arr), 2*arr),
    ("elementwise function", ArrayElementwiseApplyFunc(sin, arr), arr.applyfunc(sin)),
    ("reshape", Reshape(arr, (4,)), Array([1, 2, 3, 4])),
):
    value(33, label+" with explicit arguments", lambda: expr.doit(), ref)

check(33, "composite tensor atom flag", lambda: TP(A, B).is_Atom, False)
check(33, "expand coefficient", lambda: TP((x+s)**2, A).expand(), TP(s**2+2*s*x+x**2, A))
check(33, "common subexpression in coefficients",
      lambda: [rhs for _, rhs in cse([TP(sin(x+s), A), TP(cos(x+s), B)])[0]], [x+s])
check(33, "count coefficient operations", lambda: count_ops(TP(sin(x+s), A)), 2)
check(33, "array slice shape", lambda: A3[:, 0, 0].shape, (2,))
check(33, "explicit array slice", lambda: A3.as_explicit()[:, 0, 0].shape, (2,))

# Printing documentation specifies eval(srepr(expr)) == expr. Only evaluate
# SymPy output for fixed expressions built here, with the public namespace.
def restore(expr):
    public = {key: getattr(sp, key) for key in sp.__all__}
    return eval(srepr(expr), {"__builtins__": {}}, public)


for label, expr in (("array derivative", Derivative(X*Y, X, evaluate=False)),
                    ("matrix symbol", X), ("scalar derivative", Derivative(sin(x), x))):
    check(34, label, lambda: restore(expr), expr)

# 35. Supply a deliberately false answer to the SymPy test helper. The
# correct Jacobian is diag(exp(x))*A.T, generically nonzero.
def verification_probe():
    from sympy.matrices.expressions.tests import test_derivatives as tests
    try:
        tests._check_derivative_with_explicit_matrix(
            tests.A*tests.x.applyfunc(exp), tests.x, ZeroMatrix(tests.k, tests.k))
    except AssertionError:
        return "rejected"
    return "accepted"


check(35, "explicit verification of false zero Jacobian", verification_probe, "rejected")
gradient(35, "matrix times vector exponential", A*a.applyfunc(exp), a)
check(35, "transpose in commented assertion",
      lambda: (A*a.applyfunc(exp)).diff(a).dummy_eq(DiagMatrix(a.applyfunc(exp))*A.T), True)
gradient(35, "sine vector inner product", a.applyfunc(sin).T*b, a)
gradient(35, "log of matrix product with sine", a.T*(A*X.applyfunc(sin)*B).applyfunc(log)*b, X)
gradient(35, "log of elementwise sine", a.T*X.applyfunc(sin).applyfunc(log)*b, X)
check(35, "identity trace factor", lambda: (Trace(Identity(2))/2).doit(), S.One)
check(35, "unit Hadamard exponent", lambda: HadamardPower(B, 1).doit(), B)

raise SystemExit(int(failed))
