"""Check equality contracts without choosing whether ordinals equal integers."""

from fractions import Fraction

from sympy import Add, Float, Integer, Integral, Rational, S, Symbol, sin
from sympy.sets.ordinals import OmegaPower, Ordinal, OrdinalOmega, OrdinalZero, ord0, w


failed = False


def check(name, compute, expected=True):
    global failed
    try:
        actual = compute()
        if callable(expected):
            expected = expected()
        if actual == expected:
            print(f"OK [{name}]")
            return
        kind = "wrong-result"
        detail = f"gave {actual!r}, expected {expected!r}"
    except Exception as exc:
        kind = "exception"
        detail = f"{type(exc).__name__}: {exc}"
    failed = True
    print(f"BUG [{name}] {kind}: {' '.join(detail.split())[:500]}")


def check_hash(name, a, b):
    # Unequal keys may have either equal or different hashes.
    check(name, lambda: not (a == b) or hash(a) == hash(b))


def check_substitution(name, ordinal, integer, operation):
    # Best Practices permits replacing equal SymPy objects in expressions.
    # If the objects are distinct, no extra ordinal operations are required.
    check(name, lambda: not (ordinal == integer)
          or operation(ordinal) == operation(integer))


check("S.Zero == 0", lambda: S.Zero == 0)
check("0 == ord0 agrees with ord0 == 0", lambda: 0 == ord0, lambda: ord0 == 0)
check("S.Zero == ord0 agrees with 0 == ord0",
      lambda: S.Zero == ord0, lambda: 0 == ord0)
check("ord0 == S.Zero agrees with S.Zero == ord0",
      lambda: ord0 == S.Zero, lambda: S.Zero == ord0)
check("ord0 == OrdinalZero()", lambda: ord0 == OrdinalZero())
check_hash("equal hashes for two ordinal zeros", ord0, OrdinalZero())
check_hash("equal hashes if ord0 == 0", ord0, 0)
check_hash("equal hashes if ord0 == S.Zero", ord0, S.Zero)
check("dict lookup by 0 agrees with ord0 == 0",
      lambda: 0 in {ord0: 1}, lambda: ord0 == 0)
check("set size for 0 and ord0", lambda: len({0, ord0}),
      lambda: 1 if 0 == ord0 else 2)

check_substitution("sin(ord0) if ord0 equals S.Zero", ord0, S.Zero, sin)
check("sin(0)", lambda: sin(0), S.Zero)
check("sin(S.Zero)", lambda: sin(S.Zero), S.Zero)

two = Ordinal(OmegaPower(OrdinalZero(), Integer(2)))
check("ordinal 2 == 2 agrees with 2 == ordinal 2",
      lambda: two == 2, lambda: 2 == two)
check("ordinal 2 == Integer(2) is symmetric",
      lambda: two == Integer(2), lambda: Integer(2) == two)
check("ordinal 2 == Ordinal.convert(2)", lambda: two == Ordinal.convert(2))
check("ordinal 2 plus 1", lambda: two + 1, Ordinal.convert(3))
check("ordinal 2 differs from 3", lambda: two == 3, False)

for name, operation in [
    ("add Rational", lambda x: x + Rational(1, 2)),
    ("add Fraction", lambda x: x + Fraction(1, 2)),
    ("add Float", lambda x: x + Float(0.5)),
    ("add float", lambda x: x + 0.5),
    ("subtract 1", lambda x: x - 1),
    ("divide by 2", lambda x: x / 2),
]:
    check_substitution(f"{name} if ordinal 2 equals Integer(2)",
                       two, Integer(2), operation)

a = Ordinal.convert(5)
b = OmegaPower(0, 5)
for label, value in [("Ordinal", a), ("OmegaPower", b)]:
    check(f"{label} equality with 5 is symmetric",
          lambda: value == 5, lambda: 5 == value)
    check(f"{label} equality with Integer(5) is symmetric",
          lambda: value == Integer(5), lambda: Integer(5) == value)
    check_hash(f"equal hashes if {label} == 5", value, 5)
    check_hash(f"equal hashes if {label} == Integer(5)", value, Integer(5))

check("Ordinal == 5 == OmegaPower implies Ordinal == OmegaPower",
      lambda: not (a == 5 == b) or a == b)
check("set size independent of insertion order",
      lambda: len({5, a, b}), lambda: len({a, b, 5}))
check("dict lookup by Integer(5) agrees with ordinal equality",
      lambda: Integer(5) in {a: 1}, lambda: a == Integer(5))

# The two other ordinal cases in the discussion changed after the report.
omega = OrdinalOmega()
plain = Ordinal(OmegaPower(1, 1))
check("OrdinalOmega equals explicit omega", lambda: omega == plain)
check("hashes of the two forms of omega", lambda: hash(omega), lambda: hash(plain))


def rejects_repeated_power(i, j):
    try:
        Ordinal(OmegaPower(0, i), OmegaPower(0, j))
    except ValueError:
        return True
    return False


check("reject repeated exponent in 1 + 2", lambda: rejects_repeated_power(1, 2))
check("reject repeated exponent in 2 + 1", lambda: rejects_repeated_power(2, 1))
# The proposed Ordinal(left, right) overload is outside the constructor's
# contract. Its supported inputs are the individual OmegaPower terms.
left, right = w**3 + w**2, w + 1
check("construct sum from descending terms",
      lambda: Ordinal(*left.terms, *right.terms), lambda: left + right)
check("unevaluated sum differs from 3",
      lambda: Add(1, 2, evaluate=False) == 3, False)
check("unevaluated integral differs from Integer(2)",
      lambda: Integral(1, (Symbol("x"), 0, 2)) == Integer(2), False)

raise SystemExit(int(failed))
