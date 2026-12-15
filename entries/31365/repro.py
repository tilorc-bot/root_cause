"""Sign of definite integrals with powers of x - 1 on [0, 1]."""

import multiprocessing
import signal
import time
from functools import partial

import sympy as sp


def cases():
    x = sp.Symbol("x", real=True)
    p = sp.Symbol("x", positive=True)
    pi = sp.pi

    def weight(t):
        return sp.sqrt(t) * sp.sqrt(1 - t)

    def derivative_form(t):
        return t * (1 - t) * sp.diff((1 - t)**2, t)**2 * weight(t)

    def integral(name, expr, expected, var=x, **options):
        return name, partial(sp.integrate, expr, (var, 0, 1), **options), expected

    # Integral of x**a * (1-x)**b * (x-1)**n * weight(x) is
    # (-1)**n * B(a + 3/2, b + n + 3/2). Use B(u,v) = Gamma(u)Gamma(v)/Gamma(u+v).
    w = weight(x)
    square = (x - 1)**2 * w
    derivative = derivative_form(x)
    rewritten = 4 * x * (1 - x)**3 * w
    yield "derivative forms agree", partial(sp.simplify, derivative - rewritten), 0
    for label, expr, expected in [
        ("square", square, 5*pi/128),
        ("squared derivative", derivative, 7*pi/256),
    ]:
        yield integral(label + " default", expr, expected)
        yield integral(label + " meijerg=True", expr, expected, meijerg=True)
        yield integral(label + " meijerg=False", expr, expected, meijerg=False)
        yield integral(label + " manual=True", expr, expected, manual=True)

    yield integral("rewritten derivative", rewritten, 7*pi/256)
    yield integral("square times (1-x)", (1 - x)*square, 7*pi/256)
    yield integral("square times x*(1-x)", x*(1 - x)*square, 7*pi/1024)
    yield integral("scaled square", (2*x - 2)**2 * w, 5*pi/32)
    yield integral("square positive symbol", (p - 1)**2 * weight(p), 5*pi/128, p)
    yield integral("squared derivative positive symbol", derivative_form(p), 7*pi/256, p)

    yield integral("fourth power", (x - 1)**4 * w, 21*pi/1024)
    yield integral("first power", (x - 1) * w, -pi/16)
    yield integral("reversed square", (1 - x)**2 * w, 5*pi/128)
    yield integral("weight alone", w, pi/8)
    # Dropping one radical gives B(1, 7/2) or B(3/2, 3).
    yield integral("square without sqrt(x)", (x - 1)**2 * sp.sqrt(1 - x), sp.Rational(2, 7))
    yield integral("square without sqrt(1-x)", (x - 1)**2 * sp.sqrt(x), sp.Rational(16, 105))


class CheckTimeout(BaseException):
    pass


def timed_out(signum, frame):
    raise CheckTimeout


def check(name, compute, expected, deadline):
    signal.signal(signal.SIGALRM, timed_out)
    try:
        remaining = deadline - time.monotonic()
        if remaining <= 0:
            raise CheckTimeout
        signal.setitimer(signal.ITIMER_REAL, min(20, remaining))
        actual = compute()
        if actual == expected or sp.simplify(actual - expected) == 0:
            return f"OK [{name}]"
        detail = f"wrong-result: gave {str(actual)[:400]}, expected {expected}"
    except CheckTimeout:
        detail = "timeout: exceeded check or script time limit"
    except Exception as exc:
        message = " ".join(str(exc).split())
        detail = f"exception: {type(exc).__name__}: {message}"[:500]
    finally:
        signal.setitimer(signal.ITIMER_REAL, 0)
    return f"BUG [{name}] {detail}"


if __name__ == "__main__":
    # Two workers keep the slower symbolic integrals within the one-minute budget.
    deadline = time.monotonic() + 55
    with multiprocessing.get_context("fork").Pool(2) as pool:
        lines = pool.starmap(check, [(*case, deadline) for case in cases()], chunksize=1)
    for line in lines:
        print(line)
    raise SystemExit(int(any(line.startswith("BUG") for line in lines)))
