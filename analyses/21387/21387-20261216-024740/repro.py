"""Check the definite integrals and the real antiderivative in issue 21387."""

import signal

from sympy import Piecewise, S, Symbol, cos, integrate, pi, sin


def timeout(signum, frame):
    raise TimeoutError("exceeded 4 seconds")


def check(name, compute, expected):
    signal.alarm(4)
    try:
        actual = compute()
        if actual == expected:
            print(f"OK [{name}]")
            return True
        kind = "wrong-result"
        detail = f"gave {actual}, expected {expected}"
    except TimeoutError as exc:
        kind, detail = "timeout", str(exc) or "timed out"
    except Exception as exc:
        kind, detail = "exception", f"{type(exc).__name__}: {exc}"
    finally:
        signal.alarm(0)
    detail = " ".join(detail.split())
    if len(detail) > 500:
        detail = detail[:497] + "..."
    print(f"BUG [{name}] {kind}: {detail}")
    return False


def integrand(t):
    return abs(cos(t)) * sin(t)


def piecewise_integral(t):
    r = Piecewise(
        (-cos(t), (t > -pi) & (t < -pi/2)),
        (cos(t), (t > -pi/2) & (t < pi/2)),
        (-cos(t), (t > pi/2) & (t < pi)),
    )
    return integrate(r * sin(t), (t, -pi, pi))


def slope(t, point):
    primitive = integrate(integrand(t), t)
    return primitive.diff(t).subs(t, point)


def main():
    signal.signal(signal.SIGALRM, timeout)
    x = Symbol("t")
    t = Symbol("t", real=True)

    # With u = cos(t), a primitive is -u*abs(u)/2 on the whole real line.
    results = [
        check("Definite integral: Abs from -pi to pi",
              lambda: integrate(integrand(x), (x, -pi, pi)), 0),
        check("Definite integral: control, reported Piecewise form",
              lambda: piecewise_integral(x), 0),
        check("Definite integral: Abs from -pi to pi with real t",
              lambda: integrate(integrand(t), (t, -pi, pi)), 0),
        check("Definite integral: from -pi to 0",
              lambda: integrate(integrand(t), (t, -pi, 0)), -1),
        check("Definite integral: control, from 0 to pi",
              lambda: integrate(integrand(t), (t, 0, pi)), 1),
        check("Definite integral: from 2*pi to 3*pi",
              lambda: integrate(integrand(t), (t, 2*pi, 3*pi)), 1),
        check("Definite integral: symmetric with positive cosine",
              lambda: integrate(integrand(t), (t, -pi/4, pi/4)), 0),

        # Test the derivative away from branch boundaries, independently
        # of the choice of integration constant.
        check("Antiderivative: slope at -0.25*pi",
              lambda: slope(t, -pi/4), -S.Half),
        check("Antiderivative: control, slope at -0.75*pi",
              lambda: slope(t, -3*pi/4), -S.Half),
        check("Antiderivative: control, slope at 0.25*pi",
              lambda: slope(t, pi/4), S.Half),
        check("Antiderivative: slope at 2.25*pi",
              lambda: slope(t, 9*pi/4), S.Half),
    ]
    return 0 if all(results) else 1


if __name__ == "__main__":
    raise SystemExit(main())
