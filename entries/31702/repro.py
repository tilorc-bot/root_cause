"""SymPy #31702: real roots of nested square-root equations."""

import signal

from sympy import N, Rational, checksol, solve, sqrt, symbols
from sympy.solvers.solvers import unrad


class CheckTimeout(BaseException):
    pass


def timed_out(signum, frame):
    raise CheckTimeout


signal.signal(signal.SIGALRM, timed_out)
failed = False


def check(name, compute, expected):
    global failed
    signal.alarm(2)
    try:
        actual = compute()
        if actual == expected:
            print(f"OK [{name}]")
            return
        problem = f"wrong-result: gave {actual}, expected {expected}"
    except CheckTimeout:
        problem = "timeout: exceeded 2 seconds"
    except Exception as exc:
        problem = f"exception: {type(exc).__name__}: {exc}"
    finally:
        signal.alarm(0)
    failed = True
    print(f"BUG [{name}] {' '.join(problem.split())[:500]}")


def equation(u):
    return sqrt(u) + sqrt(sqrt(u)) - 6


x = symbols("x", real=True)
xp = symbols("x", positive=True)
xn = symbols("x", negative=True)
f = equation(x**2 + 7)
fp = equation(xp**2 + 7)

# For u >= 0, the equation is equivalent to u = 16.
check("real x", lambda: set(solve(f, x)), {-3, 3})
check("positive x", lambda: set(solve(fp, xp)), {3})
check("negative x", lambda: set(solve(equation(xn**2 + 7), xn)), {-3})
check("residual at -3", lambda: f.subs(x, -3), 0)
check("residual at 3", lambda: f.subs(x, 3), 0)

# Unchecked solutions can include extraneous candidates.
check("real x unchecked includes 3", lambda: 3 in solve(f, x, check=False), True)
check("positive x unchecked includes 3", lambda: 3 in solve(fp, xp, check=False), True)


def auxiliary_roots():
    eq, (aux, _) = unrad(f, x)
    return set(solve(eq, aux))


def inverse_roots():
    _, (aux, relation) = unrad(f, x)
    return {root.subs(aux, p) for root in solve(relation, x)}


p = symbols("p")
check("auxiliary quadratic roots", auxiliary_roots, {-3, 2})
check("inverse roots", inverse_roots, {-sqrt(p**4 - 7), sqrt(p**4 - 7)})

check("shifted centre", lambda: set(solve(equation((x - 5)**2 + 7), x)), {2, 8})
check("irrational roots", lambda: set(solve(equation(x**2 + 14), x)), {-sqrt(2), sqrt(2)})
check("coincident roots", lambda: solve(equation(x**2 + 16), x), [0])
check("linear radicand", lambda: solve(equation(x + 7), x), [9])
check("single square root", lambda: set(solve(sqrt(x**2 + 7) - 4, x)), {-3, 3})

d = (3 - 2*sqrt(2))**14
h = f + d*(x + 3)
check("perturbed residual at 3", lambda: h.subs(x, 3), 6*d)
check("perturbed residual to three significant figures",
      lambda: format(float(h.subs(x, 3)), ".3g"), "1.15e-10")
check("perturbed solve keeps -3", lambda: -3 in solve(h, x), True)
check("perturbed solve excludes exact 3", lambda: 3 in solve(h, x), False)


# h is continuous and strictly increasing on [0, 3]. At 3 - 10**-9
# its value is about -8.23e-10, so its zero lies strictly between
# that point and 3. Keep enough precision to distinguish the two.
def has_nearby_root():
    return any(3 - Rational(1, 10**9) < N(r, 30) < 3 for r in solve(h, x))


check("perturbed solve finds root just below 3", has_nearby_root, True)
check("perturbed default checksol at 3", lambda: checksol(h, x, 3), False)
check("perturbed strict checksol at 3",
      lambda: checksol(h, x, 3, numerical=False, force=False), False)
larger = f + (3 - 2*sqrt(2))**12*(x + 3)
check("larger perturbation default checksol at 3", lambda: checksol(larger, x, 3), False)

raise SystemExit(int(failed))
