import os
import signal

os.environ["SYMPY_GROUND_TYPES"] = "python"

from sympy import Matrix, ZZ
from sympy.polys.matrices import DM
from sympy.polys.matrices.exceptions import DMRankError


def time_limit(signum, frame):
    raise TimeoutError("exceeded 3 seconds")


def check(name, operation, expected):
    signal.alarm(3)
    try:
        result = operation()
    except TimeoutError as exc:
        kind, detail = "timeout", str(exc)
    except Exception as exc:
        if expected is DMRankError and isinstance(exc, DMRankError):
            print(f"OK [{name}]")
            return True
        kind, detail = "exception", f"{type(exc).__name__}: {exc}"
    else:
        if expected is not DMRankError and result == expected:
            print(f"OK [{name}]")
            return True
        wanted = "DMRankError" if expected is DMRankError else expected
        kind, detail = "wrong-result", f"gave {result}, expected {wanted}"
    finally:
        signal.alarm(0)

    detail = " ".join(detail.split())[:500]
    print(f"BUG [{name}] {kind}: {detail}")
    return False


signal.signal(signal.SIGALRM, time_limit)
checks = [
    ("lll zero 1x1", Matrix([[0]]).lll, DMRankError),
    ("lll zero 1x2", Matrix([[0, 0]]).lll, DMRankError),
    ("lll trailing zero row", Matrix([[1, 0], [0, 0]]).lll, DMRankError),
    ("lll leading zero row", Matrix([[0, 0], [0, 1]]).lll, DMRankError),
    ("lll proportional rows", Matrix([[1, 2], [2, 4]]).lll, DMRankError),
    ("lll nonzero 1x1", Matrix([[1]]).lll, Matrix([[1]])),
    ("lll nonzero 1x2", Matrix([[0, 2]]).lll, Matrix([[0, 2]])),
    ("DomainMatrix lll zero 1x1", DM([[0]], ZZ).lll, DMRankError),
    ("lll_transform zero 1x1", Matrix([[0]]).lll_transform, DMRankError),
    ("lll_transform nonzero 1x2", Matrix([[0, 2]]).lll_transform,
     (Matrix([[0, 2]]), Matrix([[1]]))),
]
results = [check(*case) for case in checks]
raise SystemExit(0 if all(results) else 1)
