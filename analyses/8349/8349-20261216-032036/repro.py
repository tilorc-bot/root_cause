"""Check the algebraicity questions and the minpoly stall in SymPy #8349."""

import signal

from sympy import S, Symbol, cos, exp, minpoly, pi, sin, sqrt, tan


class CheckTimeout(BaseException):
    pass


def timed_out(signum, frame):
    raise CheckTimeout


def check(name, compute, expected, seconds=2):
    signal.alarm(seconds)
    try:
        actual = compute()
        if actual == expected:
            print(f"OK [{name}]")
            return True
        kind = "wrong-result"
        detail = f"gave {actual}, expected {expected}"
    except CheckTimeout:
        kind = "timeout"
        detail = f"no result within {seconds} seconds, expected {expected}"
    except Exception as exc:
        kind = "exception"
        detail = f"{type(exc).__name__}: {exc}"
    finally:
        signal.alarm(0)
    print(f"BUG [{name}] {kind}: {' '.join(detail.split())[:500]}")
    return False


def trig_sum(b):
    # The reported angles are b = 38 degrees and a = 68 degrees.
    # After dividing by sqrt(3), the terms containing sin(a) combine
    # to 4*sin(b + pi/6)*sin(b - pi/6) = 4*sin(b)**2 - 1.
    a = b + pi/6
    return (-3*sqrt(3) - 2*sqrt(3)*sin(a)*cos(b)
            + 6*sin(a)*cos(b)*tan(b) + 4*sqrt(3)*cos(b)**2)


if __name__ == "__main__":
    signal.signal(signal.SIGALRM, timed_out)
    r = Symbol("r", rational=True)
    x = Symbol("x")
    b = 19*pi/90
    results = [
        check("cosine with pi: is_algebraic at 2*pi over 7",
              lambda: cos(2*pi/7).is_algebraic, True),
        check("cosine with pi: control, exponential form",
              lambda: cos(2*pi/7).rewrite(exp).is_algebraic, True),
        check("cosine without pi: is_algebraic at 2 over 7",
              lambda: cos(S(2)/7).is_algebraic, False),
        check("cosine without pi: control, zero argument",
              lambda: cos(S.Zero).is_algebraic, True),
        check("rational multiple: is_algebraic for symbolic r",
              lambda: cos(pi*r).is_algebraic, True),
        check("trig sum: is_algebraic at 38 degrees",
              lambda: trig_sum(b).is_algebraic, True),
        check("trig sum: minpoly at 38 degrees",
              lambda: minpoly(trig_sum(b), x), x, seconds=15),
        check("trig sum: minpoly at 34 degrees",
              lambda: minpoly(trig_sum(17*pi/90), x), x, seconds=15),
        check("trig sum: control, minpoly at 40 degrees",
              lambda: minpoly(trig_sum(2*pi/9), x), x, seconds=5),
    ]
    raise SystemExit(0 if all(results) else 1)
