"""Check single product substitutions in fractions (SymPy #31794)."""

import signal

from sympy import Derivative, Mul, Rational, S, Subs, Symbol, exp, log, sin
from sympy.abc import t, x, y, z


def expired(signum, frame):
    raise TimeoutError


signal.signal(signal.SIGALRM, expired)
failed = False


def check(name, compute, expected):
    global failed
    signal.alarm(1)
    try:
        actual = compute()
        if actual == expected:
            print(f"OK [{name}]")
            return
        problem = f"wrong-result: gave {actual}, expected {expected}"
    except TimeoutError:
        problem = "timeout: exceeded one second"
    except Exception as exc:
        problem = f"exception: {type(exc).__name__}: {exc}"
    finally:
        signal.alarm(0)
    failed = True
    print(f"BUG [{name}] {' '.join(problem.split())[:500]}")


def sub(name, expr, old, new, expected):
    check(name, lambda: expr.subs(old, new), expected)


u = x*y
v = x/y
ones = {x: 1, y: 1, z: 1}

# There is one copy of u in each input, with a residual y in u*y/z.
sub("scale bare product", u, u, 2*u, 2*u)
sub("scale numerator", u/z, u, 2*u, 2*u/z)
sub("negate numerator", u/z, u, -u, -u/z)
sub("invert denominator", 1/u, u, 1/u, u)
sub("replace product leaving one y", x*y**2/z, u, x, x*y/z)
check("scale at ones", lambda: (u/z).subs(u, 2*u).subs(ones), 2)
check("negate at ones", lambda: (u/z).subs(u, -u).subs(ones), -1)
check("simultaneous scaling", lambda: (u/z).subs(u, 2*u, simultaneous=True), 2*u/z)

# Distinct occurrences in powers, separate factors and function arguments.
sub("scale squared numerator", u**2/z, u, 2*u, (2*u)**2/z)
sub("invert shifted denominator", 1/u, u, 1/(1 + u), 1 + u)
sub("scale both sides", u/(1 + u), u, 2*u, 2*u/(1 + 2*u))
sub("scale inside sine too", u/(z*sin(u)), u, 2*u, 2*u/(z*sin(2*u)))
sub("replace denominator by symbol", 1/u, u, t, 1/t)
sub("replace denominator under z", z/u, u, t, z/t)

# For F(v) = v/(1 + v/y), F(x) still has a factor 1/y inside the sum.
sub("outer and inner quotient", v/(1 + v), v, t, t/(1 + t))
sub("scale outer and inner quotient", v/(1 + v), v, 2*v, 2*v/(1 + 2*v))
sub("replace quotient leaving inverse y", v/(1 + v/y), v, x, x/(1 + x/y))
check("quotient at twos", lambda: (v/(1 + v/y)).subs(v, x).subs({x: 2, y: 2}), 1)
sub("quotient with coefficient and exp", 2*v*exp(2*v), 2*v, t, t*exp(t))

# exp(a*log(b)) and b**a give the same power for nonzero b.
n = Symbol("n", negative=True)
p = x*exp(n*log(y))
sub("negative exponent", x*y**n/(1 + p), p, t, t/(1 + t))
m = Symbol("m", positive=True)
q = Rational(2, 3)
sub("positive exponent rational base", x*exp(m*log(q))/(1 + x*q**m),
    x*q**m, t, t/(1 + t))

# Substituting z before differentiation would change the derivative.
d = Derivative(u*z, z)
sub("preserve differentiation variable", t/d, u, z, t/Subs(d, u, z))

# Per #31794 and PR #31792, the held product has no x/2 match.
# Expand the result for comparison so either form of (x + 1)/2 is fine.
held = Mul(S.Half, x + 1, evaluate=False)
check("held product", lambda: held.subs(x/2, t).expand(), x/2 + S.Half)
sub("explicitly expanded product", held.expand(), x/2, t, t + S.Half)

# The two replacements by x fail even though x alone contains neither pattern.
sub("x alone against product", x, u, t, x)
sub("x alone against quotient", x, v, t, x)
check("scale through symbol", lambda: (u/z).subs(u, 2*t).subs(t, u), 2*u/z)
check("negate through symbol", lambda: (u/z).subs(u, -t).subs(t, u), -u/z)
check("invert through symbol", lambda: (1/u).subs(u, 1/t).subs(t, u), u)
check("residual y through symbol", lambda: (u*y/z).subs(u, t).subs(t, x), u/z)
check("inverse y through symbol", lambda: (v/(1 + v/y)).subs(v, t).subs(t, x),
      x/(1 + x/y))

# Vary the denominator and replacement independently.
sub("scale multiplied by z", u*z, u, 2*u, 2*u*z)
sub("scale over integer", u/2, u, 2*u, u)
sub("scale over sum", u/(z + 1), u, 3*u, 3*u/(z + 1))
sub("scale cancelling z", u/z, u, z*u, u)
sub("scale denominator", 1/u, u, 2*u, 1/(2*u))
sub("shift numerator", u/z, u, u + 1, (u + 1)/z)
sub("residual y without fraction", u*y, u, x, x*y)
sub("residual y with replacement y", u*y/z, u, y, y**2/z)
sub("residual y with replacement x squared", u*y/z, u, x**2, x**2*y/z)

raise SystemExit(int(failed))
