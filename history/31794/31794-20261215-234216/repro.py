"""Check one substitution per original occurrence in products and quotients."""

import signal

from sympy import Derivative, Mul, Rational, S, Subs, Symbol, cancel, exp, log, sin
from sympy.abc import t, x, y, z


def timed_out(signum, frame):
    raise TimeoutError


signal.signal(signal.SIGALRM, timed_out)
failed = False


def check(name, compute, expected):
    global failed
    signal.alarm(1)
    try:
        got = compute()
        # Accept equivalent factorizations of a rational expression.
        if got == expected or cancel(got - expected) == 0:
            print(f"OK [{name}]")
            return
        kind = "wrong-result"
        detail = f"gave {got}, expected {expected}"
    except TimeoutError:
        kind, detail = "timeout", "exceeded 1 second"
    except Exception as exc:
        kind, detail = "exception", f"{type(exc).__name__}: {exc}"
    finally:
        signal.alarm(0)
    failed = True
    detail = " ".join(detail.split())
    if len(detail) > 500:
        detail = detail[:497] + "..."
    print(f"BUG [{name}] {kind}: {detail}")


u = x*y
v = x/y
ones = {x: 1, y: 1, z: 1}

# Write the original fraction as t/z, with t standing for the single u.
check("Scaling: product alone", lambda: u.subs(u, 2*u), 2*u)
check("Scaling: denominator z", lambda: (u/z).subs(u, 2*u), 2*u/z)
check("Scaling: at x = y = z = 1", lambda: (u/z).subs(u, 2*u).subs(ones), 2)
check("Scaling: simultaneous", lambda: (u/z).subs(u, 2*u, simultaneous=True), 2*u/z)
check("Scaling: intermediate symbol", lambda: (u/z).subs(u, 2*t).subs(t, u), 2*u/z)
check("Scaling: multiply by z", lambda: (u*z).subs(u, 2*u), 2*u*z)
check("Scaling: denominator 2", lambda: (u/2).subs(u, 2*u), u)
check("Scaling: single symbol pattern", lambda: (x/z).subs(x, 2*x), 2*x/z)
check("Scaling: replacement cancels z", lambda: (u/z).subs(u, z*u), u)
check("Scaling: additive replacement", lambda: (u/z).subs(u, u + 1), (u + 1)/z)

check("Negation: denominator z", lambda: (u/z).subs(u, -u), -u/z)
check("Negation: at x = y = z = 1", lambda: (u/z).subs(u, -u).subs(ones), -1)
check("Negation: intermediate symbol", lambda: (u/z).subs(u, -t).subs(t, u), -u/z)

# Taking the reciprocal of the replacement undoes its outer reciprocal.
check("Reciprocal: invert the product", lambda: (1/u).subs(u, 1/u), u)
check("Reciprocal: intermediate symbol", lambda: (1/u).subs(u, 1/t).subs(t, u), u)
check("Reciprocal: shifted product", lambda: (1/u).subs(u, 1/(u + 1)), u + 1)
check("Reciprocal: numerator z", lambda: (z/u).subs(u, 1/u), z*u)
check("Reciprocal: replace by a symbol", lambda: (1/u).subs(u, t), 1/t)
check("Reciprocal: scale the denominator", lambda: (1/u).subs(u, 2*u), 1/(2*u))

# x*y**2 has only one x, so one y must survive the substitution.
check("Extra y: replacement alone", lambda: x.subs(u, t), x)
check("Extra y: numerator alone", lambda: (u*y).subs(u, x), x*y)
check("Extra y: denominator z", lambda: (u*y/z).subs(u, x), x*y/z)
check("Extra y: intermediate symbol", lambda: (u*y/z).subs(u, t).subs(t, x), x*y/z)
check("Extra y: no spare factor", lambda: (u/z).subs(u, x), x/z)
check("Extra y: two spare factors", lambda: (u*y**2/z).subs(u, x), x*y**2/z)

check("Squared product: numerator alone", lambda: (u**2).subs(u, 2*u), (2*u)**2)
check("Squared product: denominator z", lambda: (u**2/z).subs(u, 2*u), (2*u)**2/z)

check("Both sides: product in sum", lambda: (u/(1 + u)).subs(u, 2*u), 2*u/(1 + 2*u))
check("Both sides: product in sine", lambda: (u/(z*sin(u))).subs(u, 2*u),
      2*u/(z*sin(2*u)))
check("Both sides: denominator alone", lambda: (z/(1 + u)).subs(u, 2*u), z/(1 + 2*u))
check("Both sides: fresh symbol", lambda: (u/(1 + u)).subs(u, t), t/(1 + t))

check("Quotient scaling: outer and inner", lambda: (v/(1 + v)).subs(v, 2*v),
      2*v/(1 + 2*v))
check("Quotient scaling: unrelated denominator", lambda: (v/z).subs(v, 2*v), 2*v/z)
check("Quotient scaling: fresh symbol", lambda: (x/(y*(1 + x/y))).subs(v, t),
      t/(1 + t))

# In t/(1 + t/y), the final divisor y is outside either occurrence of v.
check("Quotient with extra y: replacement alone", lambda: x.subs(v, t), x)
check("Quotient with extra y: inner term alone", lambda: (v/y).subs(v, x), x/y)
check("Quotient with extra y: outer and inner", lambda: (v/(1 + v/y)).subs(v, x),
      x/(1 + x/y))
check("Quotient with extra y: at x = y = 2",
      lambda: (v/(1 + v/y)).subs(v, x).subs({x: 2, y: 2}), 1)
check("Quotient with extra y: intermediate symbol",
      lambda: (v/(1 + v/y)).subs(v, t).subs(t, x), x/(1 + x/y))

# Each expression has two forms or positions of the same factor.
check("Exponential: coefficient and quotient",
      lambda: (2*v*exp(2*v)).subs(2*v, t), t*exp(t))
n = Symbol("n", negative=True)
p = x*exp(n*log(y))
check("Exponential: negative exponent", lambda: (x*y**n/(1 + p)).subs(p, t),
      t/(1 + t))
m = Symbol("m", positive=True)
q = Rational(2, 3)
check("Exponential: rational base",
      lambda: (x*exp(m*log(q))/(1 + x*q**m)).subs(x*q**m, t), t/(1 + t))

# Substituting z before differentiation would change what depends on z.
d = Derivative(x*y*z, z)
check("Derivative: defer substitution of z", lambda: (t/d).subs(u, z), t/Subs(d, u, z))
held = Mul(S.Half, x + 1, evaluate=False)
check("Unevaluated product: half of a sum", lambda: held.subs(x/2, t), t + S.Half)

raise SystemExit(int(failed))
