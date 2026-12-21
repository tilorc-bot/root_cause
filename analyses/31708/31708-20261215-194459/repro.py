"""Check reconstruction in the default namespace used by SymPy's repr tests."""

import signal

import sympy as sp
from sympy.series.fourier import FourierSeries


# Keep the eval environment independent of the imports used to make examples.
env = {}
exec("from sympy import *", env)
failed = False


def deadline(signum, frame):
    raise TimeoutError("exceeded 3 seconds")


signal.signal(signal.SIGALRM, deadline)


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
    print(f"BUG [{name}] {kind}: {' '.join(detail.splitlines())[:500]}")


def eval_repr(expr):
    return eval(sp.srepr(expr), env)


def parse_repr(expr):
    return sp.S(sp.srepr(expr))


b = sp.AccumBounds(-1, 1)
x = sp.Symbol("x")

# Check the printed name without requiring a particular spelling of the alias.
check("srepr constructor in star imports",
      lambda: env.get(sp.srepr(b).partition("(")[0]), sp.AccumBounds)
check("eval of AccumBounds srepr", lambda: eval_repr(b), b)
check("S of AccumBounds srepr", lambda: parse_repr(b), b)
check("srepr after parsing AccumBounds srepr",
      lambda: sp.srepr(parse_repr(b)), sp.srepr(b))
check("str of AccumBounds", lambda: str(b), "AccumBounds(-1, 1)")
check("S of AccumBounds str", lambda: sp.S(str(b)), b)
check("eval with explicit class binding",
      lambda: eval(sp.srepr(b), dict(env, AccumulationBounds=sp.AccumBounds)), b)


def oscillating_limit():
    return sp.limit(sp.sin(1/x), x, 0)


# As x approaches zero from the right, 1/x traverses every later sine period.
check("oscillating limit", oscillating_limit, b)
check("eval of limit srepr", lambda: eval_repr(oscillating_limit()), b)

for label, expr in [
    ("unbounded with rational endpoint", sp.AccumBounds(-sp.oo, sp.S.Half)),
    ("bounds in a tuple", sp.Tuple(x, b)),
    ("coincident endpoints", sp.AccumBounds(1, 1)),
    ("ordinary interval", sp.Interval(-1, 1)),
]:
    check(f"eval of srepr for {label}", lambda e=expr: eval_repr(e), expr)
    check(f"S of srepr for {label}", lambda e=expr: parse_repr(e), expr)

# Separate comparisons mentioned in the report. Use the zero series to
# exercise FourierSeries without introducing a Piecewise in its coefficients.
p = sp.Piecewise((10, sp.Eq(x, 0)), (12, True))
check("eval of Piecewise srepr", lambda: eval_repr(p), p)
check("S of Piecewise srepr", lambda: parse_repr(p), p)
n = sp.Symbol("n")
zeros = sp.SeqFormula(0, (n, 1, sp.oo))
series = FourierSeries(0, (x, -sp.pi, sp.pi), (0, zeros, zeros))
check("eval of FourierSeries srepr", lambda: eval_repr(series), series)

raise SystemExit(int(failed))
