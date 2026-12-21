"""Specialize symbolic cubic solutions and compare unordered roots."""
import signal
from itertools import permutations

from sympy import I, Matrix, cos, pi, roots, solve, solveset, sqrt, symbols


def timeout(signum, frame):
    raise TimeoutError


def same_roots(actual, expected):
    # The roots in each example are well separated. Allow equivalent
    # radicals and trigonometric forms, and require a one-to-one match.
    if len(actual) != len(expected):
        return False
    return any(
        all(a == b or abs(complex((a - b).evalf(30))) < 1e-20
            for a, b in zip(actual, order))
        for order in permutations(expected)
    )


failed = False


def check(name, compute, expected):
    global failed
    signal.alarm(2)
    try:
        actual = tuple(compute())
        if same_roots(actual, expected):
            print(f"OK [{name}]")
            return
        kind = "wrong-result"
        detail = f"gave {actual}, expected {expected} in any order"
    except TimeoutError:
        kind, detail = "timeout", "exceeded 2 seconds"
    except Exception as exc:
        kind, detail = "exception", f"{type(exc).__name__}: {exc}"
    finally:
        signal.alarm(0)
    failed = True
    detail = " ".join(detail.split())
    if len(detail) > 500:
        detail = detail[:497] + "..."
    print(f"BUG [{name}] {kind}: {detail}")


signal.signal(signal.SIGALRM, timeout)
x = symbols("x")
p, q = symbols("p q", real=True)
cubic = x**3 + p*x + q
params = {p: 0, q: -1}

# x**3 - 1 = (x - 1)*(x**2 + x + 1).
unity = (1, (-1 - sqrt(3)*I)/2, (-1 + sqrt(3)*I)/2)


def solve_matrix(expr):
    return Matrix(solve(expr, x))


for name, solver in [("solve", solve_matrix), ("solveset", lambda f: solveset(f, x))]:
    check(f"x**3 - 1: {name} then subs",
          lambda: solver(cubic).subs(params), unity)
    check(f"x**3 - 1: {name} then simultaneous=True",
          lambda: solver(cubic).subs(params, simultaneous=True), unity)
    check(f"x**3 - 1: {name} then subs with q first",
          lambda: solver(cubic).subs([(q, -1), (p, 0)]), unity)
    check(f"x**3 - 1: subs before {name}",
          lambda: solver(cubic.subs(params)), unity)

# The issue also spells the keyword with a trailing 'ly'.
check("x**3 - 1: solve then simultaneously=True as written",
      lambda: solve_matrix(cubic).subs(params, simultaneously=True), unity)
check("x**3 - 1: roots then subs",
      lambda: Matrix(roots(cubic, x, multiple=True)).subs(params), unity)
check("x**3 - 1: set p before solve and q afterwards",
      lambda: solve_matrix(cubic.subs(p, 0)).subs(q, -1), unity)
check("x**3 - 1: set q before solve and p afterwards",
      lambda: solve_matrix(cubic.subs(q, -1)).subs(p, 0), unity)

# Scaling all cube roots of unity by t gives the roots of x**3 - t**3.
for t in (2, -1):
    values = {p: 0, q: -t**3}
    expected = tuple(t*r for r in unity)
    check(f"p=0, q={-t**3}: solve then subs",
          lambda: solve_matrix(cubic).subs(values), expected)
    check(f"p=0, q={-t**3}: solve then simultaneous subs",
          lambda: solve_matrix(cubic).subs(values, simultaneous=True), expected)

# At the triple root use a set so multiplicity is immaterial.
check("x**3: solveset then subs",
      lambda: solveset(cubic, x).subs({p: 0, q: 0}), (0,))
check("x**3: solveset then simultaneous subs",
      lambda: solveset(cubic, x).subs({p: 0, q: 0}, simultaneous=True), (0,))

# x**3 - 2*x - 1 = (x + 1)*(x**2 - x - 1).
check("p=-2, q=-1: solve then subs",
      lambda: solve_matrix(cubic).subs({p: -2, q: -1}),
      (-1, (1 + sqrt(5))/2, (1 - sqrt(5))/2))

u, v = symbols("u v")
general = x**3 + u*x + v
check("complex parameters: solve then subs for x**3 - I",
      lambda: solve_matrix(general).subs({u: 0, v: -I}),
      tuple(-I*r for r in unity))
check("complex parameters: solve then subs for x**3 + I",
      lambda: solve_matrix(general).subs({u: 0, v: I}),
      tuple(I*r for r in unity))

# With x = 2*cos(theta), x**3 - 3*x = 2*cos(3*theta).
trig = tuple(2*cos(k*pi/9) for k in (2, 4, 8))
check("x**3 - 3*x + 1: solve then expand complex",
      lambda: solve_matrix(x**3 - 3*x + 1).expand(complex=True), trig)
check("x**3 - 3*x + 1: solve then subs and expand complex",
      lambda: solve_matrix(cubic).subs({p: -3, q: 1}).expand(complex=True), trig)

raise SystemExit(int(failed))
