"""Check positive definiteness on either side of the full column rank boundary."""

import signal
import sys

from sympy import MatrixSymbol, Q, ask
from sympy.assumptions.ask import _ask_recursive


def timeout(signum, frame):
    raise TimeoutError("exceeded 4 seconds")


def check(name, query, expected):
    signal.alarm(4)
    try:
        result = query()
    except TimeoutError as exc:
        error = f"timeout: {exc}"
    except Exception as exc:
        error = f"exception: {type(exc).__name__}: {exc}"
    else:
        if result is expected:
            print(f"OK [{name}]")
            return 0
        error = f"wrong-result: gave {result!r}, expected {expected!r}"
    finally:
        signal.alarm(0)
    print(f"BUG [{name}] {' '.join(error.splitlines())[:500]}")
    return 1


def main():
    signal.signal(signal.SIGALRM, timeout)
    failures = 0
    for rows, cols, expected in [(2, 3, False), (3, 5, False),
                                 (2, 2, True), (3, 2, True)]:
        A = MatrixSymbol("A", rows, cols)
        M = MatrixSymbol("M", rows, rows)
        facts = Q.fullrank(A)
        label = f"{rows}x{cols} full rank"
        if (rows, cols) != (2, 3):
            # For real A of full column rank, Av is nonzero whenever v is.
            facts &= Q.real_elements(A)
            label += " over the reals"

        failures += check(
            f"A.T*M*A: {label}",
            lambda: ask(Q.positive_definite(A.T*M*A), Q.positive_definite(M) & facts),
            expected,
        )
        failures += check(
            f"A.T*A: {label}",
            lambda: ask(Q.positive_definite(A.T*A), facts),
            expected,
        )

    # Repeat the query used by test_positive_definite in test_matrices.py.
    X = MatrixSymbol("X", 2, 2)
    Y = MatrixSymbol("Y", 2, 3)
    failures += check(
        "A.T*M*A: recursive query from test_positive_definite",
        lambda: _ask_recursive(Q.positive_definite(Y.T*X*Y),
                               Q.positive_definite(X) & Q.fullrank(Y)),
        False,
    )
    return int(failures != 0)


if __name__ == "__main__":
    sys.exit(main())
