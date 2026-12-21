"""Check reconstruction in the usual srepr test namespace."""
import signal

import sympy as sp
from sympy.series.fourier import FourierSeries


public = {}
exec("from sympy import *", public)
failed = False


def expire(signum, frame):
    raise TimeoutError("exceeded 3 seconds")


signal.signal(signal.SIGALRM, expire)


def check(name, compute, expected):
    global failed
    signal.alarm(3)
    try:
        actual = compute()
        if actual == expected:
            print(f"OK [{name}]")
            return
        kind = "wrong-result"
        detail = f"gave {actual!r}, expected {expected!r}"
    except TimeoutError as exc:
        kind, detail = "timeout", str(exc)
    except Exception as exc:
        kind, detail = "exception", f"{type(exc).__name__}: {exc}"
    finally:
        signal.alarm(0)
    failed = True
    detail = " ".join(detail.splitlines())
    if len(detail) > 500:
        detail = detail[:497] + "..."
    print(f"BUG [{name}] {kind}: {detail}")


def evaluate(expr):
    return eval(sp.srepr(expr), public)


b = sp.AccumBounds(-1, 1)
check("AccumBounds: srepr constructor in public namespace",
      lambda: public.get(sp.srepr(b).partition("(")[0]), sp.AccumBounds)
check("AccumBounds: eval of srepr", lambda: evaluate(b), b)
check("AccumBounds: S of srepr", lambda: sp.S(sp.srepr(b)), b)
check("AccumBounds: srepr after parsing with S",
      lambda: sp.srepr(sp.S(sp.srepr(b))), sp.srepr(b))
check("AccumBounds: S of str", lambda: sp.S(str(b)), b)
check("AccumBounds: eval with explicit class binding",
      lambda: eval(sp.srepr(b), dict(public, AccumulationBounds=sp.AccumBounds)), b)

x = sp.Symbol("x")
unbounded = sp.AccumBounds(sp.Symbol("a", real=True), sp.oo)
nested = sp.Tuple(x, b)
check("AccumBounds: eval with symbolic and infinite endpoints",
      lambda: evaluate(unbounded), unbounded)
check("AccumBounds: S of srepr inside a tuple",
      lambda: sp.S(sp.srepr(nested)), nested)
check("AccumBounds: eval with coincident endpoints",
      lambda: evaluate(sp.AccumBounds(1, 1)), sp.Integer(1))
check("AccumBounds: eval of a comparable Interval",
      lambda: evaluate(sp.Interval(-1, 1)), sp.Interval(-1, 1))


def oscillatory_limit():
    # For any fixed t, x = 1/(2*pi*n + t) tends to 0+ with sin(1/x) = sin(t).
    return sp.limit(sp.sin(1/x), x, 0)


check("limit: accumulation bounds of sine", oscillatory_limit, b)
check("limit: eval of srepr", lambda: evaluate(oscillatory_limit()), b)
check("limit: S of srepr", lambda: sp.S(sp.srepr(oscillatory_limit())), b)

piecewise = sp.Piecewise((10, sp.Eq(x, 0)), (12, True))
check("Piecewise: eval of srepr", lambda: evaluate(piecewise), piecewise)
check("Piecewise: S of srepr", lambda: sp.S(sp.srepr(piecewise)), piecewise)

# Supply the sine series of x on (-pi, pi) to avoid nested Piecewise terms.
n = sp.Symbol("n", integer=True, positive=True)
cos_terms = sp.SeqFormula(0, (n, 1, sp.oo))
sin_terms = sp.SeqFormula(2*(-1)**(n + 1)*sp.sin(n*x)/n, (n, 1, sp.oo))
series = FourierSeries(x, (x, -sp.pi, sp.pi), (0, cos_terms, sin_terms))
check("FourierSeries: eval of srepr", lambda: evaluate(series), series)
check("FourierSeries: eval with explicit class binding",
      lambda: eval(sp.srepr(series), dict(public, FourierSeries=FourierSeries)), series)

raise SystemExit(int(failed))
