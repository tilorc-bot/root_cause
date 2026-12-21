"""Check the soundness of ask() on square zero, one and identity matrices."""

import signal

from sympy import Identity, OneMatrix, Q, Symbol, ZeroMatrix, ask


def timed_out(signum, frame):
    raise TimeoutError("exceeded one second")


def check(name, compute, *allowed):
    try:
        signal.alarm(1)
        try:
            result = compute()
            if result in allowed:
                print(f"OK [{name}]")
                return True
            expected = " or ".join(map(repr, allowed))
            kind = "wrong-result"
            detail = f"gave {result!r}, expected {expected}"
        finally:
            signal.alarm(0)
    except TimeoutError as exc:
        kind, detail = "timeout", str(exc)
    except Exception as exc:
        kind, detail = "exception", f"{type(exc).__name__}: {exc}"
    print(f"BUG [{name}] {kind}: {' '.join(detail.split())[:500]}")
    return False


def main():
    signal.signal(signal.SIGALRM, timed_out)
    results = []
    for matrix in (ZeroMatrix(0, 0), OneMatrix(0, 0), Identity(0)):
        label = type(matrix).__name__ + " 0x0"
        results.append(check(f"{label} det", matrix.det, 1))
        results.append(check(f"{label} inverse", matrix.inverse, matrix))

    predicates = (Q.invertible, Q.orthogonal, Q.unitary, Q.fullrank,
                  Q.positive_definite, Q.diagonal)
    # The unique 0x0 matrix and the 1x1 matrix [1] are identities.
    # [0] is singular but diagonal. The 2x2 all-ones matrix has
    # (1, -1) in its kernel and nonzero off-diagonal entries.
    identity = (True,) * 6
    zero = (False,) * 5 + (True,)
    ones = (False,) * 6
    # For symbolic n, sizes 0 and 2 witness opposite answers except
    # for diagonality of the zero matrix, which holds at every size.
    n = Symbol("n", integer=True, nonnegative=True)
    cases = (
        (ZeroMatrix(0, 0), identity),
        (OneMatrix(0, 0), identity),
        (Identity(0), identity),
        (ZeroMatrix(1, 1), zero),
        (OneMatrix(1, 1), identity),
        (OneMatrix(2, 2), ones),
        (ZeroMatrix(n, n), (None,) * 5 + (True,)),
        (OneMatrix(n, n), (None,) * 6),
    )
    for matrix, answers in cases:
        label = f"{type(matrix).__name__} {matrix.rows}x{matrix.cols}"
        for predicate, answer in zip(predicates, answers, strict=True):
            # Per #27445, ask can decline to decide even a known fact.
            allowed = (None,) if answer is None else (answer, None)
            name = f"{label} {predicate}"
            results.append(check(name, lambda: ask(predicate(matrix)), *allowed))
    return int(not all(results))


if __name__ == "__main__":
    raise SystemExit(main())
