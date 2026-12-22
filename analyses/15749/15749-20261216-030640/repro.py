"""Checks for SymPy #15749, including the definite integral in the comments."""
import signal
from time import monotonic

from sympy import (E, Integral, Rational, apart, cos, exp, expand, gamma,
                   integrate, log, nsimplify, oo, pi, sin, sqrt, symbols)

x = symbols("x")
failed = False
deadline = monotonic() + 53


class CheckTimeout(BaseException):
    pass


def expire(signum, frame):
    raise CheckTimeout


signal.signal(signal.SIGALRM, expire)


def check(name, compute, expected, *, seconds=6, numeric=False):
    global failed
    limit = min(seconds, deadline - monotonic())
    try:
        if limit <= 0:
            raise CheckTimeout
        signal.setitimer(signal.ITIMER_REAL, limit)
        got = compute()
        ok = got == expected
        if not ok and numeric and not got.has(oo, -oo):
            ok = abs((got - expected).evalf(30)) < 1e-18
        if ok:
            print(f"OK [{name}]", flush=True)
            return
        value = str(got)
        if len(value) > 200:
            value = value[:197] + "..."
        kind, detail = "wrong-result", f"gave {value}, expected {expected}"
    except CheckTimeout:
        kind, detail = "timeout", f"exceeded {max(0, limit):g} seconds"
    except Exception as exc:
        kind, detail = "exception", f"{type(exc).__name__}: {exc}"
    finally:
        signal.setitimer(signal.ITIMER_REAL, 0)
    failed = True
    print(f"BUG [{name}] {kind}: {' '.join(detail.split())[:500]}", flush=True)


def primitive(name, f, *, control=False):
    # Accept the documented fallback for the reported examples. The controls
    # have elementary primitives and should evaluate. Compare derivatives
    # so that the choice of integration constant is immaterial.
    def derivative():
        result = integrate(f)
        if control and result.has(Integral):
            return result
        return result.diff(x).simplify()

    check(name, derivative, f, seconds=10)


root = sqrt(sin(x))
primitive("sqrt(sin(x)): indefinite integral", root)
# By symmetry and t = sin(x)**2, the integral is B(3/4, 1/2).
check("sqrt(sin(x)): control, evalf from 0 to pi",
      lambda: Integral(root, (x, 0, pi)).evalf(30),
      sqrt(pi)*gamma(Rational(3, 4))/gamma(Rational(5, 4)), numeric=True)

primitive("exp(sin(x)): indefinite integral", exp(sin(x)))
primitive("exp(sin(x)): control, extra factor cos(x)", exp(sin(x))*cos(x),
          control=True)
primitive("sine power: exponent three halves", sin(x)**Rational(3, 2))
primitive("sine power: control, exponent four halves", sin(x)**Rational(4, 2),
          control=True)

bounds = (x, 0, 1)
f = log(x)/(x**2 - 1)
g = expand(log(x)*apart(1/((x - 1)*(x + 1))))
# Integrating -x**(2*n)*log(x) gives 1/(2*n+1)**2 on this interval.
exact = pi**2/8
check("log integral: original quotient", lambda: integrate(f, bounds),
      exact, seconds=23, numeric=True)
check("log integral: expanded partial fractions",
      lambda: Integral(g, bounds).doit(), exact, seconds=10, numeric=True)
check("log integral: control, nsimplify on original Integral",
      lambda: nsimplify(Integral(f, bounds), [pi, E]), exact)
check("log integral: control, evalf on expanded Integral",
      lambda: Integral(g, bounds).evalf(30), exact, numeric=True)

# The two denominators give the alternating and ordinary inverse-square sums.
check("log integral: denominator x + 1",
      lambda: integrate(log(x)/(x + 1), bounds), -pi**2/12, numeric=True)
check("log integral: control, denominator x - 1",
      lambda: integrate(log(x)/(x - 1), bounds), pi**2/6, numeric=True)

# Strictly inside (0, 1) the integrand is continuous and real.
check("log integral: imaginary part on interior interval",
      lambda: Integral(g, (x, Rational(1, 3), Rational(1, 2))).doit()
              .evalf(30).as_real_imag()[1],
      0, numeric=True)

raise SystemExit(int(failed))
