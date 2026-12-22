"""Checks for SymPy issue 30688: reduce_inequalities divides by a factor
without knowing its sign and returns the wrong side of the bound."""
import signal
import sys

from sympy import Ge, Rational, S, reduce_inequalities, solve, symbols

LIMIT = 15  # seconds per check


class Timeout(BaseException):
    pass


def _alarm(signum, frame):
    raise Timeout


signal.signal(signal.SIGALRM, _alarm)
failed = False


def check(name, func):
    """func returns None when all is well, otherwise a description."""
    global failed
    signal.alarm(LIMIT)
    try:
        detail = func()
        kind = "wrong-result"
    except Timeout:
        kind, detail = "timeout", "no result after %d s" % LIMIT
    except Exception as e:
        kind = "exception"
        detail = " ".join(("%s: %s" % (type(e).__name__, e)).split())
    finally:
        signal.alarm(0)
    if detail is None:
        print("OK [%s]" % name)
    else:
        failed = True
        print("BUG [%s] %s: %s" % (name, kind, detail))


# Finite real points (x, y), on both sides of and on y = 1/(x**2 + 1).
XS = [S(-2), S(0), Rational(1, 2), S(3)]
YS = [S(-1), S(0), Rational(1, 10), Rational(1, 5), Rational(4, 5), S(1), S(2)]


def differs(result, x, y, truth):
    """Compare truth values, so any equivalent form of the answer passes,
    including the inequality returned unsolved."""
    for a in XS:
        for b in YS:
            got = S(result).subs({x: a, y: b}, simultaneous=True)
            want = truth(a, b)
            if got not in (S.true, S.false):
                return "%s is undecided at x=%s, y=%s" % (result, a, b)
            if (got == S.true) != want:
                return ("got %s, which is %s at x=%s, y=%s where the "
                        "inequality is %s" % (result, got, a, b, want))
    return None


def reduce_for_y(**assumptions):
    x, y = symbols("x y", **assumptions)
    result = reduce_inequalities(Ge(x**2*y + y, 1), y)
    return differs(result, x, y, lambda a, b: bool(a**2*b + b >= 1))


def solve_unknown_sign():
    x, y = symbols("x y")
    result = solve(x*y < 1, x)
    return differs(result, x, y, lambda a, b: bool(a*b < 1))


check("x**2*y + y >= 1 for y", reduce_for_y)
check("control, same inequality with real=True symbols",
      lambda: reduce_for_y(real=True))
check("control, x*y < 1 for x", solve_unknown_sign)

sys.exit(1 if failed else 0)
