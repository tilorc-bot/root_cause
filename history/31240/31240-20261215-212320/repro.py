from math import factorial, prod
import sys

from sympy import Integer, binomial
from sympy.ntheory.residue_ntheory import binomial_mod


def check(name, compute, expected):
    try:
        actual = compute()
        if actual == expected:
            print(f"OK [{name}]")
            return True
        kind = "wrong-result"
        detail = f"gave {actual}, expected {expected}"
    except Exception as exc:
        kind = "exception"
        detail = f"{type(exc).__name__}: {exc}"
    detail = " ".join(detail.splitlines())[:500]
    print(f"BUG [{name}] {kind}: {detail}")
    return False


def check_mod(n, m, k):
    # Use Python integers for the falling product, including the empty product.
    # SymPy defines the coefficient as zero for negative lower arguments.
    r = int(m)
    coefficient = prod(n - i for i in range(r)) // factorial(r) if r >= 0 else 0
    lower = f"Integer({m})" if isinstance(m, Integer) else str(m)
    name = f"binomial_mod({n}, {lower}, {k})"
    return check(name, lambda: binomial_mod(n, m, k), coefficient % k)


results = [
    check_mod(-1, 1, 5),
    check("binomial(-1, 1)", lambda: binomial(-1, 1), -1),
    check("binomial(-1, 1) % 5", lambda: binomial(-1, 1) % 5, 4),
    check_mod(-1, 0, 5),
    check_mod(-1, 1, 10),
    check_mod(-1, Integer(1), 5),
    check_mod(-3, 2, 5),
    check_mod(-3, 3, 12),
    check_mod(-3, Integer(3), 12),
    # Zero residues with negative n, then controls across the sign boundaries.
    check_mod(-3, 2, 6),
    check_mod(-1, 1, 1),
    check_mod(-1, -2, 5),
    check_mod(-3, -1, 5),
    check_mod(1, -1, 10),
    check_mod(0, 0, 5),
    check_mod(0, 1, 5),
    check_mod(1, 1, 5),
    check_mod(5, 2, 7),
]
sys.exit(0 if all(results) else 1)
