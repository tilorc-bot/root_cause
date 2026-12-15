"""Check rejection of fractional Range indices and nearby valid lookups."""

from sympy import Float, Integer, Range, Rational, S, Symbol, oo


# The report requires rejection without prescribing a particular exception.
REJECT = (TypeError, ValueError, IndexError)


def check(name, compute, expected):
    try:
        actual = compute()
    except Exception as exc:
        if expected is not REJECT or not isinstance(exc, REJECT):
            detail = f"{type(exc).__name__}: {exc}".replace("\n", " ")
            print(f"BUG [{name}] exception: {detail[:500]}")
            return False
    else:
        if expected is REJECT or actual != expected:
            wanted = "index rejection" if expected is REJECT else str(expected)
            detail = f"gave {actual}, expected {wanted}".replace("\n", " ")
            print(f"BUG [{name}] wrong-result: {detail[:500]}")
            return False
    print(f"OK [{name}]")
    return True


def main():
    whole = Range(10)
    evens = Range(0, 10, 2)
    three_halves = Rational(3, 2)
    n = Symbol("n", integer=True, nonnegative=True)

    cases = [
        ("float index", lambda: whole[1.5], REJECT),
        ("rational index", lambda: whole[three_halves], REJECT),
        ("rational index on even range", lambda: evens[three_halves], REJECT),

        # Check the reported values independently of whether indexing succeeds.
        ("float 1.5 excluded", lambda: whole.contains(Float(1.5)), S.false),
        ("rational three halves excluded", lambda: whole.contains(three_halves), S.false),
        ("odd 3 excluded from evens", lambda: evens.contains(3), S.false),

        ("negative rational index", lambda: evens[-three_halves], REJECT),
        ("descending range", lambda: Range(10, 0, -2)[three_halves], REJECT),
        ("right-infinite range", lambda: Range(3, oo, 2)[three_halves], REJECT),
        ("fractional slice start", lambda: whole[1.5:3], REJECT),

        ("Python integer index", lambda: whole[1], 1),
        ("SymPy integer index", lambda: evens[Integer(2)], 4),
        ("negative integer index", lambda: evens[-2], 6),
        ("symbolic integer index", lambda: Range(3, oo, 2)[n], 3 + 2*n),
    ]
    results = [check(*case) for case in cases]
    return 0 if all(results) else 1


if __name__ == "__main__":
    raise SystemExit(main())
