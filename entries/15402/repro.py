"""Checks for SymPy issue 15402."""
import math
import signal

from sympy import (Integral, Interval, Mod, Piecewise, Rational, Reals, Union,
                   cos, integrate, periodicity, pi, sin, solve, solveset, symbols)
from sympy.solvers.inequalities import _solve_inequality


def expire(signum, frame):
    raise TimeoutError


signal.signal(signal.SIGALRM, expire)
failed = False


def check(name, compute, expected, *, numeric=False):
    global failed
    seconds = 8 if numeric else 2
    signal.alarm(seconds)
    try:
        actual = compute()
        if numeric:
            # Default quadrature reports only a few significant digits here.
            ok = math.isclose(float(actual), expected, abs_tol=0.005)
        else:
            ok = actual == expected
        if ok:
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
    print(f"BUG [{name}] {kind}: {' '.join(detail.split())[:500]}")


x = symbols("x")
a = abs(sin(x))
original = Integral(a, (x, 0, 7*pi))


def scaled_period():
    period = periodicity(a, x)
    return (7*pi / period) * integrate(a, (x, 0, period))


# Each full period of |sin| has area 2. The extra third of a period
# in the partial case contributes 1 - cos(pi/3) = 1/2.
check("abs(sin): doit from 0 to 7*pi", original.doit, 14)
check("abs(sin): control, evalf from 0 to 7*pi", original.evalf, 14, numeric=True)
check("abs(sin): control, period", lambda: periodicity(a, x), pi)
check("abs(sin): control, scale one period to 7*pi", scaled_period, 14)
check("abs(sin): control, from 0 to pi", lambda: integrate(a, (x, 0, pi)), 2)
check("abs(sin): control, from 0 to 2*pi", lambda: integrate(a, (x, 0, 2*pi)), 4)
check("abs(sin): two and a third periods",
      lambda: integrate(a, (x, 0, 7*pi/3)), Rational(9, 2))
check("abs(sin): from 0 to 3*pi", lambda: integrate(a, (x, 0, 3*pi)), 6)
check("abs(sin): from 2*pi to 3*pi", lambda: integrate(a, (x, 2*pi, 3*pi)), 2)
check("abs(sin): control, signed sine from 0 to 7*pi",
      lambda: integrate(sin(x), (x, 0, 7*pi)), 2)

# Shifting the integrand by pi/2 preserves the area over whole periods.
check("abs(cos): from 0 to 7*pi", lambda: integrate(abs(cos(x)), (x, 0, 7*pi)), 14)
check("abs(cos): control, from 0 to 2*pi",
      lambda: integrate(abs(cos(x)), (x, 0, 2*pi)), 4)

# Sum the changes of the active branch on each successive half-wave.
branches = Piecewise((-cos(x), sin(x) >= 0), (cos(x), True))
check("Piecewise: _eval_interval from 0 to 7*pi",
      lambda: branches._eval_interval(x, 0, 7*pi), 14)
check("Piecewise: control, _eval_interval from 0 to 2*pi",
      lambda: branches._eval_interval(x, 0, 2*pi), 4)

# Test truth at specific points so any complete representation can pass.
positive = sin(x) >= 0
check("_solve_inequality: include second positive peak",
      lambda: _solve_inequality(positive, x).subs(x, 5*pi/2), True)
check("_solve_inequality: control, include first positive peak",
      lambda: _solve_inequality(positive, x).subs(x, pi/2), True)
check("solveset: Reals include second positive peak",
      lambda: solveset(positive, domain=Reals).contains(5*pi/2), True)
check("solveset: Reals include peak before zero",
      lambda: solveset(positive, domain=Reals).contains(-3*pi/2), True)
check("solveset: include second peak between 0 and 7*pi",
      lambda: solveset(positive, domain=Interval(0, 7*pi)).contains(5*pi/2), True)
check("solveset: control, include first positive peak",
      lambda: solveset(positive, domain=Reals).contains(pi/2), True)
check("solveset: control, exclude first negative trough",
      lambda: solveset(positive, domain=Reals).contains(3*pi/2), False)

# solve's inequality reduction is documented to cover a single period.
shifted = sin(x - pi/3)
period_window = Interval.Ropen(0, 2*pi)
check("shifted sine: control, solve within one period",
      lambda: solve(shifted < 0).as_set().intersect(period_window),
      Union(Interval.Ropen(0, pi/3), Interval.open(4*pi/3, 2*pi)))
check("shifted sine: control, Mod in the next period",
      lambda: solve(shifted < 0).subs(x, Mod(x, periodicity(shifted, x))).subs(x, 13*pi/6),
      True)

# The two triangles have area 1 each. The quadratic's absolute areas
# between successive integers are 5/6, 1/6 and 5/6.
check("linear: control, absolute value from 0 to 2",
      lambda: integrate(abs(2*x - 2), (x, 0, 2)), 2)
check("quadratic: control, absolute value from 0 to 3",
      lambda: integrate(abs(x**2 - 3*x + 2), (x, 0, 3)), Rational(11, 6))

raise SystemExit(int(failed))
