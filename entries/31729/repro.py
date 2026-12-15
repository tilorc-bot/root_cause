"""Check real solution sets for disequalities between dense matrices."""

import signal
import sys

from sympy import Eq, Matrix, Ne, S, reduce_inequalities, solve, symbols, zeros
from sympy.logic.boolalg import Boolean


def timed_out(signum, frame):
    raise TimeoutError("exceeded 3 seconds")


signal.signal(signal.SIGALRM, timed_out)
failed = False


def check(name, compute, expected):
    global failed
    signal.alarm(3)
    try:
        actual = compute()
        # Equivalent relations can have different syntax, e.g. x > 0 and
        # (x >= 0) & Ne(x, 0). Compare their full sets of real solutions.
        if isinstance(actual, Boolean) and isinstance(expected, Boolean):
            matches = actual.as_set() == expected.as_set()
        else:
            matches = actual == expected
        if matches:
            print(f"OK [{name}]")
            return
        kind = "wrong-result"
        detail = f"gave {actual}, expected {expected}"
    except TimeoutError as exc:
        kind, detail = "timeout", str(exc)
    except Exception as exc:
        kind, detail = "exception", f"{type(exc).__name__}: {exc}"
    finally:
        signal.alarm(0)
    failed = True
    print(f"BUG [{name}] {kind}: {' '.join(detail.split())[:500]}")


x = symbols("x", real=True)
column = Matrix([x, -x])
zero = zeros(2, 1)
condition = Ne(column, zero)


def standalone_soundness():
    solution = solve(condition, x)
    if isinstance(solution, dict):
        return condition.subs(solution)
    # A relational answer may only admit points where the matrices differ.
    return solution.as_set().is_subset(S.Reals - {0})


check("matrix Ne alone", lambda: solve(condition, x), Ne(x, 0))
check("standalone solution satisfies matrix Ne", standalone_soundness, True)
check("matrix Ne first", lambda: solve([condition, x >= 0], x), x > 0)
check("scalar bound first", lambda: solve([x >= 0, condition], x), x > 0)
check("matrix Ne at zero", lambda: condition.subs(x, 0), False)
check("matrix Ne at one", lambda: condition.subs(x, 1), True)
check("scalar bound first at one",
      lambda: solve([x >= 0, condition], x).subs(x, 1), True)
check("equivalent scalar system", lambda: solve([x >= 0, Ne(x, 0)], x), x > 0)
check("matrix Eq alone", lambda: solve(Eq(column, zero), x), {x: 0})

single = Ne(Matrix([x]), zeros(1, 1))
check("1x1 Ne alone", lambda: solve(single, x), Ne(x, 0))
check("1x1 Ne first", lambda: solve([single, x >= 0], x), x > 0)
check("scalar bound before 1x1 Ne", lambda: solve([x >= 0, single], x), x > 0)

# One differing entry suffices. In the second column the two entries
# cannot vanish together, so even x = 0 satisfies the mixed system.
one_entry = Ne(Matrix([x, 0]), zero)
always_different = Ne(Matrix([x, x - 1]), zero)
check("scalar bound before Ne with one varying entry",
      lambda: solve([x >= 0, one_entry], x), x > 0)
check("scalar bound before Ne with no common zero",
      lambda: solve([x >= 0, always_different], x), x >= 0)
check("reduce_inequalities with matrix Ne",
      lambda: reduce_inequalities([x >= 0, condition], x), x > 0)

sys.exit(int(failed))
