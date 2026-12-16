"""Check the definite integrals and periodic solver examples in issue 28400."""
import signal

from sympy import Abs, Interval, Rational, S, Symbol, cos, integrate, pi, sin
from sympy.solvers.inequalities import _solve_inequality, solve_univariate_inequality
from sympy.solvers.solveset import solvify


x = Symbol("x")
k = Symbol("k", integer=True)


class Deadline(BaseException):
    pass


def expired(signum, frame):
    raise Deadline


def check(name, compute, expected, seconds=2):
    signal.alarm(seconds)
    try:
        actual = compute()
        if actual == expected:
            print(f"OK [{name}]")
            return True
        detail = f"wrong-result: gave {actual}, expected {expected}"
    except Deadline:
        detail = f"timeout: exceeded {seconds} seconds"
    except Exception as exc:
        detail = f"exception: {type(exc).__name__}: {exc}"
    finally:
        signal.alarm(0)
    print(f"BUG [{name}] {' '.join(detail.split())[:500]}")
    return False


def main():
    signal.signal(signal.SIGALRM, expired)
    # Each period of |sin(k*x)| or |cos(k*x)| has area 2/|k|.
    # There are 2*|k| such periods on [0, 2*pi] for nonzero integer k.
    cases = [
        ("sin(2x): full interval", sin(2*x), 0, 2*pi, 4),
        ("sin(2x): control, one sine cycle", sin(2*x), 0, pi, 2),
        ("sin(kx): k = 3", sin(3*x), 0, 2*pi, 4),
        ("sin(kx): k = 4", sin(4*x), 0, 2*pi, 4),
        ("sin(kx): k = -2", sin(-2*x), 0, 2*pi, 4),
        ("sin(kx): control, k = 1", sin(x), 0, 2*pi, 4),
        ("sin(kx): control, k = 0", sin(0*x), 0, 2*pi, 0),
        ("cos(kx): k = 2", cos(2*x), 0, 2*pi, 4),
        ("cos(kx): control, k = 1", cos(x), 0, 2*pi, 4),
        ("shorter interval: zero to 3 pi over 2", sin(2*x), 0, 3*pi/2, 3),
        ("shorter interval: zero to 5 pi over 4", sin(2*x), 0, 5*pi/4, Rational(5, 2)),
        ("shorter interval: third half-wave", sin(2*x), pi, 3*pi/2, 1),
        ("shorter interval: control, second half-wave", sin(2*x), pi/2, pi, 1),
    ]
    passed = []
    for name, wave, lower, upper, area in cases:
        passed.append(check(name, lambda: integrate(Abs(wave), (x, lower, upper)), area))

    # The two public solvers give representatives in one period [0, pi).
    passed.append(check("periodic solvers: solvify roots in one period",
                        lambda: set(solvify(sin(2*x), x, S.Reals)), {0, pi/2}))
    passed.append(check("periodic solvers: positive interval in one period",
                        lambda: solve_univariate_inequality(sin(2*x) > 0, x, relational=False),
                        Interval.open(0, pi/2)))
    # _solve_inequality promises to preserve the truth of the input relation.
    passed.append(check("periodic solvers: _solve_inequality at 5 pi over 4",
                        lambda: _solve_inequality(sin(2*x) > 0, x).subs(x, 5*pi/4),
                        S.true))

    # Specialize only after integration to distinguish this from a numeric k.
    passed.append(check("sin(kx): symbolic k then k = 2",
                        lambda: integrate(abs(sin(k*x)), (x, 0, 2*pi)).subs(k, 2),
                        4, seconds=10))
    return 0 if all(passed) else 1


if __name__ == "__main__":
    raise SystemExit(main())
