import signal

from sympy import MatrixSymbol, Q, ask, symbols
from sympy.assumptions.ask import _ask_recursive


def time_limit(signum, frame):
    raise TimeoutError("query exceeded 4 seconds")


def check(name, product, assumptions, expected, query=ask):
    signal.alarm(4)
    try:
        result = query(Q.positive_definite(product), assumptions)
    except TimeoutError as exc:
        print(f"BUG [{name}] timeout: {exc}")
    except Exception as exc:
        detail = f"{type(exc).__name__}: {exc}"
        print(f"BUG [{name}] exception: {' '.join(detail.split())[:500]}")
    else:
        if result is expected:
            print(f"OK [{name}]")
            return True
        print(f"BUG [{name}] wrong-result: gave {result}, expected {expected}")
    finally:
        signal.alarm(0)
    return False


signal.signal(signal.SIGALRM, time_limit)
A = MatrixSymbol("A", 2, 3)
M = MatrixSymbol("M", 2, 2)
given = Q.positive_definite(M) & Q.fullrank(A)

# Any nonzero vector in the kernel of A also lies in both product kernels.
passed = [
    check("wide 2x3 congruence", A.T*M*A, given, False),
    check("wide 2x3 Gram", A.T*A, Q.fullrank(A), False),
    # The cited test_positive_definite uses the recursive query directly.
    check("wide 2x3 recursive congruence", A.T*M*A, given, False, _ask_recursive),
]

# With real entries, reversing the Gram product tests row independence.
passed.append(check("wide 2x3 reversed Gram", A*A.T,
                    Q.fullrank(A) & Q.real_elements(A), True))

for rows, cols, shape in [(2, 2, "square 2x2"), (3, 2, "tall 3x2")]:
    B = MatrixSymbol("B", rows, cols)
    N = MatrixSymbol("N", rows, rows)
    full = Q.fullrank(B) & Q.real_elements(B)
    # B maps every nonzero vector to a nonzero vector.
    passed.append(check(f"{shape} congruence", B.T*N*B,
                        full & Q.positive_definite(N), True))
    passed.append(check(f"{shape} Gram", B.T*B, full, True))

m, n = symbols("m n", integer=True, positive=True)
W = MatrixSymbol("W", m, m + 1)
S = MatrixSymbol("S", m, n)
P = MatrixSymbol("P", m, m)
passed.append(check("symbolically wide congruence", W.T*P*W,
                    Q.fullrank(W) & Q.positive_definite(P), False))
# Independent dimensions permit both wide and tall full-rank matrices.
passed.append(check("unknown shape ordering", S.T*P*S,
                    Q.fullrank(S) & Q.real_elements(S) & Q.positive_definite(P), None))

raise SystemExit(0 if all(passed) else 1)
