"""Check definite integrals of |sin(x) cos(x)| for SymPy issue 18384."""

import signal

from sympy import Integral, S, cos, integrate, pi, sin, symbols


class CheckTimeout(BaseException):
    pass


def timed_out(signum, frame):
    raise CheckTimeout


def check(name, compute, expected):
    signal.alarm(5)
    try:
        actual = compute()
        if actual == expected:
            print(f"OK [{name}]")
            return True
        kind = "wrong-result"
        detail = f"gave {actual}, expected {expected}"
    except CheckTimeout:
        kind, detail = "timeout", "exceeded 5 seconds"
    except Exception as exc:
        kind, detail = "exception", f"{type(exc).__name__}: {exc}"
    finally:
        signal.alarm(0)

    detail = " ".join(detail.split())
    if len(detail) > 500:
        detail = detail[:497] + "..."
    print(f"BUG [{name}] {kind}: {detail}")
    return False


def main():
    signal.signal(signal.SIGALRM, timed_out)
    phi, x = symbols("phi x", real=True)
    results = [check(
        "Integral.doit from pi to 2pi",
        lambda: Integral(abs(sin(phi)*cos(phi)), (phi, pi, 2*pi)).doit(),
        1,
    )]

    product = sin(x)*cos(x)
    magnitude = abs(product)
    # Each quadrant contributes 1/2 by periodicity. On the interior
    # subinterval, sin(x)**2/2 increases from 1/8 to 3/8.
    cases = [
        ("first quadrant", magnitude, 0, pi/2, S.Half),
        ("second quadrant", magnitude, pi/2, pi, S.Half),
        ("third quadrant", magnitude, pi, 3*pi/2, S.Half),
        ("fourth quadrant", magnitude, 3*pi/2, 2*pi, S.Half),
        ("inside third quadrant", magnitude, 7*pi/6, 4*pi/3, S.One/4),
        ("from 0 to pi", magnitude, 0, pi, 1),
        ("from 0 to 2pi", magnitude, 0, 2*pi, 2),
        ("double angle from pi to 2pi", abs(sin(2*x))/2, pi, 2*pi, 1),
        ("signed product from pi to 2pi", product, pi, 2*pi, 0),
    ]
    for name, expr, a, b, expected in cases:
        results.append(check(name, lambda: integrate(expr, (x, a, b)), expected))
    return 0 if all(results) else 1


if __name__ == "__main__":
    raise SystemExit(main())
