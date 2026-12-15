import signal

from sympy import S, Symbol, atan, exp, floor, limit, pi


class CheckTimeout(BaseException):
    pass


def timed_out(signum, frame):
    raise CheckTimeout


def check(name, expr, point, direction, expected):
    signal.alarm(3)
    try:
        result = limit(expr, x, point, direction)
    except CheckTimeout:
        print(f"BUG [{name}] timeout: exceeded 3 seconds")
        return False
    except Exception as exc:
        if expected is ValueError and isinstance(exc, ValueError):
            print(f"OK [{name}]")
            return True
        detail = " ".join(f"{type(exc).__name__}: {exc}".split())
        print(f"BUG [{name}] exception: {detail[:500]}")
        return False
    finally:
        signal.alarm(0)

    if result == expected:
        print(f"OK [{name}]")
        return True
    target = "ValueError" if expected is ValueError else str(expected)
    detail = f"gave {result}, expected {target}"
    print(f"BUG [{name}] wrong-result: {detail[:500]}")
    return False


signal.signal(signal.SIGALRM, timed_out)
x = Symbol("x")
angle = atan(1/x)
step = floor(x)
results = []

# Each expression has a jump at zero with distinct finite one-sided limits.
for label, expr, left, right in [
    ("atan reciprocal", angle, -pi/2, pi/2),
    ("exp atan reciprocal", exp(angle), exp(-pi/2), exp(pi/2)),
    ("floor", step, -1, 0),
    ("exp floor", exp(step), exp(-1), 1),
]:
    results.append(check(f"{label} left at zero", expr, 0, "-", left))
    results.append(check(f"{label} right at zero", expr, 0, "+", right))
    results.append(check(f"{label} two-sided at zero", expr, 0, "+-", ValueError))

# The reciprocal square tends to positive infinity from either side.
results.append(check("exp atan reciprocal square two-sided at zero",
                     exp(atan(1/x**2)), 0, "+-", exp(pi/2)))

# floor(x) is zero throughout (0, 1), including just below the next jump.
results.append(check("exp floor two-sided at one half", exp(step), S.Half, "+-", 1))
results.append(check("exp floor left at one", exp(step), 1, "-", 1))

raise SystemExit(0 if all(results) else 1)
