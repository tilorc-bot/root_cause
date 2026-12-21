"""Check finite Kronecker delta sums under the documented Karr convention."""

import signal

from sympy import KroneckerDelta, Sum, symbols


def timeout(signum, frame):
    raise TimeoutError


signal.signal(signal.SIGALRM, timeout)
failed = False


def check(name, compute, expected):
    global failed
    signal.alarm(4)
    try:
        actual = compute()
        if actual == expected:
            print(f"OK [{name}]")
            return
        detail = f"wrong-result: gave {actual}, expected {expected}"
    except TimeoutError:
        detail = "timeout: exceeded 4 seconds"
    except Exception as exc:
        detail = f"exception: {type(exc).__name__}: {exc}"
    finally:
        signal.alarm(0)
    failed = True
    print(f"BUG [{name}] {' '.join(detail.split())[:500]}")


i, n, m = symbols("i n m", integer=True)
s = Sum(KroneckerDelta(i, 1), (i, 2, n))
check("doit then substitute n=0", lambda: s.doit().subs(n, 0), -1)
check("substitute n=0 then doit", lambda: s.subs(n, 0).doit(), -1)
check("longer reversed sum n=-2", lambda: s.doit().subs(n, -2), -1)
check("empty sum n=1", lambda: s.doit().subs(n, 1), 0)
check("forward sum misses 1", lambda: s.doit().subs(n, 3), 0)

# Reversed sums exclude both endpoints. Forward sums include them.
at_zero = Sum(KroneckerDelta(i, 0), (i, 2, n))
at_two = Sum(KroneckerDelta(i, 2), (i, 2, n))
check("reversed sum excludes 0", lambda: at_zero.doit().subs(n, 0), 0)
check("reversed sum excludes 2", lambda: at_two.doit().subs(n, 0), 0)
check("reversed sum includes 0 at n=-1", lambda: at_zero.doit().subs(n, -1), -1)
check("forward singleton includes 2", lambda: at_two.doit().subs(n, 2), 1)

lower = Sum(KroneckerDelta(i, 1), (i, m, 0))
both = Sum(KroneckerDelta(i, 1), (i, m, n))
check("symbolic lower bound", lambda: lower.doit().subs(m, 2), -1)
check("both bounds symbolic reversed", lambda: both.doit().subs({m: 2, n: 0}), -1)
check("both bounds symbolic forward", lambda: both.doit().subs({m: 0, n: 2}), 1)

raise SystemExit(int(failed))
