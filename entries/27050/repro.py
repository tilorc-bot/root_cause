"""SymPy issue 27050. Compare both sides of zero for an even integrand."""

import signal
import time

import sympy as sp

deadline = time.monotonic() + 53


class CheckTimeout(BaseException):
    pass


def expire(signum, frame):
    raise CheckTimeout


signal.signal(signal.SIGALRM, expire)
failed = False


def check(name, compute, expected, seconds=10):
    global failed
    limit = min(seconds, deadline - time.monotonic())
    try:
        if limit <= 0:
            raise CheckTimeout
        signal.setitimer(signal.ITIMER_REAL, limit)
        result = compute()
        # Numerical comparison also accepts equivalent arctangent sums.
        # Do not let quadrature silently evaluate an unfinished symbolic answer.
        if result == expected or (
            not result.has(sp.Integral) and abs((result - expected).evalf(25)) < 1e-18
        ):
            print(f"OK [{name}]")
            return
        kind = "wrong-result"
        shown = str(result)
        if len(shown) > 120 and not result.has(sp.Integral):
            shown = str(result.evalf(18, chop=True))
        detail = f"gave {shown[:350]}, expected {expected}"
    except CheckTimeout:
        kind = "timeout"
        detail = f"exceeded {limit:.1f} s" if limit > 0 else "script time limit reached"
    except Exception as exc:
        kind = "exception"
        detail = f"{type(exc).__name__}: {exc}"
    finally:
        signal.setitimer(signal.ITIMER_REAL, 0)
    failed = True
    print(f"BUG [{name}] {kind}: {' '.join(detail.split())[:500]}")


x, u = sp.symbols("x u")
f = sp.sqrt(1 - x**2) / (1 + x**2)
g = (f.subs(x, sp.sin(u)) * sp.diff(sp.sin(u), u)).simplify()
p = sp.pi / 2
full = (u, -p, p)
left = (u, -p, 0)
right = (u, 0, p)

# Here cos(u) >= 0. With t = tan(u) the differential becomes
# (2/(1+2*t**2) - 1/(1+t**2)) dt. Each half gives half the total.
value = sp.pi * (sp.sqrt(2) - 1)
original = sp.Integral(f, (x, -1, 1))
transformed = sp.Integral(g, full)
squared = sp.cos(u)**2 / (1 + sp.sin(u)**2)
split = sp.Integral(squared, left) + sp.Integral(squared, right)

check("original integral: control, quadrature",
      lambda: original.evalf(25), value)
check("original integral: symbolic evaluation",
      lambda: original.doit(), value)
check("original integral: control, left half",
      lambda: sp.integrate(f, (x, -1, 0)), value / 2)
check("original integral: right half",
      lambda: sp.integrate(f, (x, 0, 1)), value / 2)

check("full interval: control, transformed integral by quadrature",
      lambda: transformed.evalf(25), value)

# The default method can take over a minute. These calls give symbolic
# comparisons within the budget, including the two options in the comments.
check("full interval: doit before simplify with heurisch=False",
      lambda: transformed.doit(heurisch=False), value)
check("full interval: manual=True followed by simplify",
      lambda: sp.integrate(g, full, manual=True).simplify(), value)
check("full interval: control, cosine squared with heurisch=False",
      lambda: sp.Integral(squared, full).doit(heurisch=False), value)
check("full interval: control, cosine squared split at zero",
      lambda: split.doit(heurisch=False), value)

check("half intervals: manual=True on the right",
      lambda: sp.integrate(g, right, manual=True), value / 2)
check("half intervals: control, twice the right with heurisch=False",
      lambda: 2 * sp.integrate(g, right, heurisch=False).evalf(25), value)
check("half intervals: left with heurisch=False",
      lambda: sp.integrate(g, left, heurisch=False), value / 2)

# Removing the denominator leaves cos(u)**2 on this interval.
numerator = sp.sqrt(sp.cos(u)**2) * sp.cos(u)
check("without denominator: full interval",
      lambda: sp.integrate(numerator, full), sp.pi / 2)
check("without denominator: left half",
      lambda: sp.integrate(numerator, left), sp.pi / 4)
check("without denominator: control, right half",
      lambda: sp.integrate(numerator, right), sp.pi / 4)

check("full interval: default integrate followed by simplify",
      lambda: sp.integrate(g, full).simplify(), value, seconds=42)

raise SystemExit(int(failed))
