"""SymPy issue 30215: the sign of the Lagrange multipliers in LagrangesMethod.

The system is the constrained example of SymPy's own page on Lagrange's method
(the issue gives the equations but no example): L = q1'^2 + q2'^2 - 3 q1 - 4 q2
with the holonomic constraint q1 - q2 = 0.

LagrangesMethod documents `mass_matrix` by "mass_matrix*x = forcing" with
x = [q'', lam], where lam is the same `lam_vec` that appears in the equations
of motion `eom` = 0. So the matrices are compared with the class's own `eom`;
the checks do not depend on which sign convention is chosen for lam.
"""
import sys

from sympy import Matrix, expand, solve, zeros
from sympy.physics.mechanics import LagrangesMethod, dynamicsymbols

t = dynamicsymbols._t
q1, q2 = dynamicsymbols('q1 q2')
qd = [q1.diff(t), q2.diff(t)]
qdd = [q1.diff(t, 2), q2.diff(t, 2)]
constraint = q1 - q2
lagrangian = qd[0]**2 + qd[1]**2 - 3*q1 - 4*q2


def build(**kwargs):
    lm = LagrangesMethod(lagrangian, [q1, q2], **kwargs)
    lm.form_lagranges_equations()
    return lm


def constrained():
    lm = build(hol_coneqs=[constraint])
    return lm, Matrix(qdd + list(lm.lam_vec))


def true_solution(lm, x):
    """Solve eom = 0 with the twice differentiated constraint for q'', lam."""
    return solve(list(lm.eom) + [constraint.diff(t, 2)], list(x), dict=True)[0]


def mass_matrix():
    lm, x = constrained()
    # eom is linear in x, so its Jacobian is the matrix of coefficients
    return lm.mass_matrix, lm.eom.jacobian(x)


def mass_matrix_full():
    lm, x = constrained()
    # rows 2, 3 are the dynamic equations; columns 2.. belong to [q'', lam]
    return lm.mass_matrix_full[2:4, 2:], lm.eom.jacobian(x)


def solved_multiplier():
    lm, x = constrained()
    lam = lm.mass_matrix_full.LUsolve(lm.forcing_full)[-1]
    return lam, true_solution(lm, x)[x[2]]


def control_accelerations():
    lm, x = constrained()
    sol = true_solution(lm, x)
    got = lm.mass_matrix_full.LUsolve(lm.forcing_full)[2:4]
    return Matrix(got), Matrix([sol[a] for a in qdd])


def control_jacobian():
    lm, _ = constrained()
    return lm.constraints_jacobian, Matrix([constraint.diff(t)]).jacobian(qd)


def control_unconstrained():
    lm = build()
    return lm.mass_matrix*Matrix(qdd) - lm.forcing, lm.eom


CHECKS = [
    ('mass_matrix has the coefficients of eom', mass_matrix),
    ('mass_matrix_full has the coefficients of eom', mass_matrix_full),
    ('multiplier solved from mass_matrix_full satisfies eom',
     solved_multiplier),
    ('control, accelerations solved from mass_matrix_full',
     control_accelerations),
    ('control, constraints_jacobian', control_jacobian),
    ('control, mass_matrix without constraints', control_unconstrained),
]


def same(a, b):
    if isinstance(a, Matrix):
        return a.shape == b.shape and (a - b).expand() == zeros(*a.shape)
    return expand(a - b) == 0


def main():
    failed = False
    for name, func in CHECKS:
        try:
            got, expected = func()
            ok = same(got, expected)
            message = f'wrong-result: got {got}, expected {expected}'
        except Exception as exc:
            ok = False
            message = f'exception: {type(exc).__name__}: {exc}'
        if ok:
            print(f'OK [{name}]')
        else:
            failed = True
            print(f'BUG [{name}] ' + ' '.join(message.split()))
    return 1 if failed else 0


if __name__ == '__main__':
    sys.exit(main())
