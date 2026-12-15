"""Parameter derivatives of formal power series, SymPy issue 31767."""

import signal

from sympy import Derivative, O, cos, diff, exp, fps, log, symbols
from sympy.series.formal import FormalPowerSeries


class CheckTimeout(BaseException):
    pass


def expired(signum, frame):
    raise CheckTimeout


signal.signal(signal.SIGALRM, expired)
failed = False


def check(name, compute, expected, *alternatives):
    global failed
    signal.alarm(2)
    try:
        actual = compute()
        if actual in (expected, *alternatives):
            print(f"OK [{name}]")
            return
        kind = "wrong-result"
        detail = f"gave {actual}, expected {expected}"
        if alternatives:
            detail += " or " + " or ".join(map(str, alternatives))
    except CheckTimeout:
        kind, detail = "timeout", "exceeded 2 seconds"
    except Exception as exc:
        kind, detail = "exception", f"{type(exc).__name__}: {exc}"
    finally:
        signal.alarm(0)
    failed = True
    detail = " ".join(detail.splitlines())
    if len(detail) > 500:
        detail = detail[:497] + "..."
    print(f"BUG [{name}] {kind}: {detail}")


x, a, y = symbols("x a y")
e3 = 1 + x + x**2/2 + x**3/6
e2 = 1 + x + x**2/2
c2 = 1 - x**2/2
f = fps(a*exp(x), x)

check("scaled exponential: original truncation",
      lambda: f.truncate(4), (a*e3).expand() + O(x**4))
check("scaled exponential: original constant", lambda: f[0], a)
# Record the reported representation of the input, using its own dummy index.
check("scaled exponential: original power sequence",
      lambda: f.xk.formula, a*x**f.xk.variables[0])
check("scaled exponential: original ind", lambda: f.ind, a)
check("scaled exponential: differentiate constant directly",
      lambda: diff(f[0], a), 1)
check("scaled exponential: derivative function",
      lambda: diff(f, a).function, exp(x))
check("scaled exponential: derivative truncation",
      lambda: diff(f, a).truncate(4), e3 + O(x**4))
check("scaled exponential: independent of a",
      lambda: diff(f, a).truncate(4).has(a), False)
for n, term in enumerate((1, x, x**2/2, x**3/6)):
    check(f"scaled exponential: derivative term {n}",
          lambda n=n: diff(f, a)[n], term)
check("scaled exponential: differentiate in x",
      lambda: diff(f, x).truncate(4), (a*e3).expand() + O(x**4))
check("scaled exponential: absent parameter", lambda: diff(f, y), 0)

s = fps(y*exp(x), x)
check("scaled exponential: method with parameter y",
      lambda: s.diff(y).truncate(4), e3 + O(x**4))
check("scaled exponential: second derivative", lambda: s.diff(y, 2), 0)


def polynomial_or_scalar(value, order):
    if isinstance(value, FormalPowerSeries):
        return value.polynomial(order).expand()
    return value


check("scaled exponential: second derivative through cubic",
      lambda: polynomial_or_scalar(s.diff(y, 2), 4), 0)
check("scaled exponential: multiply after construction",
      lambda: (fps(exp(x))*a).diff(a).truncate(4), e3 + O(x**4))
check("polynomial: derivative of y*x**2",
      lambda: fps(y*x**2, x).diff(y).polynomial(4), x**2)
check("additive parameter: derivative of y + exp(x)",
      lambda: fps(y + exp(x), x).diff(y), 1)
check("scalar product: derivative of s*y",
      lambda: (s*y).diff(y).polynomial(3).expand(), (2*y*e2).expand())


def mixed():
    return fps(exp(x))*y**2 + fps(cos(x))*y


check("mixed sum: original through quadratic",
      lambda: mixed().polynomial(3).expand(), (y**2*e2 + y*c2).expand())
check("mixed sum: parameter derivative",
      lambda: mixed().diff(y).polynomial(3).expand(), (2*y*e2 + c2).expand())

# An unevaluated derivative is valid here. If evaluated as a series,
# every x**(y+n)/n! must acquire a factor of log(x).
t = fps(x**y*exp(x), x)
first_three = x**y + x**(y+1) + x**(y+2)/2
check("variable exponent: original first three terms",
      lambda: t.polynomial(3), first_three)
check("variable exponent: log factor or unevaluated",
      lambda: polynomial_or_scalar(t.diff(y), 3),
      (log(x)*first_three).expand(), Derivative(t, y), x**y*exp(x)*log(x))

check("scaled cosine: parameter derivative",
      lambda: fps(a*cos(x), x).diff(a).polynomial(4), c2)
check("scaled cosine: differentiate in x",
      lambda: fps(a*cos(x), x).diff(x).polynomial(4), -a*x + a*x**3/6)

raise SystemExit(int(failed))
