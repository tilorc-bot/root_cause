"""Check which values of y are allowed on the line x + y = 4."""
import signal

from sympy import FiniteSet, I, S, Set, Tuple, Union, exp, log, nonlinsolve, pi
from sympy.abc import x, y


class Deadline(BaseException):
    pass


def expire(signum, frame):
    raise Deadline


def allows_y(result, value):
    # nonlinsolve can put a set in a tuple coordinate. Project onto y
    # so we don't require any particular parameterization of x.
    if isinstance(result, FiniteSet):
        for _, coordinate in result:
            if coordinate == y:
                return True
            domain = coordinate if isinstance(coordinate, Set) else FiniteSet(coordinate)
            if domain.contains(value).rewrite(exp).simplify():
                return True
        return False
    if isinstance(result, Union):
        return any(allows_y(branch, value) for branch in result.args)
    # A set of pairs, e.g. a ConditionSet on the full system.
    return result.contains(Tuple(4 - value, value)).rewrite(exp).simplify()


def check(name, system, expected, probes=None):
    signal.alarm(7)
    try:
        result = nonlinsolve(system, x, y)
        if probes is None:
            actual = result
            detail = f"gave {result}, expected {expected}"
        else:
            actual = FiniteSet(*(v for v in probes if allows_y(result, v)))
            detail = f"gave {result}, allowing sampled y values {actual}, expected {expected}"
        if actual == expected:
            print(f"OK [{name}]")
            return True
        kind = "wrong-result"
    except Deadline:
        kind, detail = "timeout", "exceeded 7 seconds"
    except Exception as exc:
        kind, detail = "exception", f"{type(exc).__name__}: {exc}"
    finally:
        signal.alarm(0)
    detail = " ".join(detail.split())
    if len(detail) > 500:
        detail = detail[:497] + "..."
    print(f"BUG [{name}] {kind}: {detail}")
    return False


signal.signal(signal.SIGALRM, expire)
line = x + y - 4
powers = 2**x + 2**y
reported = [line, powers - 10]
period = 2*pi*I/log(2)
integers = FiniteSet(0, 1, 2, 3, 4)
shifted = FiniteSet(1 + period, 2 + period, 3 + period)

# With t = 2**y, the sum is t + 16/t. For totals 10, 17 and 8
# the roots are respectively (2, 8), (1, 16) and a double root 4.
checks = [
    check("reported system: integer y", reported, FiniteSet(1, 3), integers),
    check("reported system: y shifted by one imaginary period", reported,
          FiniteSet(1 + period, 3 + period), shifted),
    check("sum of powers is 17", [line, powers - 17], FiniteSet(0, 4), integers),
    check("sum of powers is 8", [line, powers - 8], FiniteSet(2), integers),
    check("redundant exponential permits every y", [line, 2**(x + y) - 16],
          integers, integers),
    check("reported system with y fixed at 1", reported + [y - 1],
          FiniteSet((3, 1))),
    check("reported system with y fixed at 2", reported + [y - 2], S.EmptySet),
]
raise SystemExit(0 if all(checks) else 1)
