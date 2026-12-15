import signal

from sympy import Rational, Symbol, integrate, simplify, sqrt


class CheckTimeout(BaseException):
    pass


def time_limit(signum, frame):
    raise CheckTimeout


def check(name, base, lower, upper, expected):
    signal.alarm(8)
    try:
        result = integrate(sqrt(base) * sqrt(1 / base), (x, lower, upper))
        if simplify(result - expected) == 0:
            print(f"OK [{name}]")
            return True
        detail = f"wrong-result: gave {result}, expected {expected}"
    except CheckTimeout:
        detail = "timeout: exceeded 8 seconds"
    except Exception as exc:
        detail = f"exception: {type(exc).__name__}: {exc}"
    finally:
        signal.alarm(0)
    print(f"BUG [{name}] {' '.join(detail.splitlines())[:500]}")
    return False


x = Symbol("x")
signal.signal(signal.SIGALRM, time_limit)
# Each base has constant sign on its interval. The product is 1 for
# positive bases and -1 for negative bases (both roots contain a factor i).
checks = [
    check("reported", 2 - x, 0, 1, 1),
    check("strictly positive bounds", 2 - x, 1, Rational(3, 2), Rational(1, 2)),
    check("same integrand left of zero", 2 - x, -1, 0, 1),
    check("reflected across zero", 2 + x, -1, 0, 1),
    check("increasing positive base", 2 + x, 0, 1, 1),
    check("negative base", x - 2, 0, 1, -1),
]
raise SystemExit(0 if all(checks) else 1)
