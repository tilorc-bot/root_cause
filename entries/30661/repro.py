"""Checks for SymPy issue 30661: is_isomorphic(<a | a**2>, <a | a**3>)."""
import signal
import sys

from sympy.combinatorics.fp_groups import FpGroup
from sympy.combinatorics.free_groups import free_group
from sympy.combinatorics.homomorphisms import is_isomorphic

LIMIT = 15  # seconds per check


class CheckTimeout(BaseException):
    pass


def on_alarm(signum, frame):
    raise CheckTimeout


def check(name, func, expected):
    """Print one line for the check; return True when it is OK."""
    signal.signal(signal.SIGALRM, on_alarm)
    signal.alarm(LIMIT)
    try:
        got = func()
    except CheckTimeout:
        print(f"BUG [{name}] timeout: no result after {LIMIT} s")
        return False
    except Exception as e:
        msg = " ".join(str(e).split())
        print(f"BUG [{name}] exception: {type(e).__name__}: {msg}")
        return False
    finally:
        signal.alarm(0)
    if got == expected:
        print(f"OK [{name}]")
        return True
    print(f"BUG [{name}] wrong-result: got {got!r}, expected {expected!r}")
    return False


F, a = free_group("a")
E, c = free_group("c")


def reported():
    # Cyclic groups of orders 2 and 3: different orders, so not isomorphic.
    return is_isomorphic(FpGroup(F, [a**2]), FpGroup(F, [a**3]))


def orders():
    return (FpGroup(F, [a**2]).order(), FpGroup(F, [a**3]).order())


def other_generator():
    # The same two groups, the second one written with another generator.
    return is_isomorphic(FpGroup(F, [a**2]), FpGroup(E, [c**3]))


results = [
    check("a**2 and a**3 not isomorphic", reported, False),
    check("control, the orders are 2 and 3", orders, (2, 3)),
    check("control, second group on generator c", other_generator, False),
]
sys.exit(0 if all(results) else 1)
