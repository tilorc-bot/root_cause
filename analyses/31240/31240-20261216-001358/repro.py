"""Compare binomial residues with the falling product in Python integers."""

import signal
from math import factorial, prod

from sympy import Integer, binomial
from sympy.ntheory.residue_ntheory import binomial_mod


def timeout(signum, frame):
    raise TimeoutError("exceeded 2 seconds")


def check(name, compute, expected):
    signal.alarm(2)
    try:
        actual = compute()
        if actual == expected:
            print(f"OK [{name}]")
            return True
        kind = "wrong-result"
        detail = f"gave {actual}, expected {expected}"
    except TimeoutError as exc:
        kind, detail = "timeout", str(exc) or "timed out"
    except Exception as exc:
        kind, detail = "exception", f"{type(exc).__name__}: {exc}"
    finally:
        signal.alarm(0)
    print(f"BUG [{name}] {kind}: {' '.join(detail.split())[:500]}")
    return False


def residue(group, n, m, k):
    # Keep the original argument type for SymPy, even for Integer(1).
    lower = int(m)
    if lower < 0:
        coefficient = 0  # SymPy's documented negative-lower convention.
    else:
        coefficient = prod(n - i for i in range(lower)) // factorial(lower)
    label = f"Integer({m})" if isinstance(m, Integer) else str(m)
    name = f"{group}: binomial_mod({n}, {label}, {k})"
    return check(name, lambda: binomial_mod(n, m, k), coefficient % k)


if __name__ == "__main__":
    signal.signal(signal.SIGALRM, timeout)
    results = [
        residue("modulo 5", -1, 1, 5),
        check("modulo 5: binomial(-1, 1)", lambda: binomial(-1, 1), -1),
        check("modulo 5: binomial(-1, 1) % 5", lambda: binomial(-1, 1) % 5, 4),
        residue("modulo 5", -1, Integer(1), 5),
        residue("modulo 5", 0, 1, 5),
        residue("modulo 5", 1, 1, 5),
        residue("zero lower argument", -1, 0, 5),
        residue("zero lower argument", -1, Integer(0), 5),
        residue("zero lower argument", 0, 0, 5),
        residue("modulo 10", -1, 1, 10),
        residue("modulo 10", 1, 1, 10),
        residue("falling product", -3, 2, 5),
        residue("falling product", -3, 3, 12),
        residue("falling product", -3, Integer(3), 12),
        residue("falling product", -4, 2, 5),
        residue("modulus one", -1, 1, 1),
        residue("negative lower argument", -1, -1, 5),
        residue("negative lower argument", 1, -1, 10),
    ]
    raise SystemExit(0 if all(results) else 1)
