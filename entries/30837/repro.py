"""Specialize the complex roots of a monic cubic, in either order."""
import signal
from itertools import permutations

from sympy import FiniteSet, I, Matrix, S, cos, pi, solve, solveset, sqrt, symbols


class CheckTimeout(BaseException):
    pass


def timed_out(signum, frame):
    raise CheckTimeout


signal.signal(signal.SIGALRM, timed_out)
failed = False


def same_roots(result, expected):
    # All expected roots are distinct. Avoid depending on solver order or
    # the choice of radicals and trigonometric identities.
    if len(result) != len(expected):
        return False
    actual = [z.expand(complex=True) for z in result]
    if set(actual) == set(expected):
        return True
    if any(z.is_finite is False or z.has(S.NaN) for z in actual):
        return False
    return any(
        all(abs(complex((z - w).evalf(30))) < 1e-24
            for z, w in zip(actual, order))
        for order in permutations(expected)
    )


def check(name, compute, expected):
    global failed
    signal.alarm(3)
    try:
        result = compute()
        if same_roots(result, expected):
            print(f"OK [{name}]")
            return
        kind = "wrong-result"
        detail = f"gave {result}, expected {expected}"
    except CheckTimeout:
        kind, detail = "timeout", "exceeded 3 seconds"
    except Exception as exc:
        kind, detail = "exception", f"{type(exc).__name__}: {exc}"
    finally:
        signal.alarm(0)
    failed = True
    detail = " ".join(detail.split())
    if len(detail) > 500:
        detail = detail[:497] + "..."
    print(f"BUG [{name}] {kind}: {detail}")


x = symbols("x")
p, q = symbols("p q", real=True)
cubic = x**3 + p*x + q
params = {p: 0, q: -1}


def solve_matrix(poly):
    return Matrix(solve(poly, x))


def solve_set(poly):
    return solveset(poly, x)


def cube_roots(r):
    # x**3 - r**3 = (x - r)*(x**2 + r*x + r**2)
    return FiniteSet(r, r*(-1 + I*sqrt(3))/2, r*(-1 - I*sqrt(3))/2)


unity = cube_roots(1)
for name, solver in [("solve", solve_matrix), ("solveset", solve_set)]:
    check(f"{name} then subs p=0 q=-1",
          lambda: solver(cubic).subs(params), unity)
    check(f"{name} then simultaneous subs p=0 q=-1",
          lambda: solver(cubic).subs(params, simultaneous=True), unity)
    check(f"subs p=0 q=-1 then {name}",
          lambda: solver(cubic.subs(params)), unity)
    check(f"{name} then subs p=0 q=1",
          lambda: solver(cubic).subs({p: 0, q: 1}), cube_roots(-1))

check("solve then subs q=-1 before p=0",
      lambda: solve_matrix(cubic).subs([(q, -1), (p, 0)]), unity)
check("solve then subs p=0 q=-8",
      lambda: solve_matrix(cubic).subs({p: 0, q: -8}), cube_roots(2))
check("solve then simultaneous subs p=0 q=1",
      lambda: solve_matrix(cubic).subs({p: 0, q: 1}, simultaneous=True),
      cube_roots(-1))

# x**3 + 6*x - 7 = (x - 1)*(x**2 + x + 7)
check("solve then subs p=6 q=-7",
      lambda: solve_matrix(cubic).subs({p: 6, q: -7}),
      FiniteSet(1, (-1 + 3*I*sqrt(3))/2, (-1 - 3*I*sqrt(3))/2))

# The triple root of x**3 contributes a single element to the set.
check("solveset then subs p=q=0",
      lambda: solve_set(cubic).subs({p: 0, q: 0}), FiniteSet(0))
check("solveset then simultaneous subs p=q=0",
      lambda: solve_set(cubic).subs({p: 0, q: 0}, simultaneous=True), FiniteSet(0))

a, b = symbols("a b")
generic = x**3 + a*x + b
check("solve unrestricted symbols then subs a=0 b=-1",
      lambda: solve_matrix(generic).subs({a: 0, b: -1}), unity)
check("solve unrestricted symbols then subs a=0 b=-I",
      lambda: solve_matrix(generic).subs({a: 0, b: -I}), cube_roots(-I))
check("solve unrestricted symbols then subs a=0 b=I",
      lambda: solve_matrix(generic).subs({a: 0, b: I}), cube_roots(I))

# For x = 2*cos(t), x**3 - 3*x = 2*cos(3*t).
check("solve then complex expansion at p=-3 q=1",
      lambda: solve_matrix(cubic).subs({p: -3, q: 1}).expand(complex=True),
      FiniteSet(*(2*cos(2*k*pi/9) for k in (1, 2, 4))))

raise SystemExit(int(failed))
