"""Check simplify's matrix results and its public one-argument signatures."""

import signal
from typing import Any, get_overloads, get_type_hints

from sympy import (ImmutableMatrix, ImmutableSparseMatrix, Matrix, Set,
                   SparseMatrix, cos, matrices, simplify, sin, symbols)
from sympy.logic.boolalg import Boolean


def accepts_argument(arg):
    # Resolve names imported only under TYPE_CHECKING. The overloads use
    # ordinary classes, so nominal subclass checks suffice for this call.
    names = dict(vars(matrices), Boolean=Boolean, Set=Set)
    for signature in get_overloads(simplify) or [simplify]:
        param = get_type_hints(signature, localns=names).get("expr", Any)
        if param is Any or issubclass(type(arg), param):
            return True
    return False


def timed_out(signum, frame):
    raise TimeoutError


def check(name, compute, expected, mismatch):
    signal.alarm(5)
    try:
        actual = compute()
        if actual == expected:
            print(f"OK [{name}]")
            return True
        kind = "wrong-result"
        detail = mismatch.format(actual, expected)
    except TimeoutError:
        kind, detail = "timeout", "exceeded 5 seconds"
    except Exception as exc:
        kind, detail = "exception", f"{type(exc).__name__}: {exc}"
    finally:
        signal.alarm(0)
    print(f"BUG [{name}] {kind}: {' '.join(detail.split())[:500]}")
    return False


signal.signal(signal.SIGALRM, timed_out)
x = symbols("x")
identity = sin(x)**2 + cos(x)**2
passed = []
for constructor in (Matrix, SparseMatrix, ImmutableMatrix, ImmutableSparseMatrix):
    arg = constructor([[identity]])
    name = type(arg).__name__
    passed.append(check(f"{name} result", lambda: simplify(arg), Matrix([[1]]),
                        "gave {0}, expected {1}"))
    passed.append(check(f"{name} argument type", lambda: accepts_argument(arg), True,
                        f"no simplify overload accepts {name}, expected a match"))
raise SystemExit(0 if all(passed) else 1)
