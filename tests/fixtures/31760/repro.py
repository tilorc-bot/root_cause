# Reproduction script for SymPy issue 31760: https://github.com/sympy/sympy/issues/31760
# provenance: model=gpt-6.3-astra reasoning_effort=high prompt_version=review-v1 date=2026-12-14
# Contract: one line per named check, "OK [name]" or "BUG [name] kind: detail",
# where kind says what sort of failure the check saw (wrong-result, exception, timeout).
# Exit 0 = every check passes, exit 1 = at least one BUG line, other = broken script.
# Output lines adapted by hand to this per-check format; the checks are unchanged.
# Labels a=<shift> print the shift as a decimal (a=0.5, not a=1/2): names may not contain '/'.
"""SymPy #31760. Evaluate across a pole in the argument of a primitive."""
import signal
from functools import lru_cache

from sympy import S, Si, atan, erf, erfc, exp, integrate, pi, sin, sqrt, symbols, tanh


def timeout(signum, frame):
    report()
    print("BUG [timeout] timeout: after 50 seconds")
    raise SystemExit(1)


signal.signal(signal.SIGALRM, timeout)
signal.alarm(50)
x, a = symbols("x a", real=True)
z = symbols("z")
lo, hi = -S.One, S.One
f = exp(-1/x**2)/x**2
results = []


def report():
    for label, problem in results:
        print(f"BUG [{label}] {problem}" if problem else f"OK [{label}]")


def check(label, calculate, expected):
    try:
        actual = calculate()
        difference = (actual - expected).rewrite(erf).expand()
        if difference != 0 and difference.simplify() != 0:
            results.append((label, f"wrong-result: gave {actual}, expected {expected}"))
            return
    except Exception as e:
        message = " ".join(str(e).splitlines())
        results.append((label, f"exception: {type(e).__name__}: {message}"))
        return
    results.append((label, None))


# On the positive side, u = 1/x gives the Gaussian tail from 1/t to
# infinity. Evenness of f makes its integral from 0 to t odd.
def from_zero(t):
    if t == 0:
        return S.Zero
    return (1 if t > 0 else -1) * sqrt(pi)*erfc(1/abs(t))/2


@lru_cache(None)
def shifted(parameter):
    return integrate(f.subs(x, x - parameter), (x, lo, hi))


def interval(primitive):
    return primitive._eval_interval(x, lo, hi)


total = 2*from_zero(hi)
check("Gaussian", lambda: integrate(f, (x, lo, hi)), total)
check("reversed", lambda: integrate(f, (x, hi, lo)), -total)
check("left half", lambda: integrate(f, (x, lo, 0)), total/2)
check("right half", lambda: integrate(f, (x, 0, hi)), total/2)
for shift in (S.Zero, S.Half, hi, lo, 2*hi, 2*lo):
    check(f"a={float(shift):g}", lambda: shifted(a).subs(a, shift),
          from_zero(hi-shift) - from_zero(lo-shift))
check("z=0", lambda: shifted(z).subs(z, 0), total)

# u = 1/x gives twice the sine integral from 1 to infinity.
check("sine integral", lambda: integrate(sin(1/x)/x, (x, lo, hi)), pi - 2*Si(1))
# The derivative integrates to twice the change from tanh(+oo) to tanh(1).
u = 1/(x-a)
check("tanh derivative", lambda: integrate(tanh(u).diff(x), (x, lo, hi)).subs(a, 0),
      2*tanh(1) - 2)

# For a primitive H(1/x), add H(-oo) - H(+oo) to the endpoint change.
# With a=1 only the limit from the left enters at the upper endpoint.
for func, centered, endpoint in (
    (atan, -pi/2, atan(S.Half) - pi/2),
    (tanh, 2*tanh(1) - 2, tanh(S.Half) - 1),
    (erfc, 2*erfc(1), erfc(S.Half)),
):
    check(f"{func.__name__} fixed", lambda: interval(func(1/x)), centered)
    check(f"{func.__name__} a=0", lambda: interval(func(u)).subs(a, 0), centered)
    check(f"{func.__name__} a=1", lambda: interval(func(u)).subs(a, 1), endpoint)

mixed = 2*erf(1) + 2*tanh(1) - 4
check("mixed fixed", lambda: interval(erf(1/x) + tanh(1/x)), mixed)
check("mixed a=0", lambda: interval(erf(u) + tanh(u)).subs(a, 0), mixed)
check("shifted argument", lambda: interval(erf((x+1)/x)), erf(2) - 2)
check("even pole", lambda: interval(erf(1/x**2)), S.Zero)
check("squared erf", lambda: interval(erf(1/x)**2), S.Zero)
for bound, expected in ((0, S.Zero), (-1, pi/2 - Si(1))):
    check(f"Si bound={bound}",
          lambda: Si(1/x)._eval_interval(x, S.Zero, a).subs(a, bound), expected)

signal.alarm(0)
report()
if any(problem for _, problem in results):
    raise SystemExit(1)
