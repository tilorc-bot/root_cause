import signal

from sympy import Rational, Symbol, integrate, sqrt


x = Symbol("x")
TIME_LIMIT = 8


class CheckTimeout(BaseException):
    pass


def timed_out(signum, frame):
    raise CheckTimeout


def check(name, radicand, lower, upper, expected):
    signal.alarm(TIME_LIMIT)
    try:
        f = sqrt(radicand) * sqrt(1 / radicand)
        result = integrate(f, (x, lower, upper))
        if result == expected or (result - expected).simplify() == 0:
            print(f"OK [{name}]")
            return True
        kind = "wrong-result"
        detail = f"gave {result}, expected {expected}"
    except CheckTimeout:
        kind = "timeout"
        detail = f"exceeded {TIME_LIMIT} seconds"
    except Exception as exc:
        kind = "exception"
        detail = f"{type(exc).__name__}: {exc}"
    finally:
        signal.alarm(0)

    detail = " ".join(detail.splitlines())
    if len(detail) > 500:
        detail = detail[:497] + "..."
    print(f"BUG [{name}] {kind}: {detail}")
    return False


if __name__ == "__main__":
    signal.signal(signal.SIGALRM, timed_out)
    # For a positive radicand the product is 1. For a negative one,
    # each principal square root contributes a factor of I, giving -1.
    checks = [
        check("reported integral", 2 - x, 0, 1, 1),
        check("strictly positive limits", 2 - x, 1, Rational(3, 2), Rational(1, 2)),
        check("nonpositive limits", 2 - x, -1, 0, 1),
        check("reflected integral", 2 + x, -1, 0, 1),
        check("reflected radicand only", 2 + x, 0, 1, 1),
        check("negative radicands", x - 2, 0, 1, -1),
    ]
    raise SystemExit(0 if all(checks) else 1)
