"""Check definite integrals of absolute cosines and sines for issue 25066."""

import math
import signal

from sympy import Abs, cos, integrate, pi, sin, symbols


x = symbols("x", real=True)
failed = False


def timed_out(signum, frame):
    raise TimeoutError


signal.signal(signal.SIGALRM, timed_out)


def check(name, integrand, lower, upper, expected, *, numeric=False):
    global failed
    signal.alarm(4)
    try:
        result = integrate(integrand, (x, lower, upper))
        if numeric:
            result = result.evalf()
            matches = math.isclose(float(result), expected, rel_tol=1e-14)
        else:
            matches = (result - expected).simplify() == 0
        if matches:
            print(f"OK [{name}]")
            return
        kind = "wrong-result"
        detail = f"gave {result}, expected {expected}"
    except TimeoutError:
        kind, detail = "timeout", "exceeded 4 seconds"
    except Exception as exc:
        kind, detail = "exception", f"{type(exc).__name__}: {exc}"
    finally:
        signal.alarm(0)
    failed = True
    detail = " ".join(detail.splitlines())
    print(f"BUG [{name}] {kind}: {detail[:500]}")


# Cosine is nonnegative between -pi/2 and pi/2.
c = Abs(cos(x))
check("cosine: absolute value from -1 to 0", c, -1, 0, sin(1))
check("cosine: control, plain cosine from -1 to 0", cos(x), -1, 0, sin(1))
check("cosine: evalf from -1 to 0", c, -1, 0, math.sin(1), numeric=True)
check("cosine: control, plain cosine evalf from -1 to 0",
      cos(x), -1, 0, math.sin(1), numeric=True)
check("cosine: control, reflected interval from 0 to 1", c, 0, 1, sin(1))
check("cosine: from -0.5*pi to 0", c, -pi/2, 0, 1)
check("cosine: control, from -pi to -0.5*pi", c, -pi, -pi/2, 1)

# Each interval between consecutive multiples of pi has area 2.
s = Abs(sin(x))
check("sine: from -2*pi to 0", s, -2*pi, 0, 4)
check("sine: control, from 0 to 2*pi", s, 0, 2*pi, 4)
check("sine: first period from -2*pi to -pi", s, -2*pi, -pi, 2)
check("sine: control, second period from -pi to 0", s, -pi, 0, 2)
check("sine: next positive period from 2*pi to 3*pi", s, 2*pi, 3*pi, 2)

raise SystemExit(int(failed))
