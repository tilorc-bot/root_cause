"""Check manual antiderivatives, allowing unevaluated integrals."""

import signal

from sympy import Symbol, cos, csc, sec, trigsimp
from sympy.integrals.manualintegrate import manualintegrate


class CheckTimeout(BaseException):
    pass


def timed_out(signum, frame):
    raise CheckTimeout


def check(f, seconds):
    name = str(f)
    signal.alarm(seconds)
    try:
        result = manualintegrate(f, x)
        # An indefinite integral is determined only up to a constant.
        derivative = result.diff(x)
        if trigsimp((derivative - f).rewrite(cos)) != 0:
            detail = f"expected derivative {f}, got {derivative}"
            kind = "wrong-result"
        else:
            print(f"OK [{name}]")
            return True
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


x = Symbol("x")
signal.signal(signal.SIGALRM, timed_out)
cases = [
    (x**2*sec(2*x + 1), 11),
    (x**2*sec(x), 4),
    (x**2*sec(2*x), 5),
    (x**2*sec(x + 1), 5),
    (x*sec(2*x + 1), 8),
    (x**2*sec(3*x + 1), 10),
    (x**2*csc(2*x + 1), 10),
]
passed = [check(f, seconds) for f, seconds in cases]
raise SystemExit(0 if all(passed) else 1)
