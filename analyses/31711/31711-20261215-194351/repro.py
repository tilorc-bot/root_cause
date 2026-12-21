import signal
import sys

from sympy import Symbol, cos, simplify, sin, solve
from sympy.abc import c, x


class CheckTimeout(BaseException):
    pass


def timeout(signum, frame):
    raise CheckTimeout


def check(name, compute, *expected):
    global failed
    signal.alarm(4)
    try:
        actual = compute()
        if actual in expected:
            print(f"OK [{name}]")
            return
        kind = "wrong-result"
        detail = f"gave {actual!r}, expected " + " or ".join(map(repr, expected))
    except CheckTimeout:
        kind, detail = "timeout", "exceeded 4 seconds"
    except Exception as exc:
        kind, detail = "exception", f"{type(exc).__name__}: {exc}"
    finally:
        signal.alarm(0)
    failed = True
    print(f"BUG [{name}] {kind}: {' '.join(detail.split())[:500]}")


signal.signal(signal.SIGALRM, timeout)
failed = False
r = 1/(c + 1) + c/(c + 1)
p = Symbol("p", positive=True)

check("rational identity", lambda: solve([x, r], x), [])
check("trigonometric identity", lambda: solve([x, sin(c)**2 + cos(c)**2], x), [])
check("simplify rational sum", lambda: simplify(r), 1)
# is_constant permits an inconclusive answer when the denominator can vanish.
check("constancy of rational sum", lambda: r.is_constant(), None, True)

check("rational identity with dict=True", lambda: solve([x, r], x, dict=True), [])
check("difference of squares", lambda: solve([x, (c**2 - 1)/(c - 1) - c], x), [])
check("rational sum plus one", lambda: solve([x, r + 1], x), [])

check("rational sum minus one", lambda: solve([x, r - 1], x), {x: 0})
check("positive parameter", lambda: solve([x, r.subs(c, p)], x), [])
check("solve for both symbols", lambda: solve([x, r], x, c), [])

sys.exit(int(failed))
