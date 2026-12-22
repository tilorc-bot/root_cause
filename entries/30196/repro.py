"""SymPy issue 30196: FiniteExtension treats a zero divisor as a unit.

K = QQ[x]/(x**2 - 1), a = x - 1, b = x + 1.  a and b are nonzero and
a*b = x**2 - 1 = 0 in K, so a has no inverse: a*c = 1 would give
b = b*a*c = 0.  Hence is_unit(a) cannot be True, and 1 is not a multiple of a,
so 1 % a cannot be 0.
"""
import sys

from sympy import Poly, QQ, symbols
from sympy.polys.agca.extensions import FiniteExtension
from sympy.polys.polyerrors import NotInvertible

x = symbols("x")
failed = False


def check(name, func):
    """func returns None when all is well, otherwise the detail of the BUG."""
    global failed
    try:
        detail = func()
        kind = "wrong-result"
    except Exception as e:
        detail = f"{type(e).__name__}: {e}"
        kind = "exception"
    if detail is None:
        print(f"OK [{name}]")
    else:
        failed = True
        print(f"BUG [{name}] {kind}: " + " ".join(detail.split()))


def setup():
    K = FiniteExtension(Poly(x**2 - 1, x, domain=QQ))
    return K, K(x - 1), K(x + 1)


def is_unit():
    K, a, b = setup()
    result = K.is_unit(a)
    if result:
        return (f"is_unit(x - 1) is {result} in {K}, but "
                f"(x - 1)*(x + 1) = {a*b} there, so x - 1 has no inverse")


def mod():
    K, a, b = setup()
    try:
        r = K.one % a
    except (ZeroDivisionError, NotInvertible, NotImplementedError):
        return None  # refusing the division, as 1/a does, is correct
    # 1 = q*a + r. Multiplying by b removes q*a, so b*r must equal b.
    if b*r != b:
        return (f"1 % (x - 1) is {r} in {K}, but 1 - ({r}) is not a multiple "
                "of the zero divisor x - 1")


def truediv():
    K, a, b = setup()
    try:
        q = K.one / a
    except ZeroDivisionError:
        return None
    return f"1/(x - 1) is {q} in {K}, expected ZeroDivisionError"


def irreducible():
    # QQ[x]/(x**2 - 2) is a field, and (x - 1)*(x + 1) = 1 in it.
    K = FiniteExtension(Poly(x**2 - 2, x, domain=QQ))
    a = K(x - 1)
    got = (K.is_unit(a), K.one % a, K.one / a)
    if got != (True, K.zero, K(x + 1)):
        return f"is_unit(a), 1 % a, 1/a are {got} for a = x - 1 in {K}"


check("is_unit(x - 1) modulo x**2 - 1", is_unit)
check("1 % (x - 1) modulo x**2 - 1", mod)
check("control, dividing 1 by x - 1 raises", truediv)
check("control, x - 1 modulo the irreducible x**2 - 2", irreducible)
sys.exit(1 if failed else 0)
