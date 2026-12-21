import signal

from sympy import I, S, integrate, oo, pi, simplify, sqrt, symbols


def timeout(signum, frame):
    raise TimeoutError


def check(name, compute, expected):
    signal.alarm(5)
    try:
        value = compute()
        if simplify(value - expected) == 0:
            print(f"OK [{name}]")
            return True
        kind = "wrong-result"
        detail = f"gave {value}, expected {expected}"
    except TimeoutError:
        kind, detail = "timeout", "exceeded 5 seconds"
    except Exception as exc:
        kind, detail = "exception", f"{type(exc).__name__}: {exc}"
    finally:
        signal.alarm(0)
    detail = " ".join(detail.splitlines())
    if len(detail) > 500:
        detail = detail[:497] + "..."
    print(f"BUG [{name}] {kind}: {detail}")
    return False


def integrand(x):
    return 1/x/sqrt(x*x - 1)


def definite(x, a, b):
    return integrate(integrand(x), (x, a, b))


def slope(x, point):
    # Differentiate before substitution so any additive constant cancels.
    return integrate(integrand(x)).diff(x).subs(x, point)


signal.signal(signal.SIGALRM, timeout)
x = symbols("x")
real_x = symbols("x", real=True)
negative_x = symbols("x", negative=True)

# On x < -1 a primitive is asin(1/x). On x > 1 it is -asin(1/x).
checks = [
    ("definite integral: -oo to -2",
     lambda: definite(x, -oo, -2), -pi/6),
    ("definite integral: -oo to -sqrt(2)",
     lambda: definite(x, -oo, -sqrt(2)), -pi/4),
    ("definite integral: control, -2 to -sqrt(2)",
     lambda: definite(x, -2, -sqrt(2)), -pi/12),
    ("definite integral: control, 2 to oo",
     lambda: definite(x, 2, oo), pi/6),
    ("definite integral: control, -oo to -2 with negative x",
     lambda: definite(negative_x, -oo, -2), -pi/6),
    ("antiderivative: derivative at -2",
     lambda: slope(x, -2), -sqrt(3)/6),
    ("antiderivative: derivative at -2 with real x",
     lambda: slope(real_x, -2), -sqrt(3)/6),
    ("antiderivative: control, derivative at -2 with negative x",
     lambda: slope(negative_x, -2), -sqrt(3)/6),
    ("antiderivative: control, derivative at 2",
     lambda: slope(x, 2), sqrt(3)/6),
    ("antiderivative: control, derivative at -0.5",
     lambda: slope(x, -S.Half), 4*I*sqrt(3)/3),
]

results = [check(*case) for case in checks]
raise SystemExit(0 if all(results) else 1)
