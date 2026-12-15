"""Numerical evaluation of unevaluated expressions from SymPy issue 30925."""

import signal
from contextlib import nullcontext

from mpmath import mp
from sympy import Abs, I, Mul, Product, log, oo, symbols, zoo
from sympy.core.parameters import evaluate


class CheckTimeout(BaseException):
    pass


def timeout(signum, frame):
    raise CheckTimeout


signal.signal(signal.SIGALRM, timeout)
failed = False


def check(name, compute, expected, *, off=False, tol=None):
    global failed
    signal.alarm(2)
    try:
        with evaluate(False) if off else nullcontext():
            result = compute()
        if tol is None:
            matches = result == expected
        else:
            # Compare numerical values without calling evalf a second time.
            parts = result.as_real_imag()
            matches = (all(x.is_Number for x in parts)
                       and abs(mp.mpc(*parts) - expected) <= tol)
        if matches:
            print(f"OK [{name}]")
            return
        kind, detail = "wrong-result", f"gave {result}, expected {expected}"
    except CheckTimeout:
        kind, detail = "timeout", "exceeded 2 seconds"
    except Exception as exc:
        kind, detail = "exception", f"{type(exc).__name__}: {exc}"
    finally:
        signal.alarm(0)
    failed = True
    detail = " ".join(detail.split())
    print(f"BUG [{name}] {kind}: {detail[:500]}")


mp.dps = 40
check("Abs(1 + I) with evaluation off",
      lambda: Abs(1 + I, evaluate=False).evalf(), mp.sqrt(2), off=True, tol=1e-15)
check("log(1 + I) with evaluation off",
      lambda: log(1 + I, evaluate=False).evalf(),
      mp.log(2)/2 + mp.j*mp.pi/4, off=True, tol=1e-15)

check("zoo times zoo with evaluation off",
      lambda: Mul(zoo, zoo, evaluate=False).evalf(), zoo, off=True)
check("three zoo factors with evaluation off",
      lambda: Mul(zoo, zoo, zoo, evaluate=False).evalf(), zoo, off=True)
check("zoo times 2 with evaluation off",
      lambda: Mul(zoo, 2, evaluate=False).evalf(), zoo, off=True)
check("zoo times zoo with default evaluation",
      lambda: Mul(zoo, zoo, evaluate=False).evalf(), zoo)

check("-1 times oo", lambda: Mul(-1, oo, evaluate=False).evalf(), -oo)
check("-1 times -oo", lambda: Mul(-1, -oo, evaluate=False).evalf(), oo)
check("oo times -3", lambda: Mul(oo, -3, evaluate=False).evalf(), -oo)
check("-2 times -oo", lambda: Mul(-2, -oo, evaluate=False).evalf(), oo)
check("2 times oo", lambda: Mul(2, oo, evaluate=False).evalf(), oo)
check("2 times -oo", lambda: Mul(2, -oo, evaluate=False).evalf(), -oo)
check("two negative finite factors times oo",
      lambda: Mul(-2, -3, oo, evaluate=False).evalf(), oo)

log_base_3 = mp.log(2)/mp.log(3)
check("log(2, 3) with evaluation off",
      lambda: log(2, 3, evaluate=False).evalf(20), log_base_3, off=True, tol=1e-20)
check("log(8, 2) with evaluation off",
      lambda: log(8, 2, evaluate=False).evalf(20), 3, off=True, tol=1e-20)
check("log(2) with evaluation off",
      lambda: log(2, evaluate=False).evalf(20), mp.log(2), off=True, tol=1e-20)
check("log(2, 3) with default evaluation",
      lambda: log(2, 3, evaluate=False).evalf(20), log_base_3, tol=1e-20)

# Construct products before changing the global evaluation setting.
n = symbols("n", integer=True)
p = Product(n, (n, 1, 4))
q = Product(n, (n, 2, 5))
check("product 1 to 4 with evaluation off", p.evalf, 1*2*3*4, off=True, tol=0)
check("product 2 to 5 with evaluation off", q.evalf, 2*3*4*5, off=True, tol=0)
check("product 1 to 4 with default evaluation", p.evalf, 1*2*3*4, tol=0)

raise SystemExit(int(failed))
