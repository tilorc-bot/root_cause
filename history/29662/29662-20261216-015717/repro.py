from sympy import Integer
from sympy.sets.ordinals import OmegaPower, Ordinal, omega


def check(name, pair):
    try:
        left, right = pair()
        # The contract only constrains hashes when equality holds.
        if left == right:
            actual, expected = hash(left), hash(right)
            if actual != expected:
                print(f"BUG [{name}] wrong-result: objects compare equal but "
                      f"left hash was {actual}, expected {expected}")
                return False
    except Exception as exc:
        detail = f"{type(exc).__name__}: {exc}".replace("\n", " ")[:500]
        print(f"BUG [{name}] exception: {detail}")
        return False
    print(f"OK [{name}]")
    return True


checks = [
    ("Ordinal: convert(5) and int 5", lambda: (Ordinal.convert(5), 5)),
    ("Ordinal: convert(0) and int 0", lambda: (Ordinal.convert(0), 0)),
    ("Ordinal: convert(1) and int 1", lambda: (Ordinal.convert(1), 1)),
    ("Ordinal: convert(5) and Integer(5)", lambda: (Ordinal.convert(5), Integer(5))),
    ("Ordinal: control, two representations of ordinal 5",
     lambda: (Ordinal.convert(5), Ordinal(OmegaPower(0, 5)))),
    ("Ordinal: control, omega and 1 + omega", lambda: (omega, 1 + omega)),
    ("OmegaPower: (0, 5) and int 5", lambda: (OmegaPower(0, 5), 5)),
    ("OmegaPower: (0, 1) and int 1", lambda: (OmegaPower(0, 1), 1)),
    ("OmegaPower: (0, 5) and Integer(5)", lambda: (OmegaPower(0, 5), Integer(5))),
    ("OmegaPower: control, int and Integer multiplicities",
     lambda: (OmegaPower(0, 5), OmegaPower(0, Integer(5)))),
    ("Integer: control, Integer(5) and int 5", lambda: (Integer(5), 5)),
]

results = [check(name, pair) for name, pair in checks]
raise SystemExit(0 if all(results) else 1)
