# Reproduction script for SymPy issue 31760: https://github.com/sympy/sympy/issues/31760
# provenance: model=gpt-6.2-sol reasoning_effort=medium prompt_version=backlog-v1 date=2026-12-14
# Contract: exit 0 = fixed, exit 1 with a 'BUG:' line = still present, other = broken script.
import signal
import sys
import traceback
from functools import cache

from sympy import S, Si, atan, erf, erfc, exp, integrate, pi, sin, sqrt, symbols, tanh


class ReproTimeout(BaseException):
    pass


def on_alarm(signum, frame):
    raise ReproTimeout


def main():
    x, a = symbols("x a", real=True)
    z = symbols("z")
    left, right = -S.One, S.One
    f = exp(-1/x**2)/x**2

    def interval(primitive, lo=left, hi=right):
        return primitive._eval_interval(x, lo, hi)

    def definite(integrand, lo=left, hi=right):
        return integrate(integrand, (x, lo, hi))

    @cache
    def shifted_gaussian(parameter):
        return definite(f.subs(x, x - parameter))

    # On either side of the shift, u = 1/abs(x - parameter) turns
    # the integral from the pole out to distance d into tail(1/d).
    def tail(u):
        return sqrt(pi)*erfc(u)/2

    gaussian = 2*tail(1)
    shifted_values = (
        (S.Zero, gaussian),
        (S.Half, tail(2) + tail(S(2)/3)),
        (left, tail(S.Half)),
        (right, tail(S.Half)),
        (S(-2), tail(S.One/3) - tail(1)),
        (S(2), tail(S.One/3) - tail(1)),
    )

    # Split each primitive at its pole. Each interior correction is the
    # left limit minus the right limit. At an endpoint use the interior limit.
    mixed_expected = 2*erf(1) + 2*tanh(1) - 4
    moving_tanh = tanh(1/(x-a))

    cases = [
        ("Gaussian", lambda: definite(f), gaussian),
        ("Gaussian reversed", lambda: definite(f, right, left), -gaussian),
        ("Gaussian left half", lambda: definite(f, left, S.Zero), tail(1)),
        ("Gaussian right half", lambda: definite(f, S.Zero, right), tail(1)),
        ("Gaussian z=0", lambda: shifted_gaussian(z).subs(z, 0), gaussian),
        ("tanh derivative a=0", lambda: definite(moving_tanh.diff(x)).subs(a, 0),
         2*tanh(1)-2),
        # Substitution gives two copies of the Dirichlet integral
        # from 1 to infinity, each pi/2 - Si(1).
        ("sine integral", lambda: definite(sin(1/x)/x), pi-2*Si(1)),
        ("erfc a=0", lambda: interval(erfc(1/(x-a))).subs(a, 0), 2*erfc(1)),
        ("erfc a=1", lambda: interval(erfc(1/(x-a))).subs(a, 1), erfc(S.Half)),
        ("Si bound=0", lambda: interval(Si(1/x), S.Zero, a).subs(a, 0), S.Zero),
        ("Si bound=-1", lambda: interval(Si(1/x), S.Zero, a).subs(a, -1), pi/2-Si(1)),
        ("even erf argument", lambda: interval(erf(1/x**2)), S.Zero),
        ("squared erf", lambda: interval(erf(1/x)**2), S.Zero),
        ("erf rational argument", lambda: interval(erf((x+1)/x)), erf(2)-2),
        ("fixed mixed jump", lambda: interval(erf(1/x)+tanh(1/x)), mixed_expected),
        ("moving mixed jump", lambda: interval(erf(1/(x-a))+moving_tanh).subs(a, 0),
         mixed_expected),
    ]
    for shift, expected in shifted_values:
        cases.append((f"Gaussian a={shift}",
                      lambda shift=shift: shifted_gaussian(a).subs(a, shift), expected))

    for func, jump_half in ((tanh, S.One), (atan, pi/2)):
        expected = 2*(func(1) - jump_half)
        cases.extend([
            (f"{func} fixed", lambda func=func: interval(func(1/x)), expected),
            (f"{func} a=0", lambda func=func: interval(func(1/(x-a))).subs(a, 0), expected),
            (f"{func} a=1", lambda func=func: interval(func(1/(x-a))).subs(a, 1),
             func(S.Half) - jump_half),
        ])

    failures = []
    for name, calculate, expected in cases:
        try:
            observed = calculate()
        except Exception as exc:
            message = " ".join(str(exc).splitlines())
            failures.append((name, f"exception {type(exc).__name__}: {message}"))
            continue
        if observed != expected and (observed - expected).rewrite(erf).simplify() != 0:
            failures.append((name, f"{name} returned {observed}, expected {expected}"))

    if failures:
        name, message = failures[0]
        if message.startswith("exception "):
            message += f" ({name})"
        if len(failures) > 1:
            message += ". Also failing: " + ", ".join(name for name, _ in failures[1:])
        print(f"BUG: {message}")
        return 1
    return 0


if __name__ == "__main__":
    signal.signal(signal.SIGALRM, on_alarm)
    signal.alarm(50)
    try:
        exit_code = main()
    except ReproTimeout:
        print("BUG: timeout after 50 seconds")
        exit_code = 1
    except Exception:
        traceback.print_exc()
        exit_code = 2
    finally:
        signal.alarm(0)
    sys.exit(exit_code)
