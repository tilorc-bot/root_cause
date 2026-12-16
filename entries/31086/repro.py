"""Check equality laws without choosing which ordinal types equal integers."""

from fractions import Fraction
from itertools import permutations

from sympy import Add, Float, Integer, Integral, S, Symbol, sin
from sympy.sets.ordinals import (
    OmegaPower, Ordinal, OrdinalOmega, OrdinalZero, ord0, w,
)


failed = False


def check(name, compute, expected=True, *, may_reject=()):
    """Allow rejection only for inputs outside the operation's domain."""
    global failed
    try:
        try:
            got = compute()
        except may_reject:
            print(f"OK [{name}]")
            return
        want = expected() if callable(expected) else expected
        if got == want:
            print(f"OK [{name}]")
            return
        kind = "wrong-result"
        detail = f"gave {got!r}, expected {want!r}"
    except Exception as exc:
        kind = "exception"
        detail = f"{type(exc).__name__}: {exc}"
    failed = True
    print(f"BUG [{name}] {kind}: {' '.join(detail.split())[:500]}")


def compare(group, label, a, b):
    # Reversing the comparison must give the same answer. Hash equality
    # is required only when the objects actually compare equal.
    check(f"{group}: {label} symmetry", lambda: a == b, lambda: b == a)
    check(f"{group}: {label} equal implies same hash",
          lambda: not (a == b) or hash(a) == hash(b))


check("zero: S.Zero == 0", lambda: S.Zero == 0)
check("zero: hash of S.Zero", lambda: hash(S.Zero), hash(0))
compare("zero", "ord0 and 0", ord0, 0)
compare("zero", "ord0 and S.Zero", ord0, S.Zero)
check("zero: S.Zero == 0 == ord0 implies S.Zero == ord0",
      lambda: not (S.Zero == 0 == ord0) or S.Zero == ord0)
check("zero: set lookup of 0 in {ord0}", lambda: 0 in {ord0}, lambda: ord0 == 0)
check("zero: dict lookup of S.Zero under ord0",
      lambda: {ord0: "found"}.get(S.Zero), lambda: "found" if ord0 == S.Zero else None)
check("zero: ord0 equals another ordinal zero", lambda: ord0 == OrdinalZero())
check("zero: ord0 differs from one", lambda: ord0 == 1, False)

# Ordinals are not scalar Expr arguments. The examples illustrate limits
# of interoperability. If an operation does accept them, check its value.
check("sine: sin(0)", lambda: sin(0), 0)
check("sine: sin(S.Zero)", lambda: sin(S.Zero), 0)
check("sine: sin(ord0) rejected or zero", lambda: sin(ord0), 0,
      may_reject=(AttributeError, TypeError))

one = Ordinal.convert(1)
two = Ordinal(OmegaPower(OrdinalZero(), Integer(2)))
compare("one", "ordinal and 1", one, 1)
check("one: ordinal plus 1", lambda: one + 1, two)
check("two: explicit ordinal equals converted 2",
      lambda: two == Ordinal.convert(2))
compare("two", "ordinal and 2", two, 2)
compare("two", "ordinal and Integer(2)", two, Integer(2))
check("two: add Python rational if supported", lambda: two + Fraction(1, 2), S(5)/2,
      may_reject=(TypeError,))
check("two: add SymPy rational if supported", lambda: two + S.Half, S(5)/2,
      may_reject=(TypeError,))
check("two: add Python float if supported", lambda: two + 0.5, 2.5,
      may_reject=(TypeError,))
check("two: add SymPy float if supported", lambda: two + Float(0.5), Float(2.5),
      may_reject=(TypeError,))
check("two: subtract one if supported", lambda: two - 1, 1, may_reject=(TypeError,))
check("two: divide by two if supported", lambda: two / 2, 1, may_reject=(TypeError,))

ordinal = Ordinal.convert(5)
term = OmegaPower(0, 5)
compare("five", "Ordinal and 5", ordinal, 5)
compare("five", "OmegaPower and 5", term, 5)
compare("five", "OmegaPower and Integer(5)", term, Integer(5))
compare("five", "Ordinal and OmegaPower", ordinal, term)
check("five: transitivity through 5",
      lambda: not (ordinal == 5 == term) or ordinal == term)
check("five: dict lookup of ordinal under 5",
      lambda: ordinal in {5: 1}, lambda: 5 == ordinal)
check("five: set size for OmegaPower and 5",
      lambda: len({term, 5}), lambda: 1 if term == 5 else 2)
check("five: number of distinct set sizes over all orders",
      lambda: len({len(set(p)) for p in permutations((ordinal, term, 5))}), 1)

omega = OrdinalOmega()
expanded = Ordinal(OmegaPower(1, 1))
check("omega: OrdinalOmega equals explicit ordinal", lambda: omega == expanded)
check("omega: hash of explicit ordinal", lambda: hash(expanded), lambda: hash(omega))
check("omega: adding one on the left preserves value", lambda: 1 + w, w)
check("omega: adding one on the left preserves hash",
      lambda: hash(1 + w), lambda: hash(w))
compare("omega", "bare term and OrdinalOmega", OmegaPower(1, 1), omega)
check("omega: equivalent exponents give equal terms",
      lambda: OmegaPower(w, 1), lambda: OmegaPower(1 + w, 1))
check("omega: equivalent exponents give equal term hashes",
      lambda: hash(OmegaPower(w, 1)), lambda: hash(OmegaPower(1 + w, 1)))

# In Cantor normal form the exponents strictly decrease. Equal exponents
# must either be rejected or combined into a single term.
for a, b in [(1, 2), (2, 1)]:
    check(f"constructor: repeated exponent with {a} then {b}",
          lambda: Ordinal(OmegaPower(0, a), OmegaPower(0, b)),
          Ordinal.convert(3), may_reject=(ValueError,))
check("constructor: sum of finite ordinals",
      lambda: one + two, Ordinal.convert(3))
check("constructor: nested ordinals rejected or flattened",
      lambda: Ordinal(w**3 + w**2, w + 1), lambda: w**3 + w**2 + w + 1,
      may_reject=(AttributeError, TypeError, ValueError))

x = Symbol("x")
check("structural equality: unevaluated integral",
      lambda: Integral(1, (x, 0, 2)) == Integer(2), False)
check("structural equality: unevaluated sum",
      lambda: Add(1, 2, evaluate=False) == 3, False)

raise SystemExit(int(failed))
