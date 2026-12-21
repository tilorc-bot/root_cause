"""Check completeness of solveset on restricted domains for issue 31699."""

import signal

from sympy import (
    I, S, FiniteSet, ImageSet, Interval, Lambda, asinh, cos, log, pi, sin,
    sinh, solveset, symbols,
)


class CheckTimeout(BaseException):
    pass


def timed_out(signum, frame):
    raise CheckTimeout


def check(name, compute, expected):
    signal.alarm(4)
    try:
        actual = compute()
        # The parameter of an ImageSet may be a fresh Dummy.
        if actual.dummy_eq(expected):
            print(f"OK [{name}]")
            return True
        detail = f"wrong-result: gave {actual}, expected {expected}"
    except CheckTimeout:
        detail = "timeout: exceeded 4 seconds"
    except Exception as exc:
        detail = f"exception: {type(exc).__name__}: {exc}"
    finally:
        signal.alarm(0)
    print(f"BUG [{name}] {' '.join(detail.split())[:500]}")
    return False


def main():
    signal.signal(signal.SIGALRM, timed_out)
    x, y = symbols("x y")
    n = symbols("n", integer=True)
    period = Interval(0, 2*pi)
    s = sin(x)
    g = sin(pi*x/6)
    h = sin(x + I*log(2))
    c = 3*I/4
    results = []

    # s*(s + 1) vanishes at the zeros and minima of sine.
    results.append(check("sine on closed interval",
                         lambda: solveset(s**2 + s, x, period),
                         FiniteSet(0, pi, 3*pi/2, 2*pi)))
    results.append(check("sine on open interval",
                         lambda: solveset(s**2 + s, x, Interval.open(0, 2*pi)),
                         FiniteSet(pi, 3*pi/2)))
    results.append(check("sine with opposite sign",
                         lambda: solveset(s**2 - s, x, period),
                         FiniteSet(0, pi/2, pi, 2*pi)))
    results.append(check("sine minimum alone",
                         lambda: solveset(s + 1, x, period),
                         FiniteSet(3*pi/2)))
    results.append(check("polynomial on closed interval",
                         lambda: solveset(y**2 + y, y, period),
                         FiniteSet(0)))
    results.append(check("cosine on closed interval",
                         lambda: solveset(cos(x)**2 + cos(x), x, period),
                         FiniteSet(pi/2, pi, 3*pi/2)))

    # The angles pi/6 and 5*pi/6 both give g = 1/2, with period 12 in x.
    for residue in (1, 5):
        results.append(check(
            f"integer sine contains 12*n + {residue}",
            lambda r=residue: solveset(g**2 - g/2, x, S.Integers).contains(12*n + r),
            S.true,
        ))
    results.append(check("integer sine with integral values over one period",
                         lambda: solveset(g**2 - g, x, S.Integers).intersect(
                             Interval.Ropen(0, 12)),
                         FiniteSet(0, 3, 6)))

    # sinh is increasing and sinh(3/2) > 3/2 + (3/2)**3/6 > 2.
    for upper in (S(3)/2, S(2)):
        results.append(check(
            f"hyperbolic sine up to {float(upper)}",
            lambda b=upper: solveset(sinh(x)**2 - 2*sinh(x), x, Interval(0, b)),
            FiniteSet(0, asinh(2)),
        ))

    # h = (5*sin(x) + 3*I*cos(x))/4, so (h - c)**2 = 0 iff cos(x) = 1.
    results.append(check("complex shift with real domain",
                         lambda: solveset(h**2 - 2*c*h + c**2, x, S.Reals),
                         ImageSet(Lambda(n, 2*pi*n), S.Integers)))
    return 0 if all(results) else 1


if __name__ == "__main__":
    raise SystemExit(main())
