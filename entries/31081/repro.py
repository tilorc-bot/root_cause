"""Seed sensitivity of integer factorization and the Kerr component in #31081."""

import signal
from importlib import import_module
from time import monotonic

from sympy import (Poly, Rational, ZZ, cos, factor, factor_list, nextprime,
                   pi, simplify, sin, symbols)
from sympy.core.random import rng
from sympy.polys import factortools as ft, polytools
from sympy.polys.polyerrors import ExtraneousFactors


class Deadline(BaseException):
    pass


def expired(*_):
    raise Deadline


signal.signal(signal.SIGALRM, expired)
finish = monotonic() + 54
failed = False


def check(name, seconds, compute, expected):
    global failed
    limit = min(seconds, finish - monotonic())
    try:
        if limit <= 0:
            raise Deadline
        signal.setitimer(signal.ITIMER_REAL, limit)
        value = compute()
        if value == expected:
            print(f"OK [{name}]", flush=True)
            return
        detail = f"wrong-result: gave {str(value)[:220]}, expected {str(expected)[:220]}"
    except Deadline:
        if limit < seconds:
            detail = "timeout: reached the script's 54 s limit"
        else:
            detail = f"timeout: exceeded {seconds:g} s"
    except Exception as exc:
        detail = f"exception: {type(exc).__name__}: {exc}"
    finally:
        signal.setitimer(signal.ITIMER_REAL, 0)
    failed = True
    print(f"BUG [{name}] {' '.join(detail.split())[:500]}", flush=True)


# The content in x2 is 1 and the degree in x2 is 1, for both p and p+1.
x0, x1, x2, x3, x4 = X = symbols('x0:5')
p = (9*x0**8 - 6*x0**7*x2 - 15*x0**6*x1**2*x4**2 + 24*x0**6*x1**2
     + 10*x0**5*x1**2*x2*x4**2 - 10*x0**5*x1**2*x2 + 7*x0**4*x1**4*x3**4
     - 4*x0**4*x1**4*x4**4 - 7*x0**4*x1**4*x4**2 + 11*x0**4*x1**4
     - 2*x0**3*x1**4*x2*x3**4 + 5*x0**2*x1**6*x3**4*x4**2 + 2*x0**2*x1**6*x3**4
     - 2*x0**2*x1**6*x4**6 + 2*x0**2*x1**6*x4**4 + 2*x0**2*x1**6*x4**2
     - 2*x0**2*x1**6 + 2*x0*x1**6*x2*x3**6 + 5*x1**8*x3**4*x4**2
     - 5*x1**8*x3**4 - 2*x1**8*x4**6 + 6*x1**8*x4**4 - 6*x1**8*x4**2
     + 2*x1**8)
f = Poly(p, *X).rep.to_list()

# Every seed gets the same budget. Normal calls take a few milliseconds.
for seed in range(22):
    check(f"wang seed {seed}", 1, lambda: ft.dmp_zz_wang(f, 4, ZZ, seed=seed), [f])

for seed in (5, 6, 7):
    rng.seed(seed)
    check(f"factor seed {seed}", 1, lambda: factor(p), p)
    rng.seed(seed)
    check(f"factor_list seed {seed}", 1, lambda: factor_list(p), (1, [(p, 1)]))
    rng.seed(seed)
    check(f"factor_list p+1 seed {seed}", 1, lambda: factor_list(p + 1),
          (1, [(p + 1, 1)]))


# These are the six nonzero Christoffel symbols needed from the issue's
# metric. Keep their original trig forms to reproduce the input to simplify.
r, th = symbols("r theta")
M, a = symbols("M a", positive=True)
s, c = sin(th), cos(th)
s2, c2 = sin(2*th), cos(2*th)
delta = r**2 - 2*M*r + a**2
sigma = r**2 + a**2*c**2
den = a**2*c2 + a**2 + 2*r**2
b = a**4*c**2 + a**2*r**2*c**2 - a**2*r**2 - r**4
g010 = M*(-b)/(sigma**2*delta)
g020 = -4*M*a**2*r*s2/den**2
g112 = -a**2*s2/den
g212 = r/sigma
g023 = 2*M*a**3*r*s**3*c/(-a**2*s**2 + a**2 + r**2)**2
g310 = 2*M*a*(-a**2*c2 - a**2 + 2*r**2)/(delta*den**2)
R = -g010.diff(th) + g010*g112 + g020*g212 - g020*g010 - g023*g310


def seven_variables():
    # Primitive numerator encountered in trigsimp on this master. The
    # four trig functions are independent generators during factorization.
    e = -a**4*s**2 + a**4 - a**2*r**2*s**2 - r**4
    n = ((a**2 + r**2)*den**5*s2
         - 64*M*a**2*r*(a**2*c**2 - r**2)*sigma**3*s**3*c
         + 32*M*r*sigma**3*e*s2 + 32*r**2*sigma**4*delta*s2
         - 32*sigma**4*(4*e + b)*s*c)
    return Poly(n, r, a, M, c2, c, s2, s, domain=ZZ).rep.to_list()


def lift_at_reported_point(f):
    # The numerator is primitive and linear in M. The image factor r**2+1
    # at the point from the last comment cannot lift to a genuine factor.
    A = list(map(ZZ, (-1, -2, -2, 1, -1, -1)))
    ct, T = ft.dmp_zz_factor(ft.dmp_LC(f, ZZ), 5, ZZ)
    cs, image, E = ft.dmp_zz_wang_test_points(f, T, ct, A, 6, ZZ)
    _, H = ft.dup_zz_factor_sqf(image, ZZ)
    prime = ZZ(nextprime(ft.dmp_zz_mignotte_bound(f, 6, ZZ)))
    f, H, LC = ft.dmp_zz_wang_lead_coeffs(f, T, cs, E, H, A, 6, ZZ)
    try:
        ft.dmp_zz_wang_hensel_lifting(f, H, LC, A, prime, 6, ZZ)
    except ExtraneousFactors:
        return "ExtraneousFactors"
    return "accepted the split"


seven = seven_variables()
for seed in (2, 3):
    check(f"Kerr seven-variable wang seed {seed}", 1,
          lambda: ft.dmp_zz_wang(seven, 6, ZZ, seed=seed), [seven])

rng.seed(2)
check("Kerr seven-variable lift", 2, lambda: lift_at_reported_point(seven),
      "ExtraneousFactors")


def kerr_value():
    # Exact substitution into R before simplification gives -299/4374.
    return simplify(R).subs({M: 1, a: 2, r: 4, th: pi/4})


# Share expensive deterministic cancellations across runs to fit the time
# budget. Never cache factorization calls or skip any random draws.
sm = import_module("sympy.simplify.simplify")
cancel = polytools.cancel
memo = {}


def shared_cancel(*args, **kwargs):
    key = args, tuple(kwargs.items())
    if key not in memo:
        state = rng.getstate()
        value = cancel(*args, **kwargs)
        if rng.getstate() != state:
            return value
        memo[key] = value
    return memo[key]


sm.cancel = polytools.cancel = shared_cancel
try:
    # Only the first run pays the full cost of cancellation.
    for seed in (2, 1, 0, 3, 4):
        rng.seed(seed)
        check(f"simplify Kerr seed {seed}", 28 if seed == 2 else 6,
              kerr_value, Rational(-299, 4374))
finally:
    sm.cancel = polytools.cancel = cancel

raise SystemExit(int(failed))
