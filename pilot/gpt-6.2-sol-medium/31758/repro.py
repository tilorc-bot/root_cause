# Reproduction script for SymPy issue 31758: https://github.com/sympy/sympy/issues/31758
# provenance: model=gpt-6.2-sol reasoning_effort=medium prompt_version=backlog-v1 date=2026-12-14
# Contract: exit 0 = fixed, exit 1 with a 'BUG:' line = still present, other = broken script.
"""Reproduce SymPy issue 31758."""
import signal
import traceback

from sympy import Symbol, atan, exp, floor, limit, pi


class LimitTimeout(Exception):
    pass


def on_timeout(signum, frame):
    raise LimitTimeout


def check_limit(expr, x, direction, expected):
    label = f"limit({expr}, x, 0, {direction!r})"
    signal.alarm(8)
    try:
        result = limit(expr, x, 0, direction)
    except LimitTimeout:
        return f"timeout evaluating {label}"
    except ValueError as exc:
        if expected is ValueError:
            return None
        return f"exception {type(exc).__name__}: {exc}"
    except Exception as exc:
        return f"exception {type(exc).__name__}: {exc}"
    finally:
        signal.alarm(0)

    if result != expected:
        expected_text = "ValueError" if expected is ValueError else str(expected)
        return f"{label} returned {result}, expected {expected_text}"
    return None


def main():
    signal.signal(signal.SIGALRM, on_timeout)
    x = Symbol("x")
    angle = atan(1/x)
    # As x approaches zero, 1/x tends to the infinity with the same sign.
    # The arctangent tends to the signed pi/2. Continuity and strict
    # monotonicity of exp preserve the one-sided limits and their inequality.
    # For -1 < x < 0, floor(x) is identically -1.
    cases = (
        (exp(angle), "-", exp(-pi/2)),
        (exp(angle), "+-", ValueError),
        (exp(floor(x)), "-", exp(-1)),
        (angle, "-", -pi/2),
        (exp(angle), "+", exp(pi/2)),
    )
    failures = []
    for expr, direction, expected in cases:
        failure = check_limit(expr, x, direction, expected)
        if failure is not None:
            failures.append(" ".join(failure.splitlines()))

    if failures:
        print("BUG: " + " | ".join(failures))
        return 1
    return 0


if __name__ == "__main__":
    try:
        status = main()
    except Exception:
        traceback.print_exc()
        status = 2
    raise SystemExit(status)
