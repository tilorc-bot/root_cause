"""Check point orders separately from the multiples that witness them."""
from collections import Counter
import signal

from sympy import Rational as R, oo
from sympy.ntheory.elliptic_curve import EllipticCurve


failed = False


def expired(signum, frame):
    raise TimeoutError


signal.signal(signal.SIGALRM, expired)


def check(name, compute, expected, seconds=1):
    global failed
    signal.alarm(seconds)
    try:
        actual = compute()
        if actual == expected:
            print(f"OK [{name}]")
            return
        kind = "wrong-result"
        detail = f"gave {actual}, expected {expected}"
    except TimeoutError:
        kind, detail = "timeout", f"exceeded {seconds} s"
    except Exception as exc:
        kind, detail = "exception", f"{type(exc).__name__}: {exc}"
    finally:
        signal.alarm(0)
    failed = True
    print(f"BUG [{name}] {kind}: {' '.join(detail.split())[:500]}")


def coordinates(point, modulus=0):
    # Compare mathematical points independently of object identity and display.
    if point.z == 0:
        return "O"
    x, y = point.x / point.z, point.y / point.z
    if modulus:
        return int(x) % modulus, int(y) % modulus
    return R(x), R(y)


def point_checks(name, curve, xyz, order, multiples=None):
    check(f"{name} order", lambda: curve(*xyz).order(), order)
    targets = dict(multiples or {})
    if order != oo:
        targets[order] = "O"
    for n, target in targets.items():
        check(f"{name} {n}P",
              lambda: coordinates(n * curve(*xyz), curve.modulus), target)


def torsion_check(name, curve, expected):
    check(name, lambda: Counter(coordinates(p) for p in curve.torsion_points()),
          Counter(expected), seconds=5)


# Good reductions have 1 + #{(x,y): y^2 = x^3 - 3x + 3 mod p}
# equal to 23 at p=17 and 25 at p=19. Thus rational torsion is trivial.
e = EllipticCurve(-3, 3)
point_checks("1a QQ (1,1)", e, (1, 1), oo,
             {2: (-2, -1), 3: (R(13, 9), R(-35, 27))})
torsion_check("1a QQ torsion points", e, ["O"])
point_checks("1a inverse", e, (1, -1), oo)
point_checks("1a double", e, (-2, -1), oo)
point_checks("infinity", e, (0, 1, 0), 1)

# Over F5 the affine points are (0, ±1), (1, ±2), (3, ±2).
# Including O gives a group of prime order 7.
f = EllipticCurve(2, 1, modulus=5)
point_checks("1b F5 (1,2)", f, (1, 2), 7,
             {2: (3, 3), 3: (0, 1), 6: (1, 3)})
point_checks("1b F5 (0,1)", f, (0, 1), 7)

# On y^2 + y = x^3 - x^2 the tangent y=0 gives 2P=(1,-1).
# The line y=-x gives 3P=(1,0)=-2P, hence P has order 5.
g = EllipticCurve(0, 0, a2=-1, a3=1)
point_checks("2a QQ (0,0)", g, (0, 0), 5,
             {2: (1, -1), 3: (1, 0), 4: (0, -1)})
point_checks("2a inverse", g, (0, -1), 5)

# Completing the square gives (y+k)^2 = x^3 + x in each case.
for k in (1, 2):
    curve = EllipticCurve(1, -k*k, a3=2*k)
    point_checks(f"2b QQ (0,{-k})", curve, (0, -k), 2)

# (X,Y)=(4x,8y) carries the fractional example to Y^2=X^3+1.
# There (2,3) doubles to (0,1) and triples to (-1,0) of order 2.
h = EllipticCurve(0, R(1, 64))
point_checks("3 fractional QQ", h, (R(1, 2), R(3, 8)), 6,
             {2: (0, R(1, 8)), 3: (R(-1, 4), 0), 5: (R(1, 2), R(-3, 8))})
point_checks("3 fractional double", h, (0, R(1, 8)), 3)
short = EllipticCurve(0, 1)
point_checks("integral short (2,3)", short, (2, 3), 6)
point_checks("integral short (-1,0)", short, (-1, 0), 2)
point_checks("integral short (0,1)", short, (0, 1), 3)
# Good reduction at 5 has six points, all accounted for by this cycle.
torsion_check("integral short torsion points", short,
              ["O", (-1, 0), (0, 1), (0, -1), (2, 3), (2, -3)])

# The substitution Y=y+2x in the same short curve preserves orders.
sheared = EllipticCurve(0, 1, a1=4, a2=-4)
point_checks("nonzero a1 (2,-1)", sheared, (2, -1), 6, {2: (0, 1)})
point_checks("nonzero a1 (-1,2)", sheared, (-1, 2), 2)

# Even with integral coefficients and integral P and 2P, the triple
# can be fractional. Here 3P is self-inverse and 2P is not O.
general = EllipticCurve(0, 0, a1=5, a3=1)
point_checks("integral general with fractional triple", general, (-2, 8), 6,
             {2: (0, -1), 3: (R(-1, 4), R(1, 8))})

raise SystemExit(int(failed))
