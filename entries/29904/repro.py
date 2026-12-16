"""Check dsolve's failure handling and the timing examples in #29904."""
import signal
import time

from sympy import Eq, Function, checkodesol, classify_ode, dsolve, sqrt, symbols


class Expired(BaseException):
    pass


def expire(signum, frame):
    raise Expired


signal.signal(signal.SIGALRM, expire)
deadline = time.monotonic() + 57
failed = False


def check(name, compute, expected=True, seconds=3):
    global failed
    limit = min(seconds, max(0.01, deadline - time.monotonic()))
    signal.setitimer(signal.ITIMER_REAL, limit)
    try:
        result = compute()
        if result == expected:
            print(f"OK [{name}]", flush=True)
            return
        detail = f"wrong-result: gave {result}, expected {expected}"
    except Expired:
        detail = f"timeout: exceeded {limit:g} seconds"
    except Exception as exc:
        detail = f"exception: {type(exc).__name__}: {exc}"
    finally:
        signal.setitimer(signal.ITIMER_REAL, 0)
    failed = True
    print(f"BUG [{name}] {' '.join(detail.split())[:500]}", flush=True)


x, t = symbols("x t")
y = Function("y")
Y, T = y(x), y(t)
dy = Y.diff(x)


def branches(sol):
    return sol if isinstance(sol, list) else [sol]


def valid(ode, sol):
    parts = branches(sol)
    return bool(parts) and all(
        isinstance(s, Eq) and checkodesol(ode, s, solve_for_func=False)[0]
        for s in parts
    )


# A rational y with y' + y**2 = x**2 would have only simple finite
# poles with residue 1. At infinity y = +/-x + N/x + O(1/x**2), where
# N counts the poles. The constant term would require 1 + 2*N = 0.
# The ODE module specifies NotImplementedError for an unsuccessful hint.
ric = Eq(dy, x**2 - Y**2)
rational = "1st_rational_riccati"


def solve_or_decline(ode, **kwargs):
    try:
        sol = dsolve(ode, Y, **kwargs)
    except NotImplementedError:
        return True
    return valid(ode, sol)


check("Riccati: default", lambda: solve_or_decline(ric))
check("Riccati: rational hint", lambda: solve_or_decline(ric, hint=rational))
check("Riccati: all hints retain the series solution",
      lambda: valid(ric, dsolve(ric, Y, hint="all")["1st_power_series"]))
check("Riccati: linear forcing", lambda: solve_or_decline(Eq(dy, x - Y**2)))
# This nearby equation even has the particular solution y = x.
check("Riccati: quadratic forcing plus one",
      lambda: solve_or_decline(Eq(dy, x**2 + 1 - Y**2)))
check("Riccati: control, explicit power series",
      lambda: valid(ric, dsolve(ric, Y, hint="1st_power_series")))
constant = Eq(dy, 1 - Y**2)
check("Riccati: control, rational hint with constant forcing",
      lambda: valid(constant, dsolve(constant, Y, hint=rational)))


poly = 6*x*Y**3 + (9*x**2*Y**2 + 8*x*Y**3)*dy + 2*Y**4
reduced = 6*x*Y + (9*x**2 + 8*x*Y)*dy + 2*Y**2  # poly = Y**2 * reduced


def polynomial_solution(hint):
    parts = branches(dsolve(poly, Y, hint=hint))
    # The ODE is d(3*x**2*y**3 + 2*x*y**4)/dx = 0. Test constancy
    # numerically on the large radical branches, allowing a change of C.
    for s in parts:
        if s.lhs != Y:
            if not valid(poly, s):
                return False
            continue
        point = dict.fromkeys(s.free_symbols, 1)
        values = []
        for a in (1, 2, 3):
            point[x] = a
            b = s.rhs.evalf(30, subs=point)
            values.append((3*a**2*b**3 + 2*a*b**4).expand())
        if not all(abs(v - values[0]) < 1e-18 for v in values[1:]):
            return False
    return any(s.free_symbols - {x} for s in parts)


check("Polynomial: control, first integral without simplification",
      lambda: valid(poly, dsolve(poly, Y, hint="1st_exact", simplify=False)))
check("Polynomial: control, first integral after factoring",
      lambda: valid(poly, dsolve(reduced, Y, hint="1st_exact", simplify=False)))
check("Polynomial: control, 1st_exact",
      lambda: polynomial_solution("1st_exact"), seconds=14)
check("Polynomial: default", lambda: polynomial_solution("default"), seconds=14)
check("Polynomial: factorable", lambda: polynomial_solution("factorable"), seconds=14)


root = Eq(2*x*(2*sqrt(x) + Y)*dy, (sqrt(x) + Y)**2)
changed = Eq(2*t**2*(2*t + T)*T.diff(t)/(2*t), (t + T)**2)


def transformed_solution():
    # On x > 0, t = sqrt(x) and dy/dx = (dy/dt)/(2*t).
    sol = dsolve(changed, T)
    back = [s.subs(t, sqrt(x)).subs(y(sqrt(x)), Y) for s in branches(sol)]
    return valid(root, back)


check("Square root: control, original first hint",
      lambda: classify_ode(root)[0], "lie_group")
check("Square root: control, transformed first hint",
      lambda: classify_ode(changed)[0], "1st_exact")
check("Square root: control, solve after substitution", transformed_solution)
check("Square root: solve with lie_group",
      lambda: valid(root, dsolve(root, Y, hint="lie_group")), seconds=7)

raise SystemExit(int(failed))
