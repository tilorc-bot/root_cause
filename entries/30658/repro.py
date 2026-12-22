"""SymPy issue 30658: algebraic transformations of a Relational lose the
indeterminate sum oo - oo.

sympy/core/relational.py ("Simplification contract"): symbols without
assumptions can take infinite values, and a rewrite must preserve the
possibility of an indeterminate sum.  At a=oo, x=2, y=-1 the relation
a*x + a*y < 1 is oo - oo < 1, which has no truth value.  A transformed
relation must therefore not have a definite one there.
"""
import sys

from sympy import S, Symbol, apart, cancel, factor_terms, oo, symbols, together

a, x, y = map(Symbol, 'axy')
rel = a*x + a*y < 1
reps = {a: oo, x: 2, y: -1}
failed = False


def report(name, problem):
    """problem is None or (kind, detail)."""
    global failed
    if problem is None:
        print('OK [%s]' % name)
    else:
        failed = True
        print('BUG [%s] %s: %s' % (name, problem[0],
                                   ' '.join(problem[1].split())))


def truth(r, values):
    """True or False, or None when r has no truth value at these values."""
    try:
        value = r.subs(values)
    except TypeError as exc:
        if 'NaN' in str(exc):
            return None  # "Invalid NaN comparison": a side is oo - oo
        raise
    return {S.true: True, S.false: False}.get(value)


def check(name, transform, relation, values, expected):
    try:
        new = transform(relation)
        got = truth(new, values)
    except Exception as exc:
        report(name, ('exception', '%s: %s' % (type(exc).__name__, exc)))
        return
    if got is expected:
        report(name, None)
    else:
        report(name, ('wrong-result',
            '%s became %s, which is %s at %s; expected %s' % (
                relation, new, got, values,
                'no truth value (oo - oo)' if expected is None else expected)))


# The issue's example.
check('factor_terms keeps oo - oo indeterminate', factor_terms,
      rel, reps, None)
# The other routes the issue names, on the same relation.
check('together keeps oo - oo indeterminate', together, rel, reps, None)
check('xthreaded (apart) keeps oo - oo indeterminate',
      lambda r: apart(r, a), rel, reps, None)

# Controls.
check('control, original relation is indeterminate', lambda r: r,
      rel, reps, None)
check('control, cancel leaves the relation alone', cancel, rel, reps, None)
A, X, Y = symbols('a x y', real=True)
check('control, factor_terms with finite symbols', factor_terms,
      A*X + A*Y < 1, {A: 3, X: 2, Y: -1}, False)

sys.exit(1 if failed else 0)
