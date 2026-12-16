"""Check termination and the value F(a) = 2*pi*asin(a) for |a| < 1."""
import signal

from sympy import Integral, Rational, Symbol, asin, cos, integrate, log, pi, sqrt


class Deadline(BaseException):
    pass


def expire(signum, frame):
    raise Deadline


def check(name, seconds, compute, expected, tolerance=1e-20):
    signal.alarm(seconds)
    try:
        result = compute()
        # The report concerns a hang. An unevaluated Integral is a documented
        # fallback, so check its value too, but only after integrate returns.
        if result == expected or abs(result.evalf(30) - expected.evalf(30)) < tolerance:
            print(f"OK [{name}]")
            return True
        detail = f"wrong-result: gave {result}, expected {expected}"
    except Deadline:
        detail = f"timeout: exceeded {seconds} seconds"
    except Exception as exc:
        detail = f"exception: {type(exc).__name__}: {exc}"
    finally:
        signal.alarm(0)
    print(f"BUG [{name}] {' '.join(detail.split())[:500]}")
    return False


signal.signal(signal.SIGALRM, expire)
x = Symbol("x")
c = cos(x)
bounds = (x, 0, pi)
f = log((1 + c/2)/(1 - c/2))/c
g = log((1 + c/3)/(1 - c/3))/c

checks = [
    check("integrate with coefficient one half", 18,
          lambda: integrate(f, bounds), pi**2/3),
    check("integrate with coefficient one third", 15,
          lambda: integrate(g, bounds), 2*pi*asin(Rational(1, 3))),
    check("control, numerical evaluation at one half", 4,
          lambda: Integral(f, bounds).evalf(), pi**2/3, tolerance=1e-14),
    check("control, integrate with heurisch disabled", 12,
          lambda: integrate(f, bounds, heurisch=False), pi**2/3),
    check("control, integrate the parameter derivative at one half", 6,
          lambda: integrate(2/(1 - c**2/4), bounds), 4*pi/sqrt(3)),
]
raise SystemExit(0 if all(checks) else 1)
