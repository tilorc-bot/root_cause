"""Reproduce individual factor calls from SymPy issue 7540."""

import signal

from sympy import factor, symbols
from sympy.core.random import seed


LIMIT = 5


def timed_out(signum, frame):
    raise TimeoutError


def check(name, polynomial, random_seed):
    seed(random_seed)
    signal.alarm(LIMIT)
    try:
        result = factor(polynomial)
        if result == polynomial:
            print(f"OK [{name}]")
            return True
        detail = f"wrong-result: gave {result}, expected {polynomial}"
    except TimeoutError:
        detail = f"timeout: factor did not return within {LIMIT} seconds"
    except Exception as exc:
        detail = f"exception: {type(exc).__name__}: {exc}"
    finally:
        signal.alarm(0)
    print(f"BUG [{name}] {' '.join(detail.split())[:500]}")
    return False


a, b, c, e, f, g, i, j, k, m, n, o = symbols("a b c e f g i j k m n o")

# Zero-based combinations from z.as_terms() with PYTHONHASHSEED=0.
# Spell out the sums to keep the inputs independent of term order.
# Each is linear in n. The n-free part contains two coprime monomials
# b**3*e*m**2 and -a*f**3*i**2, so it shares no factor with -6*a**2*e*i*o.
common = a**2*b*g*m**2 - 6*a**2*e*i*n*o - a*f**3*i**2 + b**3*e*m**2
subset_1702 = common - 6*e**3*i*j*k - 3*a**2*f*g*i*m
subset_2169 = common + 6*a*e**2*i*j*o + 3*b*c*e**2*i*m
comment = common + 6*a*e**2*i*j*o + 2*a**2*c*f*m**2

signal.signal(signal.SIGALRM, timed_out)
checks = [
    ("loop: subset 1702 with seed 18", subset_1702, 18),
    ("loop: control, subset 1702 with seed 0", subset_1702, 0),
    ("loop: subset 2169 with seed 13", subset_2169, 13),
    ("loop: control, subset 2169 with seed 0", subset_2169, 0),
    ("comment: six terms with seed 1", comment, 1),
    ("comment: control, six terms with seed 0", comment, 0),
    ("comment: control, omit the j term with seed 1", comment - 6*a*e**2*i*j*o, 1),
]
results = [check(*case) for case in checks]
raise SystemExit(0 if all(results) else 1)
