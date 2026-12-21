"""Check irreducibility and factorization for SymPy issue 30845."""

import signal

from sympy import CC, I, Mul, Poly, QQ_I, RR, factor, symbols


x, y = symbols("x y")
failed = False


def timeout(signum, frame):
    raise TimeoutError("exceeded 3 seconds")


def check(name, compute, expected):
    global failed
    signal.alarm(3)
    try:
        got = compute()
        if got == expected:
            print(f"OK [{name}]")
            return
        kind, detail = "wrong-result", f"gave {got}, expected {expected}"
    except TimeoutError as exc:
        kind, detail = "timeout", str(exc)
    except Exception as exc:
        kind, detail = "exception", f"{type(exc).__name__}: {exc}"
    finally:
        signal.alarm(0)
    failed = True
    print(f"BUG [{name}] {kind}: {' '.join(detail.split())[:500]}")


def factorization(expr, domain):
    # For these quadratics the product and factor degrees uniquely determine
    # the factorization up to order and redistribution of scalar units.
    result = factor(expr, domain=domain)
    degrees = sorted(Poly(t, x, domain=domain).degree()
                     for t in Mul.make_args(result) if t.has(x))
    return Poly(result, x, domain=domain), degrees


signal.signal(signal.SIGALRM, timeout)

check("CC x**2 + 1", lambda: Poly(x**2 + 1, x, domain="CC").is_irreducible, False)
check("QQ_I x**2 + 1", lambda: Poly(x**2 + 1, x, domain="QQ_I").is_irreducible, False)
check("RR x**2 - 1", lambda: Poly(x**2 - 1, domain=RR).is_irreducible, False)
check("CC x**2 - 1", lambda: Poly(x**2 - 1, domain=CC).is_irreducible, False)
check("QQ_I x**2 - 1", lambda: Poly(x**2 - 1, domain=QQ_I).is_irreducible, False)

check("CC linear", lambda: Poly(x + I, x, domain=CC).is_irreducible, True)
check("QQ_I linear", lambda: Poly(x + I, x, domain=QQ_I).is_irreducible, True)
check("CC repeated root", lambda: Poly((x - I)**2, x, domain=CC).is_irreducible, False)
# Neither real root of x**2 - 2 is rational.
check("QQ_I x**2 - 2", lambda: Poly(x**2 - 2, x, domain=QQ_I).is_irreducible, True)

# The coefficients in x are coprime. A root would require a square root
# of -(y**2 + 2)/(y**2 + 1) in C(y), impossible with a simple pole at I.
f = x**2*y**2 + x**2 + y**2 + 2
check("factor bivariate default domain", lambda: factor(f), f)
check("CC bivariate irreducible", lambda: Poly(f, x, y, domain=CC).is_irreducible, True)
check("QQ_I bivariate irreducible", lambda: Poly(f, x, y, domain=QQ_I).is_irreducible, True)
check("CC x**2 - y**2", lambda: Poly(x**2 - y**2, x, y, domain=CC).is_irreducible, False)

check("factor CC x**2 + 1", lambda: factorization(x**2 + 1, CC),
      (Poly(x**2 + 1, x, domain=CC), [1, 1]))
check("factor CC x**2 - 1", lambda: factorization(x**2 - 1, CC),
      (Poly(x**2 - 1, x, domain=CC), [1, 1]))
check("factor QQ_I x**2 + 1", lambda: factorization(x**2 + 1, QQ_I),
      (Poly(x**2 + 1, x, domain=QQ_I), [1, 1]))

raise SystemExit(int(failed))
