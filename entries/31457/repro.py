"""Compare single Cantor normal form terms and their ordinal values."""

import operator

from sympy import Integer
from sympy.sets.ordinals import OmegaPower, Ordinal


operations = {
    "<": operator.lt, "<=": operator.le, "==": operator.eq,
    "!=": operator.ne, ">": operator.gt, ">=": operator.ge,
}


def check(name, op, left, right, expected):
    try:
        result = operations[op](left, right)
        if result == expected:
            print(f"OK [{name}]")
            return True
        kind = "wrong-result"
        detail = f"gave {result!r}, expected {expected}"
    except Exception as exc:
        kind = "exception"
        detail = f"{type(exc).__name__}: {exc}"
    detail = " ".join(detail.splitlines())[:500]
    print(f"BUG [{name}] {kind}: {detail}")
    return False


def main():
    a = OmegaPower(1, 1)  # ω
    b = OmegaPower(0, 5)  # 5
    one = OmegaPower(0, 1)

    # Each row gives the expected results in the order of the operators.
    cases = [
        ("OmegaPower(1,1)", a, "OmegaPower(0,5)", b,
         {">=": True, "<=": False, ">": True, "<": False, "==": False, "!=": True}),
        ("OmegaPower(0,5)", b, "OmegaPower(1,1)", a, {">=": False, "<=": True}),
        ("OmegaPower(1,1)", a, "OmegaPower(1,1)", a, {">=": True, "<=": True}),
        ("OmegaPower(0,1)", one, "OmegaPower(0,5)", b, {"<": True, "<=": True}),
        ("OmegaPower(0,1)", one, "0", 0,
         {"<": False, "==": False, "!=": True, ">": True, "<=": False, ">=": True}),
        ("OmegaPower(1,1)", a, "0", 0, {"<": False}),
        ("OmegaPower(0,1)", one, "1", 1, {"<": False}),
        ("OmegaPower(0,1)", one, "2", 2, {"<": True}),
        ("OmegaPower(0,1)", one, "Integer(0)", Integer(0), {"<": False}),
        ("OmegaPower(0,1)", one, "Integer(2)", Integer(2), {"<": True}),
        ("Ordinal(OmegaPower(1,1))", Ordinal(a), "Ordinal(OmegaPower(0,5))",
         Ordinal(b), {">=": True, "<=": False}),
        ("Ordinal(OmegaPower(0,1))", Ordinal(one), "0", 0, {"<": False}),
    ]
    passed = True
    for lhs, left, rhs, right, comparisons in cases:
        for op, expected in comparisons.items():
            if not check(f"{lhs} {op} {rhs}", op, left, right, expected):
                passed = False
    return 0 if passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
