from sympy import Mod, Pow, symbols


def check(name, dividend, divisor, expected):
    try:
        # Accept a result that keeps the original powers unevaluated.
        result = Mod(dividend, divisor).doit()
        if result == expected:
            print(f"OK [{name}]")
            return True
        kind = "wrong-result"
        detail = f"gave {result}, expected {expected}"
    except Exception as exc:
        kind = "exception"
        detail = f"{type(exc).__name__}: {exc}"
    print(f"BUG [{name}] {kind}: {' '.join(detail.split())[:500]}")
    return False


n = symbols("n", integer=True, positive=True)
x = symbols("x")
exponent = Pow(2, 3, evaluate=False)
nested = Pow(2, exponent, evaluate=False)
value = 2 ** (2 ** 3)

checks = [
    check("nested power mod positive integer n", nested, n,
          Mod(value, n, evaluate=False)),
    check("nested power mod n + 1", nested, n + 1,
          Mod(value, n + 1, evaluate=False)),
    check("nested power mod unrestricted x", nested, x,
          Mod(value, x, evaluate=False)),
    check("evaluated exponent mod n", Pow(2, 8, evaluate=False), n,
          Mod(value, n, evaluate=False)),
    check("nested power mod 7", nested, 7, value % 7),
    check("base divisible by n", Pow(n, exponent, evaluate=False), n, 0),
]

raise SystemExit(0 if all(checks) else 1)
