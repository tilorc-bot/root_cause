"""Rational torsion on the three curves in #31417 and equivalent models."""

import signal

from sympy import QQ, oo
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
        kind = "wrong-result"
        detail = f"gave {actual}, expected {expected}"
    except TimeoutError as exc:
        kind, detail = "timeout", str(exc)
    except Exception as exc:
        kind, detail = "exception", f"{type(exc).__name__}: {exc}"
    finally:
        signal.alarm(0)
    failed = True
    detail = " ".join(detail.split())[:500].rstrip()
    print(f"BUG [{name}] {kind}: {detail}")


def coordinates(point):
    if point.z == 0:
        return "O"
    return (QQ.to_sympy(point.x / point.z), QQ.to_sympy(point.y / point.z))


def torsion(name, curve, *affine):
    # Ignore enumeration order but retain duplicates.
    def points():
        return sorted(map(coordinates, curve.torsion_points()), key=str)

    check(name, points, sorted(["O", *affine], key=str))


# Counting affine solutions plus O over F_3 and F_11 gives (3, 12),
# (4, 9), (6, 10). Both primes are good (discriminants -368, 4112,
# -256), so rational torsion has size dividing the respective gcd.
first = EllipticCurve(4, 0, a1=-2, a2=0, a3=2)
second = EllipticCurve(-5, -3, a1=-2, a2=-1)
third = EllipticCurve(-1, 0, a1=2, a3=2)

# Substituting y = -2 leaves x**3 = 0. The flex and its inverse
# therefore account for both nonidentity points of order three.
torsion("first curve torsion", first, (0, 0), (0, -2))
check("first curve inverse of (0, 0)", lambda: coordinates(-first(0, 0)), (0, -2))
check("first curve triple of (0, -2)", lambda: coordinates(3 * first(0, -2)), "O")
check("first curve order of (0, -2)", lambda: first(0, -2).order(), 3)
check("first curve order of (0, 0)", lambda: first(0, 0).order(), 3)

torsion("second curve torsion", second)
check("second curve order of (-1, 0)", lambda: second(-1, 0).order(), oo)
check("second curve order of (3, 0)", lambda: second(3, 0).order(), oo)

# At x = -1 the third equation is y**2 = 0, so (-1, 0) is its own inverse.
torsion("third curve torsion", third, (-1, 0))
check("third curve order of (-1, 0)", lambda: third(-1, 0).order(), 2)
check("third curve order of (0, 0)", lambda: third(0, 0).order(), oo)
check("third curve order of (1, 0)", lambda: third(1, 0).order(), oo)

# These coordinate changes fix O and preserve orders. With Y = y + 5
# both orders are correct on master even though neither point is listed.
shifted = EllipticCurve(-6, -15, a1=-2, a3=-8)
torsion("first torsion with Y = y + 5", shifted, (0, 3), (0, 5))
check("shifted first curve order of (0, 3)", lambda: shifted(0, 3).order(), 3)
check("shifted first curve order of (0, 5)", lambda: shifted(0, 5).order(), 3)

torsion("first torsion with Y = y + 1", EllipticCurve(2, 1, a1=-2),
        (0, -1), (0, 1))
torsion("second torsion with Y = y - x", EllipticCurve(-5, -3))
torsion("third torsion with Y = y + x + 1", EllipticCurve(1, 1, a2=1),
        (-1, 0))

raise SystemExit(int(failed))
