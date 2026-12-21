"""Independent checks for #30902. Numbers correspond to the issue's items."""
import signal
import sys
from itertools import product

import sympy
from sympy import (
    Abs, Adjoint, Array, Derivative, Determinant, DiagMatrix, DiagonalMatrix,
    Function, FunctionMatrix, HadamardPower, HadamardProduct, Identity,
    ImmutableMatrix, Integral, Inverse, KroneckerProduct, Lambda, MatPow,
    MatrixSymbol, Max, Piecewise, S, Sum, Trace, ZeroMatrix, cos, count_ops,
    cse, derive_by_array, det, diag, exp, eye, log, ones, permutedims, sign,
    sin, sqrt, srepr, symbols, tensorcontraction, tensordiagonal,
    tensorproduct, zeros,
)
from sympy.core.symbol import Str
from sympy.matrices.expressions.applyfunc import ElementwiseApplyFunction
from sympy.matrices.expressions.matexpr import _matrix_derivative
from sympy.matrices.expressions.special import MatrixUnit
from sympy.tensor.array.array_derivatives import ArrayDerivative
from sympy.tensor.array.expressions import (
    ArrayAdd, ArrayContraction, ArrayDiagonal, ArrayElementwiseApplyFunc,
    ArraySymbol, ArrayTensorProduct, PermuteDims, Reshape, ZeroArray,
    array_derive, convert_array_to_indexed, convert_array_to_matrix as matrix,
    convert_matrix_to_array as array,
)
from sympy.tensor.array.expressions.array_expressions import ArraySum


class Deadline(BaseException):
    pass


class Mismatch(Exception):
    pass


def expired(*args):
    raise Deadline


signal.signal(signal.SIGALRM, expired)
failed = False


def short(obj):
    s = ' '.join(str(obj).split())
    return s if len(s) <= 215 else s[:212] + '...'


def check(name, compute, expected, seconds=4):
    global failed
    signal.alarm(seconds)
    try:
        got = compute()
        if got == expected:
            print(f'OK [{name}]', flush=True)
            return
        if short(got) == short(expected):
            detail = (f'wrong-result: gave {type(got).__name__} {short(got)}, '
                      f'expected {type(expected).__name__} {short(expected)}')
        else:
            detail = f'wrong-result: gave {short(got)}, expected {short(expected)}'
    except Mismatch as exc:
        detail = f'wrong-result: {exc}'
    except Deadline:
        detail = f'timeout: exceeded {seconds} seconds'
    except Exception as exc:
        detail = f'exception: {type(exc).__name__}: {short(exc) or "no message"}'
    finally:
        signal.alarm(0)
    failed = True
    print(f'BUG [{name}] {detail[:500]}', flush=True)


def explicit(obj):
    if hasattr(obj, 'as_explicit'):
        obj = obj.as_explicit()
    # Scalar factors can still contain an unevaluated trace or determinant.
    refs = {}
    for op in obj.atoms(Trace, Determinant):
        arg = op.arg.as_explicit()
        refs[op] = arg.trace() if isinstance(op, Trace) else arg.det()
    return obj.xreplace(refs) if refs else obj


def entries(obj):
    obj = explicit(obj)
    if not hasattr(obj, 'shape'):
        return (), [obj]
    shape = tuple(obj.shape)
    return tuple(d for d in shape if d != 1), [
        obj[p] for p in product(*(range(d) for d in shape))]


def values(name, compute, expected, *, held=None, seconds=4):
    """Compare all components in order, allowing removal of length-one axes.

    Where evaluation is optional also accept the exact formal derivative.
    """
    def compare():
        got = compute()
        if held is not None and got == held:
            return 'match'
        if isinstance(got, Derivative):
            return got
        shape, actual = entries(got)
        want, reference = entries(expected)
        if shape != want:
            raise Mismatch(f'after dropping unit axes got shape {shape}, expected {want}')
        for idx, (left, right) in enumerate(zip(actual, reference)):
            if left != right and (left - right).expand() != 0:
                if (left - right).simplify() != 0:
                    raise Mismatch(f'flat entry {idx} gave {short(left)}, expected {short(right)}')
        return 'match'
    check(name, compare, 'match', seconds)


X, A, B, C, Y, D, G, M, N, P = [MatrixSymbol(c, 2, 2) for c in 'XABCYDGMNP']
a, b = [MatrixSymbol(c, 2, 1) for c in 'ab']
v, w = [MatrixSymbol(c, 3, 1) for c in 'vw']
R = MatrixSymbol('R', 3, 2)
H = MatrixSymbol('H', 2, 3)
x1 = MatrixSymbol('x1', 1, 1)
X3 = MatrixSymbol('X3', 3, 3)
A2 = ArraySymbol('A2', (2, 2))
A3, B3 = [ArraySymbol(c, (2, 2, 2)) for c in ('A3', 'B3')]
x, s, k, i, j, n, t, d = symbols('x s k i j n t d')
xe, ae, be, ce, ye = [m.as_explicit() for m in (X, A, B, C, Y)]
ve, we = v.as_explicit(), w.as_explicit()
hp = HadamardProduct


def dx(expr):
    # Only scalar entry derivatives are needed on the reference side.
    return derive_by_array(expr, xe)


def roundtrip(expr):
    return matrix(array(expr))


# The initial observations about array types can be checked on a matrix
# product and on a full contraction of commuting scalar entries.
check('00 rank two is nonscalar', lambda: array(A*B).is_scalar, False)
check('00 rank zero commutes', lambda: array(Trace(A)).is_commutative, True)
check('00 composite array is nonatomic', lambda: ArrayTensorProduct(A, B).is_Atom, False)


# 1. No symmetry assumptions on any factor.
for name, expr in [('square', hp(C*D, G)*A), ('rectangular', hp(C*H, H)*R),
                   ('plain factors', hp(C, G)*A)]:
    values('01 product round trip ' + name, lambda: roundtrip(expr), expr)
tr = Trace(hp(A*X, B*X)*C)
ref = dx(((ae*xe).multiply_elementwise(be*xe)*ce).trace())
values('01 trace array stage', lambda: array_derive(array(tr), X), ref)
values('01 trace diff', lambda: tr.diff(X), ref)
values('01 trace Derivative doit', lambda: Derivative(tr, X).doit(), ref)
point = {A: eye(2), B: eye(2), X: ones(2), C: ImmutableMatrix([[1, 2], [3, 4]])}
check('01 trace entry 01 at identity factors',
      lambda: tr.diff(X).as_explicit()[0, 1].xreplace(point).doit(), 6)
values('01 rectangular trace', lambda: Trace(hp(A*H, B*H)*R).diff(H),
       derive_by_array(((ae*H.as_explicit()).multiply_elementwise(
           be*H.as_explicit())*R.as_explicit()).trace(), H.as_explicit()))

# 2. Shifted and composed functions, including both differentiation routes.
check('02 shifted exponential entry',
      lambda: X.applyfunc(lambda z: exp(z+1)).diff(X).as_explicit()[0, 0, 0, 0],
      exp(X[0, 0]+1))
values('02 shifted sine scalar', lambda: (s*X).applyfunc(lambda z: sin(z+1)).diff(s),
       xe.applyfunc(lambda z: z*cos(s*z+1)))
for name, fn in [('shifted sine', lambda z: sin(z+1)),
                 ('variable shift', lambda z: exp(z+s)),
                 ('double angle', lambda z: sin(2*z))]:
    expr = X.applyfunc(fn)
    values('02 ' + name, lambda: expr.diff(X), dx(xe.applyfunc(fn)))
    values('02 array ' + name, lambda: array_derive(array(expr), X), dx(xe.applyfunc(fn)))
values('02 nested', lambda: X.applyfunc(sin).applyfunc(lambda z: exp(z+1)).diff(X),
       dx(xe.applyfunc(lambda z: exp(sin(z)+1))))

# 3. Vary an entry other than the base, isolating the parameter term.
# At this point the selected base is 3 and the exponent is 4.
sample = {X: ImmutableMatrix([[2, 3], [1, 2]]),
          a: ImmutableMatrix([1, 0]), b: ImmutableMatrix([0, 1])}


def at_sample(deriv, index):
    return explicit(deriv)[index].xreplace(sample).doit().expand()


power = HadamardPower(X, Trace(X))
scalar_power = MatPow(a.T*X*b, Trace(X))
body = X.applyfunc(lambda z: z**2*X[0, 0])
check('03 Hadamard exponent', lambda: at_sample(power.diff(X), (0, 0, 0, 1)), 81*log(3))
check('03 scalar matrix exponent', lambda: at_sample(scalar_power.diff(X), (0, 0)), 81*log(3))
check('03 captured entry', lambda: at_sample(body.diff(X), (0, 0, 0, 1)), 9)
check('03 captured entry direct array rule',
      lambda: at_sample(array_derive(body, X), (0, 0, 0, 1)), 9)
values('03 independent exponent', lambda: HadamardPower(X, 3).diff(X),
       dx(xe.applyfunc(lambda z: z**3)))
values('03 independent multiplier', lambda: X.applyfunc(lambda z: z**2*s).diff(X),
       dx(xe.applyfunc(lambda z: z**2*s)))

# 4. At diag(4, 9), d sqrt(X)[0,0] / d X[0,0] = 1/4.
root = MatPow(X, S.Half)


def root_test(action):
    out = root.diff(X)
    if action == 'doit':
        out = out.doit()
    if out == Derivative(root, X):
        return out
    if action == 'diff' and isinstance(out, ArraySum):
        if out.limits[0][2].is_integer is False:
            raise Mismatch(f'gave discrete sum with noninteger upper bound {out.limits[0][2]}')
    return explicit(out)[0, 0, 0, 0].subs(X, diag(4, 9)).doit()


for action in ['diff', 'doit', 'as_explicit']:
    values('04 square root ' + action, lambda: root_test(action), S.One/4,
           held=Derivative(root, X))
m = symbols('m', integer=True, positive=True)
values('04 symbolic positive integer at 2', lambda: MatPow(X, m).diff(X).subs(m, 2),
       dx(xe**2))
values('04 negative integer', lambda: MatPow(X, -1).diff(X), dx(xe.inv()))

# 5. A differentiation by a 2x2 variable adds two nontrivial axes.
check('05 repeated linear derivative', lambda: (X*A).diff(X, 2).shape, (2,)*6)
check('05 scalar then matrix', lambda: X.diff(s, X).shape, (2,)*4)
values('05 matrix then scalar', lambda: X.diff(X, s), Array.zeros(2, 2, 2, 2),
       held=Derivative(ZeroMatrix(2, 2), X))
# Each derive_by_array prepends axes. In a single diff call the variable
# groups occur in the order given by Derivative(...).shape.
mixed = derive_by_array(dx(xe*ae), ae)
values('05 mixed successive', lambda: (X*A).diff(X).diff(A), mixed,
       held=Derivative((X*A).diff(X), A))
values('05 mixed single call', lambda: (X*A).diff(X, A), permutedims(mixed, [2, 3, 0, 1, 4, 5]))
values('05 successive scalar', lambda: (x*X*A).diff(X).diff(x), dx(xe*ae),
       held=Derivative((x*X*A).diff(X), x))
check('05 successive scalar shape', lambda: getattr((x*X*A).diff(X).diff(x), 'shape', None),
      (2,)*4)
values('05 repeated constant', lambda: ZeroMatrix(2, 2).diff(X, 2), Array.zeros(*(2,)*6),
       held=Derivative(ZeroMatrix(2, 2), (X, 2)))

# 6. A formal derivative preserves the problem. A spurious zero does not.
for name, expr, ref in [
        ('minus', (3-Trace(A))**2, 2*(ae.trace()-3)*eye(2)),
        ('plus', (Trace(A)+1)**2, 2*(ae.trace()+1)*eye(2)),
        ('reciprocal', 1/(1+Trace(A)), -eye(2)/(1+ae.trace())**2),
        ('norm', sqrt(1+Trace(A.T*A)), ae/sqrt(1+(ae.T*ae).trace())),
        ('matrix factor', (1+Trace(A))**2*A, derive_by_array((1+ae.trace())**2*ae, ae)),
        ('no offset', Trace(A)**2, 2*ae.trace()*eye(2))]:
    values('06 trace ' + name, lambda: expr.diff(A), ref, held=Derivative(expr, A))
values('06 direct array rule', lambda: array_derive((3-Trace(A))**2, A),
       2*(ae.trace()-3)*eye(2))

# 7. Matrix of entry gradients is intentional in test_issue_17229.
row = ImmutableMatrix([[X[0, 0], 1]])
pair = Array([X[0, 0], X[1, 1]])
check('07 explicit row', lambda: row.diff(X), ImmutableMatrix([[MatrixUnit(2, 2, 0, 0), ZeroMatrix(2, 2)]]))
check('07 explicit matrix', lambda: ImmutableMatrix(X).diff(X),
      ImmutableMatrix(2, 2, lambda r, c: MatrixUnit(2, 2, r, c)))
check('07 array rule row', lambda: array_derive(row, X), dx(row))
check('07 array rule matrix', lambda: array_derive(ImmutableMatrix(X), X), dx(xe))
values('07 explicit array diff', lambda: pair.diff(X), dx(pair), held=Derivative(pair, X))
check('07 explicit array rule', lambda: array_derive(pair, X), dx(pair))

# 8. Both Gram matrices have rank below their size, identically.
singular = ImmutableMatrix([[2, 1], [1, S.Half]])
values('08 constant singular', lambda: (Determinant(singular)*Trace(X)).diff(X), zeros(2))
values('08 wide Gram determinant', lambda: det(H.T*H).diff(H), zeros(2, 3))
values('08 rank one determinant', lambda: Determinant(v*v.T).diff(v).as_explicit(), zeros(3, 1))
values('08 diagonal determinant', lambda: det(DiagonalMatrix(X)).diff(X), diag(X[1, 1], X[0, 0]))
values('08 explicit diagonal', lambda: DiagonalMatrix(xe).as_explicit(), diag(X[0, 0], X[1, 1]))
values('08 nonsingular constant', lambda: (Determinant(ImmutableMatrix.eye(2))*Trace(X)).diff(X), eye(2))

# 9. Test printing separately from taking the trace and evaluating it.
for label, inside in [('left', (A+B)*C), ('right', A*(B+C)),
                      ('elementwise', (A+B)*C.applyfunc(exp)), ('simple', A*C)]:
    tr = Trace(inside)
    ref = inside.as_explicit().trace()
    check('09 print ' + label, lambda: bool(str(roundtrip(tr))), True)
    values('09 trace ' + label, lambda: roundtrip(tr), ref)
    values('09 doit ' + label, lambda: roundtrip(tr).doit(), ref)

# 10. Sorting internal factors must preserve the order of free indices.
for name, expr in [('doc example', C*D*A*B), ('rectangular', R*D*A*B), ('ordered', A*B)]:
    check('10 sorted shape ' + name, lambda: array(expr).sort_args_by_name().shape, expr.shape)
    values('10 sorted entries ' + name, lambda: array(expr).sort_args_by_name(), expr)

# 11. Compare shapes with the dimensions implied by the operands.
check('11 addition', lambda: getattr(A3+B3, 'shape', None), (2,)*3)
check('11 multiplication', lambda: getattr(2*A3, 'shape', None), (2,)*3)
check('11 symbolic sum', lambda: getattr(ArraySum(A2, (i, 0, n)).doit(), 'shape', None), (2, 2))
check('11 concrete sum', lambda: ArraySum(A2, (i, 0, 2)).doit().shape, (2, 2))
check('11 tensor with addition', lambda: ArrayTensorProduct(A3+B3, N).shape, (2,)*5)
check('11 tensor with ArrayAdd', lambda: ArrayTensorProduct(ArrayAdd(A3, B3), N).shape, (2,)*5)
check('11 scaled argument', lambda: ArrayElementwiseApplyFunc(sin, 2*A3).shape, (2,)*3)
check('11 scaled summand', lambda: ArraySum(i*A2, (i, 0, 2)).shape, (2, 2))
# Sum is also the usual mathematical notation for an array-valued sum.
check('11 sum printer', lambda: str(ArraySum(A2, (i, 0, n))) in
      ('Sum(A2, (i, 0, n))', 'ArraySum(A2, (i, 0, n))'), True)

# 12. T and U have independent entries, so swapping them changes values
# even when the nontrivial dimensions happen to coincide.
T3 = ArraySymbol('T3', (1, 1, 3))
T = MatrixSymbol('T', 2, 3)
U = ArraySymbol('S123', (1, 2, 3))
small = ArrayTensorProduct(T3, x1)
swapped = ArrayTensorProduct(x1, T, U, Identity(1).applyfunc(exp))
values('12 singleton next to rank three', lambda: matrix(small), small)
values('12 order of remaining axes', lambda: matrix(swapped), swapped)


def axes(cls, obj, groups, normalized=None):
    try:
        result = cls(obj, *groups)
    except (ValueError, IndexError):
        return 'valid handling'
    if normalized is not None and result.as_explicit() == normalized:
        return 'valid handling'
    return f'accepted {groups} with shape {result.shape}'


# 13. Either normalize negative indices correctly or reject them.
for op, label, neg in [(ArrayContraction, 'contract', M[0, 0]+M[1, 1]),
                       (ArrayDiagonal, 'diagonal', Array([M[0, 0], M[1, 1]]))]:
    for case, obj, groups in [('negative', M, ((-1, 0),)), ('repeated', M, ((0, 0),)),
                              ('overlap', A3, ((0, 1), (1, 2))), ('out of range', M, ((0, 5),))]:
        check(f'13 {label} {case}', lambda: axes(op, obj, groups, neg if case == 'negative'
                                                 else None), 'valid handling')
values('13 positive axes', lambda: ArrayContraction(M, (0, 1)), M[0, 0]+M[1, 1])

# 14. Formal fdiff and unrestricted complex scalar differentiation have
# distinct conventions. On real inputs the ordinary derivative is sign.
z = X[0, 0]
values('14 formal Abs gradient', lambda: Abs(z).diff(X), diag(Abs(z).fdiff(), 0))
u0 = symbols('u0')
check('14 complex scalar Abs', lambda: Abs(z).diff(z), Abs(u0).diff(u0).xreplace({u0: z}))
r0 = symbols('r0', real=True)
check('14 real restriction', lambda: Abs(z).diff(X)[0, 0].subs(z, r0), sign(r0))

# 15. Explicit scalar reference for each of the six former crashes.
xy = xe.multiply_elementwise(ye)
values('15 Hadamard determinant', lambda: det(hp(X, A)).diff(X),
       dx(xe.multiply_elementwise(ae).det()))
values('15 Hadamard inverse', lambda: Inverse(hp(X, Y)).diff(X), dx(xy.inv()))
values('15 Hadamard sine', lambda: hp(X, X).applyfunc(sin).diff(X),
       dx(xe.applyfunc(lambda z: sin(z**2))))
values('15 Hadamard DiagMatrix', lambda: DiagMatrix(hp(v, w)).diff(v),
       derive_by_array(diag(*ve.multiply_elementwise(we)), ve))
values('15 Hadamard DiagonalMatrix', lambda: DiagonalMatrix(hp(X, Y)).diff(X),
       dx(diag(xy[0, 0], xy[1, 1])))
values('15 Hadamard power minus one', lambda: MatPow(hp(X, Y), -1).diff(X), dx(xy.inv()))

# 16. An unsupported derivative can stay formal. Where an elementary
# formula exists, also check it if evaluation succeeds.
for name, expr in [('undefined function', Function('f')(X)), ('exponential', exp(X)),
                   ('trace exponent', MatPow(X, Trace(X))), ('entry exponent', MatPow(X, z))]:
    check('16 formal ' + name, lambda: expr.diff(X), Derivative(expr, X))
trace_sum = Sum(X[i, i], (i, 0, 1))
for name, expr, ref in [
        ('sum', trace_sum, eye(2)),
        ('integral', Integral(z*t, t), diag(t**2/2, 0)),
        ('max', Max(z, X[1, 1]), dx(Max(z, X[1, 1]))),
        ('piecewise', Piecewise((z, z > 0), (0, True)), diag(Piecewise((1, z > 0), (0, True)), 0))]:
    values('16 ' + name, lambda: expr.diff(X), ref, held=Derivative(expr, X))
values('16 sum via doit', lambda: Derivative(trace_sum, X).doit(), eye(2))
values('16 sine trace', lambda: Trace(hp(X*B, C).applyfunc(sin)*D).diff(X),
       dx(((xe*be).multiply_elementwise(ce).applyfunc(sin)*D.as_explicit()).trace()))

# 17 and the three extra examples in the follow-up.
values('17 scaled trace times X', lambda: (2*k*Trace(X)*X).diff(X), dx(2*k*xe.trace()*xe))
check('17 constant product canonical zero', lambda: array_derive(2*k, X), ZeroArray(2, 2))
for name, p, value in [('double', 2*k, 1), ('negative', -k, -2),
                       ('square', k**2, 2), ('shift', k+1, 1)]:
    values('17 exponent ' + name, lambda: MatPow(X, p).diff(X).subs(k, value),
           dx(xe**p.subs(k, value)))
xe3 = X3.as_explicit()
values('17 scaled trace 3x3', lambda: (2*k*Trace(X3)).diff(X3), 2*k*eye(3))
values('17 scaled product 3x3', lambda: (2*k*X3*X3).diff(X3), derive_by_array(2*k*xe3**2, xe3))
values('17 sine of square 3x3', lambda: (X3**2).applyfunc(sin).diff(X3),
       derive_by_array((xe3**2).applyfunc(sin), xe3), seconds=16)

# 18-19. Sums in traces and a vector with a unit axis.
values('18 Hadamard of sum', lambda: Trace(hp(A+B, X)*C).diff(X),
       (ae+be).multiply_elementwise(ce.T))
values('18 trace Hadamard sum', lambda: roundtrip(Trace(hp(A+B, C))),
       (ae+be).multiply_elementwise(ce).trace())
values('18 rectangular trace sum', lambda: roundtrip(Trace(R*(H+R.T))),
       (R.as_explicit()*(H.as_explicit()+R.as_explicit().T)).trace())
expr = (DiagMatrix(v)*w).applyfunc(sin)
ref = derive_by_array(ve.multiply_elementwise(we).applyfunc(sin), ve)
values('19 diagonal vector array stage', lambda: array_derive(array(expr), v), ref)
values('19 diagonal vector diff', lambda: expr.diff(v), ref)

# 20. Compare against the original array before removing singleton axes.
for name, expr in [
        ('vector', ArrayTensorProduct(x1, ArraySymbol('T1', (3,)))),
        ('singleton diagonal', ArrayDiagonal(ArrayTensorProduct(x1, v), (0, 1))),
        ('applied contraction', ArrayContraction(
            ArrayElementwiseApplyFunc(Lambda(d, sin(d)), ArrayTensorProduct(A, B)), (1, 2))),
        ('row sum', ArrayAdd(ArrayContraction(R, (1,)), ArraySymbol('S3', (3,)))),
        ('permutation', PermuteDims(ArrayTensorProduct(A3, A), [1, 0, 2, 3, 4]))]:
    values('20 convert ' + name, lambda: matrix(expr), expr)

# Insert an identity so that the first conversion succeeds, producing
# the row sum and permutation above. Isolate failures of the second call.
row_sum = ArrayAdd(ArrayContraction(ArrayTensorProduct(R, Identity(1)), (1,), (2, 3)),
                   ArraySymbol('S3', (3,)))
swap = PermuteDims(ArrayContraction(ArrayTensorProduct(A3, Identity(2), A), (4, 5)),
                   [1, 0, 2, 3, 4])
for name, expr in [('row sum', row_sum), ('permutation', swap)]:
    values('20 first pass ' + name, lambda: matrix(expr), expr)
    values('20 second pass ' + name, lambda: matrix(matrix(expr)), expr)

weights = ImmutableMatrix([[2, -1, 2], [2, 3, 3]])
expr = KroneckerProduct(x1, B)*hp(weights, H)
ref = be*weights.multiply_elementwise(H.as_explicit())
values('21 Kronecker array stage', lambda: array_derive(array(expr), x1), ref)
values('21 Kronecker diff', lambda: expr.diff(x1), ref)

# 22. Multiplication of two entrywise products.
expr = hp(A*X, B)*hp(C, X)
ref = (ae*xe).multiply_elementwise(be)*ce.multiply_elementwise(xe)
values('22 two products', lambda: array(expr), ref)
values('22 trace derivative', lambda: Trace(expr).diff(X), dx(ref.trace()))
values('22 plain products control', lambda: array(hp(A, B)*hp(C, X)),
       ae.multiply_elementwise(be)*ce.multiply_elementwise(xe))

# 23-24. Compare with row-major reshaping and explicit matrix operations.
data = ImmutableMatrix([[1, 2], [3, 4]])
me, ne = M.as_explicit(), N.as_explicit()
check('23 reshape after substitution', lambda: Reshape(M, (4,)).subs(M, data).doit(),
      Array([1, 2, 3, 4]))
values('23 reshape contraction', lambda: Reshape(ArrayContraction(M, (0, 1)), (1, 1)).as_explicit(),
       Array([[me.trace()]]))
check('23 reshape scalar', lambda: Reshape(x, (1, 1)).shape, (1, 1))
check('23 reshape explicit array', lambda: Reshape(Array(data), (4,)).doit(), Array([1, 2, 3, 4]))
values('24 product contraction', lambda: tensorcontraction(M*N, (0, 1)), (me*ne).trace())
values('24 identity contraction', lambda: tensorcontraction(Identity(2), (0, 1)), S(2))
values('24 symbol contraction', lambda: tensorcontraction(M, (0, 1)), me.trace())
values('24 product diagonal', lambda: tensordiagonal(M*N, (0, 1)),
       Array([(me*ne)[l, l] for l in range(2)]))
values('24 product permutation', lambda: permutedims(M*N, [1, 0]), (me*ne).T)
values('24 product tensor', lambda: tensorproduct(M*N, P), tensorproduct(me*ne, P.as_explicit()))

# 25. SymPy's reconstruction invariant, followed by two substitutions.
def trivial_diagonal(arg):
    return ArrayDiagonal(arg, (0,), (1, 2), allow_trivial_diags=True)


dg = trivial_diagonal(A3)
check('25 rebuild', lambda: dg.func(*dg.args), dg)
check('25 subs', lambda: dg.subs(A3, B3), trivial_diagonal(B3))
check('25 xreplace', lambda: dg.xreplace({A3: B3}), trivial_diagonal(B3))
ordinary = ArrayDiagonal(A3, (1, 2))
check('25 rebuild ordinary', lambda: ordinary.func(*ordinary.args), ordinary)

# 26. A symbolic geometric sum may remain a sum. Specialize after doit.
values('26 symbolic geometric sum', lambda: ArraySum(M**i, (i, 0, n)).doit().subs(n, 2).doit(),
       eye(2)+me+me**2)
values('26 finite geometric sum', lambda: ArraySum(M**i, (i, 0, 2)).doit(), eye(2)+me+me**2)
contraction = ArrayContraction(ArrayTensorProduct(A, B, C), (1, 2))
for name, perm in [('fixed last', [1, 0, 2, 3]), ('moving last', [0, 1, 3, 2])]:
    pd = PermuteDims(contraction, perm)
    values('26 nest ' + name, lambda: pd.nest_permutation(), pd)

# 27. array_derive accepts array variables. Core diff separately requires
# _diff_wrt and can refuse ArraySymbol as a differentiation variable.
Z = ArraySymbol('Z', (2, 2))
Z3 = ArraySymbol('Z3', (2, 3, 4))
u = ArraySymbol('u', (3,))
values('27 unrelated rank three', lambda: array_derive(ElementwiseApplyFunction(sin, A), Z3),
       Array.zeros(2, 3, 4, 2, 2))
values('27 element squared', lambda: array_derive(u[0]**2, u), Array([2*u[0], 0, 0]))
values('27 element sine', lambda: array_derive(sin(u[0]), u), Array([cos(u[0]), 0, 0]))
values('27 trace array rule', lambda: array_derive(Trace(X*X), Z), zeros(2))
values('27 array self derivative', lambda: array_derive(u, u), eye(3))


def core_array_diff():
    try:
        return Trace(X*X).diff(Z)
    except ValueError:
        if Z._diff_wrt:
            raise
        return None


check('27 core diff variable support', lambda: core_array_diff() in
      (None, ZeroMatrix(2, 2), ZeroArray(2, 2)), True)

# 28. Compare computed partials with scalar differentiation. Missing
# evaluations of otherwise valid formal derivatives are feature requests.
elem = X[0, 1]
for name, expr, ref in [
        ('determinant', det(X), -X[1, 0]),
        ('inverse', Inverse(X), xe.inv().diff(elem)),
        ('inverse trace', Trace(Inverse(X)), xe.inv().trace().diff(elem)),
        ('inverse entry', (X**-1)[0, 0], xe.inv()[0, 0].diff(elem))]:
    values('28 element ' + name, lambda: expr.diff(elem), ref, held=Derivative(expr, elem))
values('28 full determinant', lambda: det(X).diff(X), dx(xe.det()))
values('28 determinant slice', lambda: explicit(array_derive(det(X), X))[0, 1], -X[1, 0])

# 29. Matrix derivatives may discard trivial dimensions. In particular the
# Hessian of a quadratic form is a matrix (test_array_derivatives.py).
av, bv = a.as_explicit(), b.as_explicit()
values('29 vector inner product', lambda: (a.T*b).diff(a), bv)
values('29 sine inner product', lambda: (a.applyfunc(sin).T*b).diff(a),
       av.applyfunc(cos).multiply_elementwise(bv))
values('29 singleton sine', lambda: x1.applyfunc(sin).diff(x1), cos(x1[0, 0]))
values('29 singleton product', lambda: (x1*x1).diff(x1), 2*x1[0, 0])
check('29 quadratic Hessian', lambda: (a.T*A*a).diff(a, 2), A+A.T)

# 30. test_array_derivative_construction explicitly allows the independent
# matrix derivative to remain unevaluated, with the full array shape.
for name, expr in [('independent', Y), ('zero', ZeroMatrix(2, 2)), ('identity', Identity(2))]:
    values('30 ' + name, lambda: expr.diff(X), Array.zeros(2, 2, 2, 2), held=Derivative(expr, X))
values('30 independent array rule', lambda: array_derive(Y, X), Array.zeros(2, 2, 2, 2))
values('30 trace twice', lambda: Trace(A*X).diff(X, 2), Array.zeros(2, 2, 2, 2),
       held=Derivative(Trace(A*X), (X, 2)))
values('30 trace successive', lambda: Trace(A*X).diff(X).diff(X), Array.zeros(2, 2, 2, 2),
       held=Derivative(A.T, X))
values('30 linear trace first', lambda: Trace(A*X).diff(X), ae.T)

# 31. Real scalar for the adjoint so conjugation is unambiguous.
for name, expr, var, ref in [
        ('Kronecker', KroneckerProduct(x*A, B), x, KroneckerProduct(ae, be).doit()),
        ('inverse', Inverse(x*A), x, -ae.inv()/x**2),
        ('adjoint', Adjoint(r0*A), r0, ae.H),
        ('DiagMatrix', DiagMatrix(x*v), x, diag(*ve)),
        ('DiagonalMatrix', DiagonalMatrix(x*A), x, diag(ae[0, 0], ae[1, 1])),
        ('slice', (x*A)[:1, :1], x, ae[:1, :1]),
        ('function', FunctionMatrix(2, 2, Lambda((i, j), x*(i+j))), x,
         ImmutableMatrix([[0, 1], [1, 2]]))]:
    values('31 scalar ' + name, lambda: expr.diff(var), ref, held=Derivative(expr, var))
values('31 Kronecker entry coefficient', lambda: KroneckerProduct(z*A, B).diff(X),
       dx(z*KroneckerProduct(ae, be).doit()))


def private_scalar_rule():
    try:
        return _matrix_derivative(KroneckerProduct(x*A, B), x)
    except NotImplementedError:
        return None


# The private array route need not implement scalar variables.
check('31 private scalar route', lambda: private_scalar_rule() in
      (None, KroneckerProduct(A, B)), True)

# 32. Compare with indexing the matrix directly, as for ArraySymbol.
for name, expr, ref in [('half', ArrayTensorProduct(S.Half, A), A[i, j]/2),
                        ('matrix', A, A[i, j]), ('identity', Identity(3), Identity(3)[i, j]),
                        ('array', A2, A2[i, j])]:
    check('32 indexed ' + name, lambda: convert_array_to_indexed(expr, [i, j]), ref)

# 33. doit canonicalizes array expressions. as_explicit evaluates them.
values('33 zero term', lambda: ArraySum(ArrayTensorProduct(i, M), (i, 0, 0)).doit(), zeros(2))
values('33 zeroth power', lambda: ArraySum(ArrayTensorProduct(M**i, N), (i, 0, 2)).doit(),
       tensorproduct(eye(2)+me+me**2, ne))
p, q = Array([1, 2]), Array([3, 4])
square = Array(data)
for name, expr, ref in [
        ('tensor', ArrayTensorProduct(p, q), Array([[3, 4], [6, 8]])),
        ('addition', ArrayAdd(p, q), Array([4, 6])),
        ('elementwise', ArrayElementwiseApplyFunc(sin, p), Array([sin(1), sin(2)])),
        ('diagonal', ArrayDiagonal(square, (0, 1)), Array([1, 4])),
        ('contraction', ArrayContraction(square, (0, 1)), S(5)),
        ('permutation', PermuteDims(square, [1, 0]), Array(data.T)),
        ('reshape', Reshape(square, (4,)), Array([1, 2, 3, 4]))]:
    values('33 doit ' + name, lambda: expr.doit(), ref)
poly = (x+1)**2
term = ArrayTensorProduct(poly, A3)
check('33 expand coefficient', lambda: term.expand(), ArrayTensorProduct(x**2+2*x+1, A3))
check('33 common coefficient', lambda: len(cse([term, ArrayTensorProduct(poly, B3)])[0]), 1)
check('33 count scalar operations', lambda: count_ops(term), 2)
check('33 scalar indexing', lambda: A3[1, 0, 0].subs(A3, A3), A3.as_explicit()[1, 0, 0])
values('33 slice', lambda: A3[:, 0, 0], Array([A3[0, 0, 0], A3[1, 0, 0]]))

# 34. The printing docs specify eval(srepr(expr)) == expr. Evaluate only
# SymPy's own output for two fixed expressions created here.
deriv = Derivative(X*Y, X, evaluate=False)
public = {key: getattr(sympy, key) for key in sympy.__all__}
public['__builtins__'] = {}
extra = dict(public, Str=Str, ArrayDerivative=ArrayDerivative)
for name, expr in [('symbol', X), ('derivative', deriv)]:
    check('34 srepr default ' + name, lambda: eval(srepr(expr), public), expr)
    check('34 srepr extra imports ' + name, lambda: eval(srepr(expr), extra), expr)

# 35. Independently test the mathematical examples behind the disabled
# helper and commented assertions, without inspecting the test source.
values('35 vector exponential', lambda: (A*a.applyfunc(exp)).diff(a),
       derive_by_array(ae*av.applyfunc(exp), av))
values('35 sine times vector', lambda: (a.applyfunc(sin).T*b).diff(a),
       derive_by_array(av.applyfunc(sin).dot(bv), av))
values('35 log of product', lambda: (a.T*(A*X.applyfunc(sin)*B).applyfunc(log)*b).diff(X),
       dx((av.T*(ae*xe.applyfunc(sin)*be).applyfunc(log)*bv)[0, 0]))
values('35 log of sine', lambda: (a.T*X.applyfunc(sin).applyfunc(log)*b).diff(X),
       dx((av.T*xe.applyfunc(sin).applyfunc(log)*bv)[0, 0]))
check('35 trace identity factor', lambda: (Trace(Identity(2))/2).doit(), 1)
check('35 Hadamard unit power', lambda: HadamardPower(B, 1).doit(), B)

sys.exit(int(failed))
