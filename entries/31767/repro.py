"""Check parameter derivatives of formal power series for SymPy issue 31767."""

import signal

from sympy import Derivative, O, cos, diff, exp, fps, log, sin, symbols
from sympy.series.formal import FormalPowerSeries

x, a, y, k = symbols("x a y k")
exp3 = 1 + x + x**2/2 + x**3/6
order4 = O(x**4)
failed = False


def timeout(signum, frame):
    raise TimeoutError("exceeded 2 seconds")


signal.signal(signal.SIGALRM, timeout)


def check(name, compute, expected):
    global failed
    signal.alarm(2)
    try:
        actual = compute()
        if actual == expected:
            print(f"OK [{name}]")
            return
        kind = "wrong-result"
        detail = f"gave {actual}, expected {expected}"
    except TimeoutError as exc:
        kind, detail = "timeout", str(exc) or "timed out"
    except Exception as exc:
        kind, detail = "exception", f"{type(exc).__name__}: {exc}"
    finally:
        signal.alarm(0)
    failed = True
    detail = " ".join(detail.split())
    if len(detail) > 500:
        detail = detail[:497].rstrip() + "..."
    print(f"BUG [{name}] {kind}: {detail}")


def f():
    return fps(a*exp(x), x)


def power_formula():
    powers = f().xk
    return powers.formula.subs(powers.variables[0], k)


check("original truncation", lambda: f().truncate(4), (a*exp3).expand() + order4)
check("original constant", lambda: f()[0], a)
check("original xk formula", power_formula, a*x**k)
check("original ind", lambda: f().ind, a)
check("differentiate constant directly", lambda: diff(f()[0], a), 1)
check("parameter derivative function", lambda: diff(f(), a).function, exp(x))
check("parameter derivative truncation", lambda: diff(f(), a).truncate(4), exp3 + order4)
for n, term in enumerate((1, x, x**2/2, x**3/6)):
    check(f"parameter derivative term {n}", lambda n=n: diff(f(), a)[n], term)


def s():
    return fps(y*exp(x), x)


def second_polynomial():
    result = s().diff(y, 2)
    return result.polynomial(4) if isinstance(result, FormalPowerSeries) else result


def mixed():
    return fps(exp(x))*y**2 + fps(cos(x))*y


check("method derivative in y", lambda: s().diff(y).truncate(4), exp3 + order4)
check("second derivative in y", lambda: s().diff(y, 2), 0)
check("second derivative through cubic", second_polynomial, 0)
check("polynomial parameter", lambda: fps(y*x**2, x).diff(y).polynomial(4), x**2)
check("additive parameter", lambda: fps(y + exp(x), x).diff(y), 1)
check("product with y", lambda: (s()*y).diff(y).polynomial(3).expand(),
      2*y + 2*x*y + x**2*y)
check("mixed series before differentiation", lambda: mixed().polynomial(3).expand(),
      y**2 + y + x*y**2 + x**2*y**2/2 - x**2*y/2)
check("mixed series derivative", lambda: mixed().diff(y).polynomial(3).expand(),
      2*y + 1 + 2*x*y + x**2*y - x**2/2)


def exponent_residual():
    t = fps(x**y*exp(x), x)
    result = t.diff(y)
    # An unevaluated derivative is valid. An evaluated answer must
    # differentiate each x**(y + n) into x**(y + n)*log(x).
    if result == Derivative(t, y):
        return 0
    if isinstance(result, FormalPowerSeries):
        expected = log(x)*(x**y + x**(y+1) + x**(y+2)/2)
        return (result.polynomial(3) - expected).expand()
    return (result - x**y*exp(x)*log(x)).simplify()


check("parameter in exponent residual", exponent_residual, 0)
check("expansion variable derivative", lambda: diff(f(), x).truncate(4),
      (a*exp3).expand() + order4)
check("absent parameter", lambda: diff(f(), y), 0)
check("multiply after constructing series",
      lambda: (fps(exp(x), x)*a).diff(a).truncate(4), exp3 + order4)
check("sine parameter derivative", lambda: fps(a*sin(x), x).diff(a).truncate(4),
      x - x**3/6 + order4)

raise SystemExit(int(failed))
