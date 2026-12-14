# Reproduction script for SymPy issue 30319: https://github.com/sympy/sympy/issues/30319
# provenance: model=gpt-6.3-astra reasoning_effort=high prompt_version=review-v1 date=2026-12-14
# Contract: exit 0 = fixed, exit 1 with a 'BUG:' line = still present, other = broken script.
"""Regression checks for SymPy issue 30319."""
import os
import signal
import sys

# The heuristic integrator in example 3 can be very slow for some set orders.
if __name__ == "__main__" and os.environ.get("PYTHONHASHSEED") != "1":
    os.execve(sys.executable, [sys.executable, __file__],
              dict(os.environ, PYTHONHASHSEED="1"))

from sympy import (Abs, And, Integral, Piecewise, Rational, S, Symbol, acsc,
                   atan, cos, integrate, log, oo, pi, simplify, sin, sqrt)
from sympy.integrals.meijerint import meijerint_definite

x = Symbol("x")
failures = []


class Deadline(BaseException):
    pass


def timeout(*_):
    raise Deadline


def check(label, test, *args):
    try:
        problem = test(*args)
    except Exception as e:
        failures.append(f"exception {type(e).__name__}: {' '.join(str(e).splitlines())}")
    else:
        if problem:
            failures.append(f"{label} {problem}")


def definite(f, a, b, expected):
    value = integrate(f, (x, a, b))
    if simplify(value - expected) != 0:
        return f"got {value}, expected {expected}"


def meijer():
    # sin(4x)/sin(x) = 4 cos(x) (1 - 2 sin(x)**2). Substitute u = sin(x).
    result = meijerint_definite(sin(4*x)/sin(x), x, 0, pi/2)
    if (result is None or result[1] != True
            or simplify(result[0] - Rational(4, 3)) != 0):
        return f"got {result}, expected (4/3, True)"


def derivative(f):
    F = integrate(f, x)
    if F.has(Integral):
        return "unevaluated primitive"
    point = -Rational(333, 64)
    ratio = simplify(F.diff(x).subs(x, point) / f.subs(x, point))
    if ratio != 1:
        return f"F'/f at {point} is {ratio}, expected 1"


def logarithm():
    f = x**Rational(1, 4)*log(x)
    F = integrate(f, x)
    # On the domain of log, r = |x| is positive. A branch requiring
    # both r < 1 and 1/r < 1 can never be selected.
    r = Symbol("r", real=True)
    for pw in F.atoms(Piecewise):
        for _, cond in pw.args:
            guard = cond.xreplace({Abs(x): r})
            if guard.free_symbols == {r} and isinstance(guard, And):
                if (guard & (r > 0)).as_set() == S.EmptySet:
                    return f"unreachable branch {cond}"
    # Integration by parts gives x**(5/4)*(4*log(x)/5 - 16/25).
    if F.has(Integral) or any(simplify((F.diff(x) - f).subs(x, q)) != 0
                              for q in (S.Half, S(2))):
        return "no valid primitive on both sides of 1"


def main():
    # There are n**2 half-waves of area 2/n.
    for n in (2, 3):
        check(f"1(n={n})", definite, Abs(sin(n*x)), 0, n*pi, 2*n)
    check("2", meijer)
    # -atan(cos(x)/p) differentiates to f off the three roots of p.
    # It tends to 0 at both ends and jumps up by pi at each root.
    p = x**3 - 4*x
    f = (p*sin(x) + (3*x**2 - 4)*cos(x))/(p**2 + cos(x)**2)
    check("3", definite, f, -oo, oo, -3*pi)
    # The principal angle is 3*atan(x), less pi after 1/sqrt(3).
    check("4", definite, atan((3*x - x**3)/(1 - 3*x**2)), 0, sqrt(3),
          pi/sqrt(3) - 3*log(2))
    check("5a", derivative, 1/(x*sqrt(x**2 - 2)))
    check("5b", derivative, sqrt(x**2 - 1)/x)
    check("5c", derivative, x**2*cos(acsc(x)))
    check("6", logarithm)


if __name__ == "__main__":
    signal.signal(signal.SIGALRM, timeout)
    signal.alarm(50)
    try:
        main()
    except Deadline:
        failures.insert(0, "timeout after 50 seconds")
    finally:
        signal.alarm(0)
    if failures:
        print("BUG: " + " | ".join(failures))
        sys.exit(1)
