from sympy import Rational
from sympy.ntheory.elliptic_curve import EllipticCurve


def check(label, a, b, modulus, prop, expected):
    name = f"{label} {prop}"
    try:
        actual = getattr(EllipticCurve(a, b, modulus=modulus), prop)
        if actual == expected:
            print(f"OK [{name}]")
            return True
        detail = f"wrong-result: gave {actual}, expected {expected}"
    except Exception as exc:
        detail = f"exception: {type(exc).__name__}: {exc}"
    print(f"BUG [{name}] {' '.join(detail.splitlines())[:500]}")
    return False


# Expected discriminants are -16*(4*a**3 + 27*b**2) in the given field.
# Each row gives a label, a, b, modulus (0 for QQ), and discriminant.
cases = [
    ("reported", Rational(1, 8), 0, 0, Rational(-1, 8)),
    ("opposite sign", Rational(-1, 8), 0, 0, Rational(1, 8)),
    ("fractional constant", 0, Rational(1, 24), 0, Rational(-3, 4)),
    ("below minus one", Rational(1, 3), 0, 0, Rational(-64, 27)),
    ("exactly minus one", Rational(1, 4), 0, 0, -1),
    ("double root at one half", Rational(-3, 4), Rational(1, 4), 0, 0),
    ("integer coefficients", 1, 0, 0, -64),
    ("modulo five", 1, 0, 5, 1),
]

passed = True
for label, a, b, modulus, delta in cases:
    passed &= check(label, a, b, modulus, "discriminant", delta)
    passed &= check(label, a, b, modulus, "is_singular", delta == 0)

raise SystemExit(0 if passed else 1)
