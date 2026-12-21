"""Compare real solution sets so equivalent Boolean expressions agree."""

import signal

from sympy import Eq, FiniteSet, Interval, Matrix, Ne, S, oo, solve, symbols, zeros


x = symbols("x", real=True)
vector = Matrix([x, -x])
zero = zeros(2, 1)
condition = Ne(vector, zero)
single = Ne(Matrix([x]), zeros(1, 1))
scaled = Ne(Matrix([x, -2*x]), zero)
scalar = Ne(x, 0)
nonzero = S.Reals - FiniteSet(0)
positive = Interval.open(0, oo)


def solutions(system):
    result = solve(system, x)
    if isinstance(result, dict):
        return FiniteSet(result[x])
    return result.as_set()


def expired(signum, frame):
    raise TimeoutError("check exceeded 3 seconds")


def check(name, compute, expected):
    signal.alarm(3)
    try:
        actual = compute()
        if actual == expected:
            print(f"OK [{name}]")
            return True
        kind = "wrong-result"
        detail = f"gave {actual}, expected {expected}"
    except TimeoutError as exc:
        kind, detail = "timeout", str(exc)
    except Exception as exc:
        kind, detail = "exception", f"{type(exc).__name__}: {exc}"
    finally:
        signal.alarm(0)
    print(f"BUG [{name}] {kind}: {' '.join(detail.split())[:500]}")
    return False


signal.signal(signal.SIGALRM, expired)
checks = [
    ("Standalone: matrix Ne", lambda: solutions(condition), nonzero),
    ("Standalone: original condition at zero", lambda: condition.subs(x, 0), S.false),
    ("Standalone: 1 by 1 matrix Ne", lambda: solutions(single), nonzero),
    ("Standalone: matrix Eq", lambda: solutions(Eq(vector, zero)), FiniteSet(0)),
    ("Standalone: scalar Ne", lambda: solutions(scalar), nonzero),

    ("Matrix first: matrix Ne then x >= 0", lambda: solutions([condition, x >= 0]), positive),
    ("Matrix first: 1 by 1 matrix", lambda: solutions([single, x >= 0]), positive),

    ("Scalar first: x >= 0 then matrix Ne", lambda: solutions([x >= 0, condition]), positive),
    ("Scalar first: original condition at one", lambda: condition.subs(x, 1), S.true),
    ("Scalar first: result at one", lambda: solve([x >= 0, condition], x).subs(x, 1), S.true),
    ("Scalar first: second entry -2*x", lambda: solutions([x >= 0, scaled]), positive),
    ("Scalar first: 1 by 1 matrix", lambda: solutions([x >= 0, single]), positive),

    ("Scalar system: x >= 0 then Ne", lambda: solutions([x >= 0, scalar]), positive),
    ("Scalar system: Ne then x >= 0", lambda: solutions([scalar, x >= 0]), positive),
]
passed = [check(*case) for case in checks]
raise SystemExit(0 if all(passed) else 1)
