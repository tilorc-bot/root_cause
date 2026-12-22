"""Checks for SymPy issue 30674.

S(x) = Sum((-1)**n * x**(2*n + 1)/(2*n + 1), (n, 1, oo)) is a power series
with radius of convergence 1 whose terms are all 0 at x = 0, so S(0) = 0.
"""
import sys

from sympy import Rational, Sum, Symbol, atan, oo

x = Symbol('x')
n = Symbol('n', integer=True)
S = Sum((-1)**n*x**(2*n + 1)/(2*n + 1), (n, 1, oo))

failed = False


def check(name, compute, ok, expected):
    global failed
    try:
        got = compute()
        good = bool(ok(got))
        problem = f"wrong-result: got {got}, expected {expected}"
    except Exception as e:
        good = False
        problem = f"exception: {type(e).__name__}: {e}"
    if good:
        print(f"OK [{name}]")
    else:
        failed = True
        print(f"BUG [{name}] " + " ".join(problem.split()))


check("doit then subs x=0",
      lambda: S.doit().subs(x, 0),
      lambda r: r == 0, "0")

check("control, subs x=0 then doit",
      lambda: S.subs(x, 0).doit(),
      lambda r: r == 0, "0")

# For 0 < |x| <= 1 the sum is atan(x) - x (Taylor series of atan).
half = Rational(1, 2)
check("control, doit then subs x at one half",
      lambda: S.doit().subs(x, half).evalf(),
      lambda r: abs(r - (atan(half) - half).evalf()) < 1e-12,
      "atan(1/2) - 1/2 = -0.0363523909991939")

sys.exit(1 if failed else 0)
