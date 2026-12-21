from sympy import I, Q, Symbol, ask, symbols


failed = False


def check(name, proposition, expected, assumptions=True):
    global failed
    try:
        actual = ask(proposition, assumptions)
    except Exception as exc:
        detail = f"{type(exc).__name__}: {exc}"
        print(f"BUG [{name}] exception: {' '.join(detail.split())[:500]}")
    else:
        if actual is expected:
            print(f"OK [{name}]")
            return
        print(f"BUG [{name}] wrong-result: gave {actual!r}, expected {expected!r}")
    failed = True


# The issue body declares x real when constructing the symbol.
x = Symbol("x", real=True)
check("I*x: Q.real with real x", Q.real(I*x), None)
check("I*x: Q.imaginary with real x", Q.imaginary(I*x), None)
check("I*x: Q.imaginary with zero x", Q.imaginary(I*x), False, Q.zero(x))
check("I*x: control, Q.real with zero x", Q.real(I*x), True, Q.zero(x))
check("I*x: control, Q.real with nonzero x", Q.real(I*x), False, Q.nonzero(x))
check("I*x: control, Q.imaginary with nonzero x", Q.imaginary(I*x), True, Q.nonzero(x))
check("I*x: control, Q.real at x = 0", Q.real(0), True)
check("I*x: control, Q.imaginary at x = 0", Q.imaginary(0), False)

# The comment supplies both assumptions to ask on otherwise free symbols.
x, y = symbols("x y")
given = Q.real(x) & Q.imaginary(y)
check("x*y: Q.imaginary with real x and imaginary y", Q.imaginary(x*y), None, given)
check("x*y: Q.real with real x and imaginary y", Q.real(x*y), None, given)
check("x*y: Q.imaginary with zero x", Q.imaginary(x*y), False,
      Q.zero(x) & Q.imaginary(y))
check("x*y: control, Q.imaginary with nonzero x", Q.imaginary(x*y), True,
      Q.nonzero(x) & Q.imaginary(y))
check("x*y: control, Q.imaginary with unrestricted x", Q.imaginary(x*y), None,
      Q.imaginary(y))
check("x*y: control, Q.real of imaginary y", Q.real(y), False, Q.imaginary(y))

raise SystemExit(int(failed))
