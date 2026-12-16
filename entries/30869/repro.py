"""Bound the symbolic integrations for SymPy issue 30869."""
import signal

from sympy import Integral, Rational, asin, cos, integrate, log, pi, sqrt
from sympy.abc import x


class Deadline(BaseException):
    pass


def expire(signum, frame):
    raise Deadline


def check(name, seconds, compute, expected):
    signal.alarm(seconds)
    try:
        got = compute()
        # A prompt unevaluated Integral is a documented fallback. Check
        # its value by quadrature without calling doit() again.
        if got.has(Integral):
            got = got.evalf(25)
        if got.is_Float:
            matches = abs(got - expected.evalf(25)) < Rational(1, 10**20)
        else:
            matches = (got - expected).simplify() == 0
        if matches:
            print(f"OK [{name}]", flush=True)
            return True
        kind, detail = "wrong-result", f"gave {got}, expected {expected}"
    except Deadline:
        kind, detail = "timeout", f"no result within {seconds} seconds"
    except Exception as exc:
        kind, detail = "exception", f"{type(exc).__name__}: {exc}"
    finally:
        signal.alarm(0)
    print(f"BUG [{name}] {kind}: {' '.join(detail.split())[:500]}", flush=True)
    return False


signal.signal(signal.SIGALRM, expire)
c = cos(x)
bounds = (x, 0, pi)
f = log((1 + c/2) / (1 - c/2)) / c
g = log((1 + c/3) / (1 - c/3)) / c

# F(a) = 2*pi*asin(a) for the coefficient a of cos(x) inside the log.
results = [
    check("reported integral", 16, lambda: integrate(f, bounds), pi**2/3),
    check("coefficient one third", 16, lambda: integrate(g, bounds),
          2*pi*asin(Rational(1, 3))),
    check("reported integral with heurisch disabled", 10,
          lambda: integrate(f, bounds, heurisch=False), pi**2/3),
    check("direct numerical quadrature", 4,
          lambda: Integral(f, bounds).evalf(25), pi**2/3),
    check("parameter derivative at one half", 6,
          lambda: integrate(2/(1 - c**2/4), bounds), 4*pi/sqrt(3)),
]
raise SystemExit(int(not all(results)))
