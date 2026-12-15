"""Check oriented flux and scalar integrals on parametric regions."""

import math
import signal

from sympy import Rational
from sympy.abc import x, y, z
from sympy.vector import CoordSys3D, ParametricIntegral, ParametricRegion, vector_integrate


def timed_out(signum, frame):
    raise TimeoutError("exceeded 3 seconds")


def check(name, field, surface, limits, expected, integrate=vector_integrate):
    try:
        signal.alarm(3)
        result = integrate(field, ParametricRegion(surface, *limits))
        if isinstance(expected, float):
            matches = math.isclose(result, expected, rel_tol=1e-12)
        else:
            matches = result == expected
        if matches:
            print(f"OK [{name}]")
            return True
        kind = "wrong-result"
        detail = f"gave {str(result)[:400]}, expected {expected}"
    except TimeoutError as exc:
        kind, detail = "timeout", str(exc) or "timed out"
    except Exception as exc:
        kind, detail = "exception", f"{type(exc).__name__}: {exc}"
    finally:
        signal.alarm(0)
    print(f"BUG [{name}] {kind}: {' '.join(detail.split())[:500]}")
    return False


signal.signal(signal.SIGALRM, timed_out)
C = CoordSys3D("C")
half = Rational(1, 2)
plane = (x, y)
square = ((x, 0, 1), (y, 0, 1))
y_bound = ((x, 0, 1), (y, 0, 1 - x))
x_bound = ((x, 0, 1 - y), (y, 0, 1))

# On the plane r_x cross r_y = k. Flux of k is the signed area.
results = [
    check("square xy", C.k, plane, square, 1),
    check("square yx", C.k, plane, square[::-1], -1),
    check("triangle y bound xy", C.k, plane, y_bound, half),
    check("triangle y bound yx", C.k, plane, y_bound[::-1], -half),
    check("triangle x bound xy", C.k, plane, x_bound, half),
    check("triangle x bound yx", C.k, plane, x_bound[::-1], -half),
    check("scalar area xy", 1, plane, y_bound, half),
    check("scalar area yx", 1, plane, y_bound[::-1], half),
]

# A dependent lower bound, with r_x cross r_y = (-1, -2, 1).
tilted = (x, y, x + 2*y)
lower = ((x, 0, 1), (y, x, 1))
results.append(check("tilted lower bound xy", C.i, tilted, lower, -half))
results.append(check("tilted lower bound yx", C.i, tilted, lower[::-1], half))

# The two regions in test_parametric_surfaceintegrals have area 10
# and centroid y = 10/3, so the upward flux is -15.6 * 10 * 10/3.
large = ((x, 0, 2), (y, 0, 10 - 5*x))
field = -15.6*C.y*C.k
results.append(check("triangle1 xy", field, plane, large, -520.0, ParametricIntegral))
results.append(check("triangle2 yx", field, plane, large[::-1], 520.0, ParametricIntegral))

# The unit tetrahedron has volume 1/6 and identity parametrization.
tetrahedron = ((x, 0, 1 - y - z), (y, 0, 1 - z), (z, 0, 1))
results.append(check("tetrahedron volume xyz", 1, (x, y, z), tetrahedron, Rational(1, 6)))

raise SystemExit(0 if all(results) else 1)
