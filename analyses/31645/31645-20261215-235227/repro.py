"""Check conditioning on empty events and nearby well-defined events."""
import signal

from sympy import Rational, S, oo, pi, sqrt
from sympy.stats import Bernoulli, Die, E, Normal, P, density, given, variance


def timed_out(signum, frame):
    raise TimeoutError("exceeded 2 seconds")


signal.signal(signal.SIGALRM, timed_out)
failed = False


def check(name, compute, expected=S.NaN):
    """Accept either nan or a ValueError for an undefined conditional law."""
    global failed
    try:
        signal.alarm(2)
        result = compute()
        if result == expected:
            print(f"OK [{name}]")
            return
        want = "nan or ValueError" if expected is S.NaN else str(expected)
        kind, detail = "wrong-result", f"gave {result}, expected {want}"
    except TimeoutError as exc:
        kind, detail = "timeout", str(exc)
    except Exception as exc:
        if expected is S.NaN and isinstance(exc, ValueError):
            print(f"OK [{name}]")
            return
        kind, detail = "exception", f"{type(exc).__name__}: {exc}"
    finally:
        signal.alarm(0)
    failed = True
    print(f"BUG [{name}] {kind}: {' '.join(detail.splitlines())[:500]}")


def die_density(condition):
    # Preserve an undefined result at either step before accessing .dict.
    rv = given(D, condition)
    if rv is S.NaN:
        return rv
    law = density(rv)
    return law if law is S.NaN else law.dict


D = Die("D", 6)
B = Bernoulli("B", 0)
N = Normal("N", 0, 1)
M = Normal("M", 3, 1)

check("Die self-conditioning: D > 6", lambda: P(D > 6, D > 6))
check("Die self-conditioning: D > 5", lambda: P(D > 5, D > 5), 1)
check("Die self-conditioning: unconditional D > 6", lambda: P(D > 6), 0)
# Here the event contains a listed outcome, but its weight is zero.
check("Bernoulli self-conditioning: zero mass", lambda: P(B > 0, B > 0))

check("Die probability: D > 3 given D > 6", lambda: P(D > 3, D > 6))
check("Die probability: D > 3 given D < 1", lambda: P(D > 3, D < 1))
check("Die probability: D > 3 given D > 2", lambda: P(D > 3, D > 2), Rational(3, 4))
check("Die probability: D > 6 given D > 5", lambda: P(D > 6, D > 5), 0)

# Given D > 4, faces 5 and 6 are equally likely.
check("Die mean: D > 6", lambda: E(D, D > 6))
check("Die mean: D > 4", lambda: E(D, D > 4), Rational(11, 2))
check("Shifted die mean: add 10 given D > 6", lambda: E(D + 10, D > 6))
check("Shifted die mean: subtract 2 given D < 1", lambda: E(D - 2, D < 1))
check("Shifted die mean: add 10 given D > 4", lambda: E(D + 10, D > 4), Rational(31, 2))
check("Die variance: D > 6", lambda: variance(D, D > 6))
check("Die variance: D > 5", lambda: variance(D, D > 5), 0)
check("Die variance: D > 4", lambda: variance(D, D > 4), Rational(1, 4))
check("Die density: D > 6", lambda: die_density(D > 6))
check("Die density: D > 4", lambda: die_density(D > 4), {5: S.Half, 6: S.Half})

check("Normal probability: N > 0 given N > oo", lambda: P(N > 0, N > oo))
check("Normal probability: unconditional N > oo", lambda: P(N > oo), 0)
check("Normal probability: N > 0 given N < 0", lambda: P(N > 0, N < 0), 0)
check("Normal mean: N > oo", lambda: E(N, N > oo))
check("Normal mean: M > oo with mean 3", lambda: E(M, M > oo))
check("Normal mean: N > 0", lambda: E(N, N > 0), sqrt(2 / pi))

raise SystemExit(int(failed))
