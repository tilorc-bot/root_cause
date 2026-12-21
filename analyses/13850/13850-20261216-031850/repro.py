"""Check principal values and continuation along the lower semicircle."""
import signal
import sys
from time import monotonic

from sympy import (I, S, exp, exp_polar, expand_func, hyperexpand, integrate,
                   log, meijerg, pi, polylog, symbols)
from sympy.integrals.meijerint import meijerint_indefinite


def alarm_handler(signum, frame):
    raise TimeoutError("check exceeded time limit")


signal.signal(signal.SIGALRM, alarm_handler)
deadline = monotonic() + 50
failed = False


def check(name, compute, expected):
    global failed
    try:
        remaining = deadline - monotonic()
        if remaining <= 0:
            raise TimeoutError("script time limit reached")
        signal.setitimer(signal.ITIMER_REAL, min(8, remaining))
        got = compute().evalf(22)
        want = expected.evalf(22)
        if abs(complex(got) - complex(want)) < 1e-12:
            print(f"OK [{name}]")
            return
        detail = f"wrong-result: gave {got}, expected {want}"
    except TimeoutError as exc:
        detail = f"timeout: {exc}"
    except Exception as exc:
        detail = f"exception: {type(exc).__name__}: {exc}"
    finally:
        signal.setitimer(signal.ITIMER_REAL, 0)
    failed = True
    print(f"BUG [{name}] {' '.join(detail.split())[:500]}")


x = symbols("x", positive=True)
z = symbols("z")
f = log(x)/(1 + x)


def primitive(t):
    # Integration by parts, using d Li_2(-t)/dt = -log(1+t)/t.
    return log(t)*log(1 + t) + polylog(2, -t)


# Integrating the geometric series gives -sum((-1)**(n-1)/n**2, n>=1).
check("definite integral: imaginary part from zero to one",
      lambda: integrate(f, (x, 0, 1)).as_real_imag()[1], S.Zero)
check("definite integral: control, real part from zero to one",
      lambda: integrate(f, (x, 0, 1)).as_real_imag()[0], -pi**2/12)
check("definite integral: one to two",
      lambda: integrate(f, (x, 1, 2)), primitive(2) - primitive(1))
check("definite integral: control, denominator 1 - x",
      lambda: integrate(log(x)/(1 - x), (x, 0, 1)), -pi**2/6)
check("definite integral: control, principal dilogarithm at 2",
      lambda: polylog(2, 2), pi**2/4 - I*pi*log(2))

# Compare derivatives so an arbitrary constant of integration cancels.
check("antiderivative: derivative at x = 1",
      lambda: integrate(f, x).diff(x).subs(x, 1), S.Zero)
check("antiderivative: meijerint_indefinite derivative at x = 2",
      lambda: meijerint_indefinite(f, x).diff(x).subs(x, 2), log(2)/3)
check("antiderivative: control, integration by parts",
      lambda: expand_func(primitive(x).diff(x)).subs(x, 2), log(2)/3)

# Use an unrestricted symbol for the two open half-planes.
fz = log(z)/(1 + z)
check("antiderivative: derivative in lower half-plane",
      lambda: integrate(fz, z).diff(z).subs(z, 1 - I), fz.subs(z, 1 - I))
check("antiderivative: control, derivative in upper half-plane",
      lambda: integrate(fz, z).diff(z).subs(z, 1 + I), fz.subs(z, 1 + I))

# Test expansion independently of what integrate currently returns.
# Li_1(1+x) = -log(-x) = -log(x) - I*pi for x > 0.
reported = I*pi*log(1 + x) - polylog(2, 1 + x)
check("expand_func: derivative of reported formula at x = 2",
      lambda: expand_func(reported.diff(x)).subs(x, 2), (log(2) + 2*I*pi)/3)

shifted = log(x - 1)/x
check("shifted integral: derivative at x = 3",
      lambda: integrate(shifted, x).diff(x).subs(x, 3), log(2)/3)
check("shifted integral: control, derivative at x = 0.5",
      lambda: integrate(shifted, x).diff(x).subs(x, S.Half), 2*(I*pi - log(2)))


def g(w):
    return meijerg(((1, 1, 1), ()), ((1,), (0, 0)), w)


# G(w) = -Li_2(-w). By dilogarithm inversion, at w = 3 exp(i theta)
# the only Li_2 needed has modulus of its argument 1/3. Continue in
# theta from zero, preserving the sign of theta at the endpoints.
def inverted(theta):
    return pi**2/6 + (log(3) + I*theta)**2/2 + polylog(2, -exp(-I*theta)/3)


lower = exp_polar(-I*pi)
check("Meijer G: hyperexpand polar argument at radius 3",
      lambda: hyperexpand(g(x*lower)).subs(x, 3), inverted(-pi))
check("Meijer G: hyperexpand before substituting polar argument",
      lambda: hyperexpand(g(z)).subs(z, 3*lower), inverted(-pi))
check("Meijer G: direct evalf at angle -pi",
      lambda: g(3*lower), inverted(-pi))
check("Meijer G: control, hyperexpand at radius 0.5",
      lambda: hyperexpand(g(x*lower)).subs(x, S.Half), log(2)**2/2 - pi**2/12)
check("Meijer G: control, approach from angle -0.99999 pi",
      lambda: g(3*exp(-0.99999*I*pi)), inverted(-0.99999*pi))
check("Meijer G: control, direct evalf at angle +pi",
      lambda: g(3*exp_polar(I*pi)), inverted(pi))
check("Meijer G: control, reciprocal formula at radius 3",
      lambda: (log(exp_polar(I*pi)/x)**2/2 + polylog(2, exp_polar(2*I*pi)/x)
               + pi**2/6).subs(x, 3), inverted(-pi))

sys.exit(int(failed))
