# Reproduction script for SymPy issue 31758: https://github.com/sympy/sympy/issues/31758
# provenance: model=gpt-6.3-astra reasoning_effort=high prompt_version=review-v1 date=2026-12-14
# Contract: exit 0 = fixed, exit 1 with a 'BUG:' line = still present, other = broken script.
import signal

from sympy import atan, exp, floor, limit, pi, symbols


def timeout(signum, frame):
    print("BUG: timeout computing limits at zero")
    raise SystemExit(1)


def main():
    signal.signal(signal.SIGALRM, timeout)
    signal.alarm(30)
    x = symbols("x")
    angle = atan(1/x)
    f = exp(angle)
    # As x approaches zero from either side, 1/x tends to the
    # corresponding signed infinity. The two exponentials are distinct.
    cases = [
        (angle, "-", -pi/2),
        (f, "-", exp(-pi/2)),
        (f, "+", exp(pi/2)),
        (f, "+-", ValueError),
        (exp(floor(x)), "-", exp(-1)),  # floor(x) = -1 on (-1, 0)
    ]
    failures = []
    for expr, direction, expected in cases:
        try:
            result = limit(expr, x, 0, direction)
        except Exception as exc:
            if expected is ValueError and isinstance(exc, ValueError):
                continue
            message = " ".join(str(exc).splitlines())
            failures.append(f"exception {type(exc).__name__}: {message}")
        else:
            if expected is ValueError or result != expected:
                want = "ValueError" if expected is ValueError else expected
                failures.append(
                    f"limit({expr}, x, 0, {direction!r}) returned {result}, expected {want}"
                )
    signal.alarm(0)
    if failures:
        print("BUG: " + " | ".join(failures))
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
