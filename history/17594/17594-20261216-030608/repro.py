import signal
from functools import cache

from sympy import (And, Eq, FiniteSet, I, Or, Rational, Set, Tuple, log,
                   nonlinsolve, pi, simplify, solve, symbols)
from sympy.solvers.solveset import solveset_complex, solveset_real


x, y = symbols("x y")
system = [2**x + 2**y - 3, 4**x + 4**y - 5]
failed = False


def timeout(signum, frame):
    raise TimeoutError("exceeded 5 seconds")


def check(name, compute, expected, project=lambda value: value):
    global failed
    signal.alarm(5)
    try:
        result = compute()
        actual = project(result)
        if actual == expected:
            print(f"OK [{name}]")
            return
        kind = "wrong-result"
        detail = f"gave {actual}, expected {expected}"
        if actual is not result:
            detail += f" for {result}"
    except TimeoutError as exc:
        kind, detail = "timeout", str(exc)
    except Exception as exc:
        kind, detail = "exception", f"{type(exc).__name__}: {exc}"
    finally:
        signal.alarm(0)
    failed = True
    print(f"BUG [{name}] {kind}: {' '.join(detail.split())[:500]}")


@cache
def reported():
    return nonlinsolve(system, [x, y])


def includes(a, b):
    """Interpret free parameters and set-valued coordinates in solution tuples."""
    def test(solutions):
        if not isinstance(solutions, FiniteSet):
            return simplify(solutions.contains(Tuple(a, b)))
        matches = []
        for row in solutions:
            u, v = row.subs({x: a, y: b})
            matches.append(And(
                u.contains(a) if isinstance(u, Set) else Eq(u, a),
                v.contains(b) if isinstance(v, Set) else Eq(v, b)))
        return simplify(Or(*matches))
    return test


def reduced_union():
    second = system[1].subs(x, log(3 - 2**y)/log(2))
    return solveset_real(second, y) + solveset_complex(second, y)


signal.signal(signal.SIGALRM, timeout)
check("nonlinsolve: returns a set without raising", reported, True,
      lambda result: isinstance(result, Set))

# At y = -1 the first equation gives 2**x = 5/2, but 25/4 + 1/4 != 5.
check("nonlinsolve: exclude (log2(2.5), -1)",
      reported, False, includes(log(Rational(5, 2))/log(2), -1))
check("nonlinsolve: control, include (0, 1)", reported, True, includes(0, 1))
check("nonlinsolve: control, include (1, 0)", reported, True, includes(1, 0))

# Each coordinate can be shifted independently without changing either power.
period = 2*pi*I/log(2)
check("nonlinsolve: include (0, 1) shifted by one x period",
      reported, True, includes(period, 1))
check("nonlinsolve: control, shift (0, 1) by one y period",
      reported, True, includes(0, 1 + period))

# Changing just the constants gives powers 1 and 3. At (1, 1) both are 2.
check("nonlinsolve: sums 4 and 10 exclude (1, 1)",
      lambda: nonlinsolve([2**x + 2**y - 4, 4**x + 4**y - 10], [x, y]),
      False, includes(1, 1))
check("nonlinsolve: control, solve directly for the powers",
      lambda: nonlinsolve([x + y - 3, x**2 + y**2 - 5], [x, y]),
      FiniteSet((1, 2), (2, 1)))

check("solve: control, both real pairs from the comment",
      lambda: solve(tuple(system)), {(0, 1), (1, 0)},
      lambda rows: {(row[x], row[y]) for row in rows})
check("set union: control, reduced equation at -1, 0 and 1",
      reduced_union, FiniteSet(0, 1),
      lambda values: values.intersect(FiniteSet(-1, 0, 1)))

raise SystemExit(int(failed))
