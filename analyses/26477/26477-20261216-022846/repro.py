"""Check beta integrals on the real unit interval for issue 26477."""
import signal

import sympy as sp
from sympy.integrals.meijerint import _meijerint_indefinite_1, meijerint_indefinite

x, y = sp.symbols("x y", positive=True)
z = sp.Symbol("z", real=True)
half = sp.S.Half
root = sp.sqrt(1 - z)
exact = z**(x - half) * root
shifted = z**(x + 0.5 - 1) * (1 - z)**(y - 1)


def beta(a, b):
    return sp.gamma(a) * sp.gamma(b) / sp.gamma(a + b)


def integral(f):
    return sp.Integral(f, (z, 0, 1)).doit().simplify()


def endpoints(shift=None):
    if shift is None:
        primitive = meijerint_indefinite(exact, z)
    else:
        # Evaluate each candidate from the comment in the original variable.
        primitive = _meijerint_indefinite_1(exact.subs(z, z + shift), z)
        primitive = primitive.subs(z, z - shift)
    return (primitive.subs(z, 1) - primitive.subs(z, 0)).simplify()


def expired(signum, frame):
    raise TimeoutError


signal.signal(signal.SIGALRM, expired)
failed = False


def check(name, compute, expected, seconds=4):
    global failed
    signal.alarm(seconds)
    try:
        got = compute()
        # The float examples contain exactly representable halves and integers.
        # Preserve the float inputs through integration and simplification.
        normalized = got.xreplace({n: sp.Rational(n) for n in got.atoms(sp.Float)})
        if (normalized / expected).simplify() == 1:
            print(f"OK [{name}]")
            return
        kind = "wrong-result"
        detail = f"gave {got}, expected {expected}"
    except TimeoutError:
        kind, detail = "timeout", f"exceeded {seconds} seconds"
    except Exception as exc:
        kind, detail = "exception", f"{type(exc).__name__}: {exc}"
    finally:
        signal.alarm(0)
    failed = True
    print(f"BUG [{name}] {kind}: {' '.join(detail.split())[:500]}")


check("symbolic y: control, unshifted beta integral",
      lambda: integral(z**(x - 1) * (1 - z)**(y - 1)), beta(x, y), seconds=10)
check("symbolic y: float half shift",
      lambda: integral(shifted), beta(x + half, y))
check("symbolic y: control, exact half shift",
      lambda: integral(z**(x - half) * (1 - z)**(y - 1)), beta(x + half, y))

expected_root = beta(x + half, 3 * half)
check("square root: float half shift",
      lambda: integral(z**(x - 0.5) * root), expected_root)
check("square root: control, set y after integration",
      lambda: integral(shifted).subs(y, 3 * half), expected_root)
check("square root: control, set x to one half before integration",
      lambda: integral(exact.subs(x, half)), sp.Rational(2, 3))
check("square root: unshifted exponent",
      lambda: integral(z**(x - 1) * root), beta(x, 3 * half))

check("exact half: definite integral", lambda: integral(exact), expected_root)
check("exact half: meijerint_indefinite endpoints", endpoints, expected_root)
check("exact half: control, candidate centered at zero",
      lambda: endpoints(0), expected_root)
check("exact half: candidate centered at one",
      lambda: endpoints(1), expected_root)
check("exact half: control, reflect z about the midpoint",
      lambda: integral(exact.subs(z, 1 - z)), expected_root)
check("exact half: cube root instead of square root",
      lambda: integral(z**(x - half) * (1 - z)**sp.Rational(1, 3)),
      beta(x + half, sp.Rational(4, 3)))

raise SystemExit(int(failed))
