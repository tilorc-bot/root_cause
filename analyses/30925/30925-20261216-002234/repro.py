"""Numerical evaluation of the seven examples in SymPy issue 30925."""
import signal
from contextlib import nullcontext

from mpmath import mp
from sympy import Abs, I, Mul, Product, log, oo, symbols, zoo
from sympy.core.parameters import evaluate

mp.dps = 40
failed = False


def timeout(signum, frame):
    raise TimeoutError("exceeded 2 seconds")


signal.signal(signal.SIGALRM, timeout)


def matches(value, expected, digits):
    if digits is None:
        return value == expected
    # Compare the returned numbers without calling evalf again outside
    # the context. In particular, Float(24) == 24 is structural equality.
    if value.has(Abs, log, Product):
        return False
    real, imag = value.as_real_imag()
    if not (real.is_Number and imag.is_Number):
        return False
    return abs(mp.mpc(real, imag) - expected) <= mp.power(10, -digits) * abs(expected)


def check(name, compute, expected, digits=None, *, disabled=False):
    global failed
    signal.alarm(2)
    try:
        with evaluate(False) if disabled else nullcontext():
            value = compute()
        if matches(value, expected, digits):
            print(f"OK [{name}]")
            return
        kind = "wrong-result"
        detail = f"gave {value}, expected {expected}"
    except TimeoutError as exc:
        kind, detail = "timeout", str(exc)
    except Exception as exc:
        kind, detail = "exception", f"{type(exc).__name__}: {exc}"
    finally:
        signal.alarm(0)
    failed = True
    print(f"BUG [{name}] {kind}: {' '.join(detail.split())[:500]}")


check("absolute value: 1 + I with evaluation off",
      lambda: Abs(1 + I, evaluate=False).evalf(), mp.sqrt(2), 15, disabled=True)
check("absolute value: 3 + 4*I with evaluation off",
      lambda: Abs(3 + 4*I, evaluate=False).evalf(), 5, 15, disabled=True)

check("complex log: 1 + I with evaluation off",
      lambda: log(1 + I, evaluate=False).evalf(),
      mp.log(2)/2 + mp.j*mp.pi/4, 15, disabled=True)
check("complex log: -1 + I with evaluation off",
      lambda: log(-1 + I, evaluate=False).evalf(),
      mp.log(2)/2 + 3*mp.j*mp.pi/4, 15, disabled=True)

check("complex infinity: two zoo with evaluation off",
      lambda: Mul(zoo, zoo, evaluate=False).evalf(), zoo, disabled=True)
check("complex infinity: three zoo with evaluation off",
      lambda: Mul(zoo, zoo, zoo, evaluate=False).evalf(), zoo, disabled=True)
check("complex infinity: 2 times zoo with evaluation off",
      lambda: Mul(2, zoo, evaluate=False).evalf(), zoo, disabled=True)
check("complex infinity: two zoo with default evaluation",
      lambda: Mul(zoo, zoo, evaluate=False).evalf(), zoo)

for group, infinity, opposite in (("positive infinity", oo, -oo),
                                  ("negative infinity", -oo, oo)):
    check(f"{group}: factor -1",
          lambda: Mul(-1, infinity, evaluate=False).evalf(), opposite)
    check(f"{group}: trailing factor -2",
          lambda: Mul(infinity, -2, evaluate=False).evalf(), opposite)
    check(f"{group}: factors -2 and 3",
          lambda: Mul(-2, 3, infinity, evaluate=False).evalf(), opposite)
    check(f"{group}: factor 2",
          lambda: Mul(2, infinity, evaluate=False).evalf(), infinity)
    check(f"{group}: two negative factors",
          lambda: Mul(-2, -3, infinity, evaluate=False).evalf(), infinity)

log2_base3 = mp.log(2)/mp.log(3)
check("log with base: 2 base 3 with evaluation off",
      lambda: log(2, 3, evaluate=False).evalf(20), log2_base3, 20, disabled=True)
check("log with base: 8 base 2 with evaluation off",
      lambda: log(8, 2, evaluate=False).evalf(20), 3, 20, disabled=True)
check("log with base: natural log of 2 with evaluation off",
      lambda: log(2, evaluate=False).evalf(20), mp.log(2), 20, disabled=True)
check("log with base: 2 base 3 with default evaluation",
      lambda: log(2, 3, evaluate=False).evalf(20), log2_base3, 20)

# Construct the products before disabling automatic evaluation.
n = symbols("n", integer=True)
product = Product(n, (n, 1, 4))
shifted = Product(n, (n, 2, 5))
check("integer bounds: 1 through 4 with evaluation off",
      product.evalf, 1*2*3*4, 15, disabled=True)
check("integer bounds: 2 through 5 with evaluation off",
      shifted.evalf, 2*3*4*5, 15, disabled=True)
check("integer bounds: 1 through 4 with default evaluation",
      product.evalf, 1*2*3*4, 15)

raise SystemExit(int(failed))
