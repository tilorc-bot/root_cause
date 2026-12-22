import signal

from sympy import FiniteSet, nonlinsolve, symbols
from sympy.vector import ImplicitRegion


def timed_out(signum, frame):
    raise TimeoutError("exceeded 5 seconds")


def check(name, compute, expected):
    signal.alarm(5)
    try:
        actual = compute()
        if actual == expected:
            print(f"OK [{name}]")
            return True
        kind = "wrong-result"
        detail = f"gave {actual}, expected {expected}"
    except TimeoutError as exc:
        kind, detail = "timeout", str(exc)
    except Exception as exc:
        kind, detail = "exception", f"{type(exc).__name__}: {exc}"
    finally:
        signal.alarm(0)
    detail = " ".join(detail.splitlines())[:500]
    print(f"BUG [{name}] {kind}: {detail}")
    return False


def residual(region):
    # The docstring allows any point on the region.
    point = region.regular_point()
    values = dict(zip(region.variables, point, strict=True))
    return region.equation.subs(values, simultaneous=True).simplify()


signal.signal(signal.SIGALRM, timed_out)
x, y, z = symbols("x y z")
cusp = ImplicitRegion((x, y), y**2 - x**3)
shifted = ImplicitRegion((x, y), (y - 1)**2 - (x - 2)**3)
two_nodes = ImplicitRegion((x, y), y**2 - x**2 * (x - 1)**2)
parabola = ImplicitRegion((x, y), y**2 - x)
surface = ImplicitRegion((x, y, z), (x + y + z)**4)

results = [
    check("cusp regular_point", lambda: residual(cusp), 0),
    check("cusp singular_points", cusp.singular_points, FiniteSet((0, 0))),
    # x*y = 0 describes the union of the two axes.
    check("cusp axis intersections",
          lambda: nonlinsolve([cusp.equation, x*y], (x, y)), FiniteSet((0, 0))),
    check("translated cusp regular_point", lambda: residual(shifted), 0),
    check("two nodes regular_point", lambda: residual(two_nodes), 0),
    check("parabola regular_point", lambda: residual(parabola), 0),
    check("everywhere singular surface regular_point", lambda: residual(surface), 0),
]
raise SystemExit(0 if all(results) else 1)
