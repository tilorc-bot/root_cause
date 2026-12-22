"""Checks for SymPy issue 30722: asin, acos and atan of a rational symbol
are said to be irrational (hence nonzero) although asin(0) = atan(0) =
acos(1) = 0.

An unevaluated relational is not required: any answer is accepted that takes
the right value when numbers are substituted for the symbol.
"""
import sys

from sympy import (Eq, Integer, Ne, Piecewise, Rational, Sum, Symbol, acos,
                   acot, asin, atan, false, true)

n = Symbol('n', integer=True)
q = Symbol('q', rational=True)
nz = Symbol('nz', rational=True, nonzero=True)

failed = False


def check(name, compute, ok, expected):
    """Print one line: OK when ok(compute()) holds."""
    global failed
    try:
        got = compute()
        good = ok(got)
        problem = None if good else f"wrong-result: got {got}, expected {expected}"
    except Exception as e:
        problem = f"exception: {type(e).__name__}: {e}"
    if problem is None:
        print(f"OK [{name}]")
    else:
        failed = True
        print(f"BUG [{name}] {' '.join(problem.split())}")


def is_none(value):
    return value is None


def values(sym, table):
    """A test that an expression takes the values in table, {number: value}."""
    def ok(expr):
        return all(expr.subs(sym, k) == v for k, v in table.items())
    return ok


# The value is 0 (rational) at one argument and irrational at others.
for f, s, zero in ((asin, q, 0), (acos, n, 1), (atan, n, 0)):
    name = f"{f.__name__}({s})"
    why = f"None ({f.__name__}({zero}) is 0, other values are irrational)"
    check(f"{name}.is_rational", lambda: f(s).is_rational, is_none, why)
    check(f"{name}.is_zero", lambda: f(s).is_zero, is_none, why)
check("atan(n).is_nonzero", lambda: atan(n).is_nonzero, is_none,
      "None (atan(0) is 0, atan(1) is not)")

check("Eq(atan(n), 0)", lambda: Eq(atan(n), 0),
      values(n, {0: true, 1: false}), "a condition true at n = 0, false at n = 1")
check("Eq(asin(q), 0)", lambda: Eq(asin(q), 0),
      values(q, {0: true, Rational(1, 2): false}),
      "a condition true at q = 0, false at q = 1/2")
check("Eq(acos(n), 0)", lambda: Eq(acos(n), 0),
      values(n, {1: true, 0: false}), "a condition true at n = 1, false at n = 0")
check("Ne(atan(n), 0)", lambda: Ne(atan(n), 0),
      values(n, {0: false, 1: true}), "a condition false at n = 0, true at n = 1")
check("Piecewise on Eq(atan(n), 0)",
      lambda: Piecewise((1, Eq(atan(n), 0)), (2, True)),
      values(n, {0: Integer(1), 1: Integer(2)}),
      "an expression equal to 1 at n = 0 and 2 at n = 1")
check("Sum of Piecewise on Eq(atan(n), 0)",
      lambda: Sum(Piecewise((1, Eq(atan(n), 0)), (0, True)), (n, -2, 2)).doit(),
      lambda r: r == 1, "1 (only the term n = 0 counts)")

# Where the problem stops.
check("control, numeric zeros",
      lambda: (asin(0), acos(1), atan(0)),
      lambda r: all(v == 0 for v in r), "(0, 0, 0)")
check("control, atan of a nonzero rational",
      lambda: atan(nz).is_rational, lambda r: r is False, "False")
check("control, acot(n).is_rational",
      lambda: acot(n).is_rational, lambda r: r is False,
      "False (acot of a rational is never rational)")

sys.exit(1 if failed else 0)
