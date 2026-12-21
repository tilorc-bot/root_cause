"""Check negative even powers of accumulation bounds and oscillatory limits."""

import signal

from sympy import AccumBounds as B, S, Symbol, limit, oo, sin


def timed_out(signum, frame):
    raise TimeoutError


signal.signal(signal.SIGALRM, timed_out)
failed = False


def check(name, compute, expected, seconds=2):
    global failed
    signal.alarm(seconds)
    try:
        actual = compute()
        if actual == expected:
            print(f"OK [{name}]")
            return
        kind = "wrong-result"
        detail = f"gave {actual}, expected {expected}"
    except TimeoutError:
        kind = "timeout"
        detail = f"exceeded {seconds} seconds"
    except Exception as exc:
        kind = "exception"
        detail = f"{type(exc).__name__}: {exc}"
    finally:
        signal.alarm(0)
    failed = True
    detail = " ".join(detail.splitlines())
    if len(detail) > 500:
        detail = detail[:497] + "..."
    print(f"BUG [{name}] {kind}: {detail}")


quarter = S(1)/4
x = Symbol("x")

# The maximum magnitude is 2, so the reciprocal square starts at 1/4.
check("inverse square of (-1, 2)", lambda: B(-1, 2)**-2, B(quarter, oo))
check("zero membership", lambda: 0 in B(-1, 2)**-2, False)
check("one tenth membership", lambda: S(1)/10 in B(-1, 2)**-2, False)
check("one quarter membership", lambda: quarter in B(-1, 2)**-2, True)
check("inverse square sine limit", lambda: limit(sin(1/x)**-2, x, 0),
      B(1, oo), seconds=5)

check("inverse fourth power", lambda: B(-1, 2)**-4, B(S(1)/16, oo))
check("larger magnitude on left", lambda: B(-3, 1)**-2, B(S(1)/9, oo))
check("equal endpoint magnitudes", lambda: B(-1, 1)**-2, B(1, oo))
check("fractional endpoints", lambda: B(-S.Half, S(1)/3)**-2, B(4, oo))

# A nonpositive endpoint might be zero. Test the result at a nonzero value
# without requiring a particular symbolic form for the lower bound.
a = Symbol("a", nonpositive=True)
check("symbolic left endpoint at minus three",
      lambda: (B(a, 2)**-2).subs(a, -3), B(S(1)/9, oo))

check("zero at left endpoint", lambda: B(0, 2)**-2, B(quarter, oo))
check("zero at right endpoint", lambda: B(-2, 0)**-2, B(quarter, oo))
check("strictly positive base", lambda: B(1, 2)**-2, B(quarter, 1))
check("unbounded base", lambda: B(-oo, 2)**-2, B(0, oo))
check("shifted sine limit touching zero",
      lambda: limit((1 + sin(1/x))**-2, x, 0), B(quarter, oo), seconds=5)

# A reciprocal or inverse cube takes arbitrarily large values of both signs.
check("reciprocal across zero", lambda: 1/B(-1, 2), B(-oo, oo))
check("inverse cube across zero", lambda: B(-1, 2)**-3, B(-oo, oo))
check("square of full real bounds", lambda: B(-oo, oo)**2, B(0, oo))
check("reciprocal of square", lambda: 1/(B(-1, 2)**2), B(quarter, oo))

raise SystemExit(int(failed))
