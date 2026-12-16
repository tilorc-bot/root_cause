"""Check manualintegrate by differentiating even partially evaluated results."""

import signal

from sympy import Symbol, csc, sec, trigsimp
from sympy.integrals.manualintegrate import manualintegrate


x = Symbol("x")
cases = [
    ("x**2*sec(2*x + 1): reported call", x**2*sec(2*x + 1), 12),
    ("x**2*sec(2*x + 1): slope 3", x**2*sec(3*x + 1), 10),
    ("x**2*sec(2*x + 1): cosecant", x**2*csc(2*x + 1), 10),
    ("x**2*sec(2*x + 1): linear factor", x*sec(2*x + 1), 9),
    ("x**2*sec(x): reported control", x**2*sec(x), 4),
    ("x**2*sec(x): scale only", x**2*sec(2*x), 5),
    ("x**2*sec(x): shift only", x**2*sec(x + 1), 5),
]


class CheckTimeout(BaseException):
    pass


def expire(signum, frame):
    raise CheckTimeout


def check(name, integrand, seconds):
    signal.alarm(seconds)
    try:
        result = manualintegrate(integrand, x)
        residual = trigsimp(result.diff(x) - integrand)
        if residual == 0:
            print(f"OK [{name}]")
            return True
        kind = "wrong-result"
        detail = f"derivative minus integrand should be zero, got {residual}"
    except CheckTimeout:
        kind = "timeout"
        detail = f"exceeded {seconds} seconds"
    except Exception as exc:
        kind = "exception"
        detail = f"{type(exc).__name__}: {exc}"
    finally:
        signal.alarm(0)
    detail = " ".join(detail.split())
    if len(detail) > 500:
        detail = detail[:497] + "..."
    print(f"BUG [{name}] {kind}: {detail}")
    return False


if __name__ == "__main__":
    signal.signal(signal.SIGALRM, expire)
    outcomes = [check(*case) for case in cases]
    raise SystemExit(0 if all(outcomes) else 1)
