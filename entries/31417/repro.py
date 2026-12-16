"""Rational torsion on the three curves in issue 31417 and equivalent models."""

import signal

from sympy import oo, sympify
from sympy.ntheory.elliptic_curve import EllipticCurve


def timeout(signum, frame):
    raise TimeoutError("exceeded 3 seconds")


signal.signal(signal.SIGALRM, timeout)
failed = False


def check(name, compute, expected):
    global failed
    signal.alarm(3)
    try:
        actual = compute()
        if actual == expected:
            print(f"OK [{name}]")
            return
        kind, detail = "wrong-result", f"gave {actual}, expected {expected}"
    except TimeoutError as exc:
        kind, detail = "timeout", str(exc)
    except Exception as exc:
        kind, detail = "exception", f"{type(exc).__name__}: {exc}"
    finally:
        signal.alarm(0)
    failed = True
    detail = " ".join(detail.split())
    print(f"BUG [{name}] {kind}: {detail[:500]}")


def coordinates(point):
    if point.z == 0:
        return "O"
    return sympify(point.x / point.z), sympify(point.y / point.z)


def torsion(name, curve, *affine):
    # Compare coordinates independently of list order and point object identity.
    def points():
        return sorted(map(coordinates, curve.torsion_points()), key=str)

    check(name, points, sorted(["O", *affine], key=str))


# Completing the square with w = y + (a1*x + a3)/2 gives w^2 = f(x).
# The three cubics below have discriminants -23, 257 and -16. Counting
# 1 + sum(1 for x,y in F_p if y^2 == f(x)) at p = 11, 13 gives
# (12, 15), (9, 13), (10, 16). Rational torsion injects at both good
# odd primes, so the gcds bound the sizes by 3, 1 and 2 respectively.

# w = y - x + 1. The line y = 2*x leaves x^3 = 0 on substitution,
# hence (0, 0) has order 3 and its inverse is the other affine point.
first = EllipticCurve(4, 0, a1=-2, a2=0, a3=2)
torsion("example 1: torsion points", first, (0, 0), (0, -2))
check("example 1: inverse of (0, 0)", lambda: coordinates(-first(0, 0)), (0, -2))
check("example 1: order of (0, -2)", lambda: first(0, -2).order(), 3)
check("example 1: order of (0, 0)", lambda: first(0, 0).order(), 3)
check("example 1: triple of (0, -2)", lambda: coordinates(3 * first(0, -2)), "O")
torsion("example 1: completed square", EllipticCurve(2, 1, a2=1), (0, 1), (0, -1))

# Write w = y + 2 so that both order-three points have negative y.
shifted = EllipticCurve(2, -3, a2=1, a3=4)
torsion("example 1: torsion after shifting w by 2", shifted, (0, -1), (0, -3))
check("example 1: order of shifted (0, -1)", lambda: shifted(0, -1).order(), 3)
check("example 1: order of shifted (0, -3)", lambda: shifted(0, -3).order(), 3)

# w = y - x. Only the identity can have finite order.
second = EllipticCurve(-5, -3, a1=-2, a2=-1, a3=0)
torsion("example 2: torsion points", second)
check("example 2: order of (-1, 0)", lambda: second(-1, 0).order(), oo)
check("example 2: order of (3, 0)", lambda: second(3, 0).order(), oo)
torsion("example 2: completed square", EllipticCurve(-5, -3))

# w = y + x + 1. At (-1, 0), w = 0, so the point is self-inverse.
third = EllipticCurve(-1, 0, a1=2, a2=0, a3=2)
torsion("example 3: torsion points", third, (-1, 0))
check("example 3: order of (-1, 0)", lambda: third(-1, 0).order(), 2)
check("example 3: order of (0, 0)", lambda: third(0, 0).order(), oo)
check("example 3: order of (1, 0)", lambda: third(1, 0).order(), oo)
torsion("example 3: completed square", EllipticCurve(1, 1, a2=1), (-1, 0))

raise SystemExit(int(failed))
