"""SymPy issue 30319. Run each comparison independently, including controls."""

import os
import signal
import subprocess
import sys
import time
from functools import cache

from sympy import (
    Abs, Integral, Interval, Piecewise, Rational, S, Symbol, acsc, atan, cos,
    integrate, log, oo, pi, simplify, sin, sqrt, sympify,
)
from sympy.integrals.meijerint import meijerint_definite

x = Symbol("x")
t = Symbol("t", positive=True)
deadline = time.monotonic() + 54
failed = False


class CheckTimeout(BaseException):
    pass


def alarm(signum, frame):
    raise CheckTimeout()


signal.signal(signal.SIGALRM, alarm)


def check(name, compute, expected, seconds=8):
    global failed
    budget = min(seconds, deadline - time.monotonic())
    try:
        if budget <= 0:
            raise CheckTimeout()
        signal.setitimer(signal.ITIMER_REAL, budget)
        got = compute()
        if got == expected or (
            not isinstance(expected, (tuple, bool, str)) and simplify(got - expected) == 0
        ):
            print(f"OK [{name}]")
            return
        kind, detail = "wrong-result", f"gave {got}, expected {expected}"
    except (CheckTimeout, subprocess.TimeoutExpired):
        kind, detail = "timeout", f"exceeded {max(0, budget):g} seconds"
    except Exception as exc:
        kind, detail = "exception", f"{type(exc).__name__}: {exc}"
    finally:
        signal.setitimer(signal.ITIMER_REAL, 0)
    failed = True
    print(f"BUG [{name}] {kind}: {' '.join(detail.split())[:500]}")


# Each interval of length pi/n contributes 2/n.
for n in (1, 2, 3, 4):
    check(f"example 1: n={n} over n*pi",
          lambda: integrate(Abs(sin(n*x)), (x, 0, n*pi)), 2*n)
for k, label in enumerate(("one period", "two periods", "three periods"), 1):
    check(f"example 1: n=3 over {label}",
          lambda: integrate(Abs(sin(3*x)), (x, 0, k*pi/3)), Rational(2*k, 3))
check("example 1: n=3 over 3*pi manual",
      lambda: integrate(Abs(sin(3*x)), (x, 0, 3*pi), manual=True), 6)

# sin(4x)/sin(x) = 4*cos(x)*(1 - 2*sin(x)**2).
ratio = sin(4*x)/sin(x)
for b, label in ((pi/2, "pi over 2"), (pi/4, "pi over 4")):
    expected = 4*sin(b) - Rational(8, 3)*sin(b)**3
    check(f"example 2: meijerint_definite to {label}",
          lambda: meijerint_definite(ratio, x, 0, b), (expected, True))
check("example 2: meijerint_definite with sin(2x)",
      lambda: meijerint_definite(sin(2*x)/sin(x), x, 0, pi/2), (2, True))
check("example 2: integrate", lambda: integrate(ratio, (x, 0, pi/2)), Rational(4, 3))
check("example 2: integrate manual",
      lambda: integrate(ratio, (x, 0, pi/2), manual=True), Rational(4, 3))


# -atan(cos(x)/p) has derivative f off the roots of p and vanishes at
# both infinities. At a simple root r its jump is -pi*sign(cos(r)/p'(r)).
def integrand(p):
    return (p*sin(x) + p.diff(x)*cos(x))/(p**2 + cos(x)**2)


def whole_line(f):
    # With some hash seeds this call takes minutes. Set a reproducible
    # seed at interpreter startup and inherit the runner's SymPy path.
    code = f"""from sympy import Symbol, cos, sin, integrate, oo
x = Symbol('x')
print(integrate({f}, (x, -oo, oo)))
"""
    result = subprocess.run(
        [sys.executable, "-P", "-c", code], env=dict(os.environ, PYTHONHASHSEED="6"),
        capture_output=True, text=True, timeout=20,
    )
    if result.returncode:
        raise RuntimeError(result.stderr.strip().splitlines()[-1] if result.stderr
                           else f"child exited with status {result.returncode}")
    return sympify(result.stdout.strip())


cubic = integrand(x**3 - 4*x)
check("example 3: cubic over the real line", lambda: whole_line(cubic), -3*pi, 22)
check("example 3: linear polynomial over the real line",
      lambda: whole_line(integrand(x)), pi)


def manual_whole_line():
    # An unevaluated integral is allowed. Any explicit value must be correct.
    value = integrate(cubic, (x, -oo, oo), manual=True)
    return value.has(Integral) or simplify(value + 3*pi) == 0


check("example 3: manual leaves unevaluated or gives -3*pi",
      manual_whole_line, True)

# atan(tan(3*atan(x))) drops by pi at a. Integrate 3*atan(x) on the
# left and 3*atan(x) - pi on the right.
angle = atan((3*x - x**3)/(1 - 3*x**2))
a = 1/sqrt(3)
total = pi*a - 3*log(2)
left = pi*a/2 - Rational(3, 2)*log(Rational(4, 3))
check("example 4: across the jump",
      lambda: integrate(angle, (x, 0, sqrt(3))), total)
check("example 4: across the jump manual",
      lambda: integrate(angle, (x, 0, sqrt(3)), manual=True), total)
check("example 4: across the jump to 1",
      lambda: integrate(angle, (x, 0, 1)), pi*a - pi/4 - 3*log(2)/2)
check("example 4: left of jump", lambda: integrate(angle, (x, 0, a)), left)
check("example 4: right of jump", lambda: integrate(angle, (x, a, sqrt(3))), total - left)


@cache
def primitive(f, manual):
    return integrate(f, x, manual=True) if manual else integrate(f, x)


def slope(F, point):
    # Differentiate the restriction to the real ray x = sign*t, t > 0.
    sign = -1 if point < 0 else 1
    on_ray = F.subs(x, sign*t)
    return simplify(sign * on_ray.diff(t).subs(t, abs(point)))


for label, f in (
    ("reciprocal root", 1/(x*sqrt(x**2 - 2))),
    ("root over x", sqrt(x**2 - 1)/x),
    ("cos(acsc(x))", x**2*cos(acsc(x))),
):
    for manual in (False, True):
        for s in (-1, 1):
            point = s*Rational(333, 64)
            mode = "manual" if manual else "default"
            check(f"example 5: {label} {mode} at {s*333} over 64",
                  lambda: slope(primitive(f, manual), point), f.subs(x, point))


power_log = x**Rational(1, 4)*log(x)


def first_branch():
    F = primitive(power_log, False)
    if isinstance(F, Piecewise):
        guard = F.args[0].cond
        radial = guard.subs(Abs(x), t)
        if radial.free_symbols == {t}:
            if radial.as_set().intersect(Interval.open(0, oo)) == S.EmptySet:
                return f"unreachable condition {guard}"
    return "no unreachable first branch"


# Check the reported redundancy separately from mathematical correctness.
check("example 6: first branch reachability", first_branch, "no unreachable first branch")
for manual in (False, True):
    mode = "manual" if manual else "default"
    for point in (Rational(1, 16), 16, -Rational(1, 16), -16):
        location = str(point).replace("/", " over ")
        check(f"example 6: {mode} derivative at {location}",
              lambda: slope(primitive(power_log, manual), point), power_log.subs(x, point))
check("example 6: inferred variable derivative at -16",
      lambda: slope(integrate(power_log), -16), power_log.subs(x, -16))
check("example 6: inferred variable manual derivative at -16",
      lambda: slope(integrate(power_log, manual=True), -16), power_log.subs(x, -16))

sys.exit(int(failed))
