"""Seed sensitivity of integer factorization and Kerr simplification."""

import signal
from reprlib import repr as short_repr

from sympy import (ZZ, Poly, cos, expand_trig, factor, factor_list, simplify,
                   sin, symbols, together)
from sympy.core.random import rng
from sympy.polys.factortools import dmp_zz_wang


class Deadline(BaseException):
    """Let a timeout escape even if a heuristic catches Exception."""


def expired(signum, frame):
    raise Deadline


signal.signal(signal.SIGALRM, expired)
failures = 0


def check(name, seconds, compute, expected):
    global failures
    signal.setitimer(signal.ITIMER_REAL, seconds)
    try:
        actual = compute()
        if actual == expected:
            print(f"OK [{name}]", flush=True)
            return
        detail = f"wrong-result: gave {short_repr(actual)}, expected {short_repr(expected)}"
    except Deadline:
        detail = f"timeout: exceeded {seconds:g} s"
    except Exception as exc:
        detail = f"exception: {type(exc).__name__}: {exc}"
    finally:
        signal.setitimer(signal.ITIMER_REAL, 0)
    failures += 1
    print(f"BUG [{name}] {' '.join(detail.split())[:500]}", flush=True)


x0, x1, x2, x3, x4 = symbols('x0:5')
p = (9*x0**8 - 6*x0**7*x2 - 15*x0**6*x1**2*x4**2 + 24*x0**6*x1**2
     + 10*x0**5*x1**2*x2*x4**2 - 10*x0**5*x1**2*x2 + 7*x0**4*x1**4*x3**4
     - 4*x0**4*x1**4*x4**4 - 7*x0**4*x1**4*x4**2 + 11*x0**4*x1**4
     - 2*x0**3*x1**4*x2*x3**4 + 5*x0**2*x1**6*x3**4*x4**2 + 2*x0**2*x1**6*x3**4
     - 2*x0**2*x1**6*x4**6 + 2*x0**2*x1**6*x4**4 + 2*x0**2*x1**6*x4**2
     - 2*x0**2*x1**6 + 2*x0*x1**6*x2*x3**6 + 5*x1**8*x3**4*x4**2
     - 5*x1**8*x3**4 - 2*x1**8*x4**6 + 6*x1**8*x4**4 - 6*x1**8*x4**2
     + 2*x1**8)
f = Poly(p, x0, x1, x2, x3, x4).rep.to_list()

# The content is 1 and the leading coefficient in x0 is the constant 9.
# At (x1,x2,x3,x4) = (1,1,1,2) modulo 7, the monic image h has degree 8.
# x^(7^8) = x mod h and gcd(h, x^(7^4) - x) = 1, so h is irreducible.
# Adding 7*x1**8 preserves this certificate. No factor can lose degree.
nearby = Poly(p + 7*x1**8, x0, x1, x2, x3, x4).rep.to_list()

# Include the next four draws beyond the reported range. Ordinary draws
# take milliseconds, leaving a wide margin even with a subsecond deadline.
wang_limit = 0.35
for seed in range(24):
    check(f"polynomial: dmp_zz_wang seed {seed}", wang_limit,
          lambda: dmp_zz_wang(f, 4, ZZ, seed=seed), [f])

for seed in (5, 7):
    check(f"polynomial: add 7*x1**8, dmp_zz_wang seed {seed}", wang_limit,
          lambda: dmp_zz_wang(nearby, 4, ZZ, seed=seed), [nearby])

for seed in (1, 5, 7):
    rng.seed(seed)
    check(f"polynomial: factor_list seed {seed}", 1,
          lambda: factor_list(p), (1, [(p, 1)]))
    rng.seed(seed)
    check(f"polynomial: factor seed {seed}", 1, lambda: factor(p), p)


# Freeze the nonzero Christoffel symbols used in R^t_{r t theta} as
# simplified by SymPy 1.14.0. Only the final simplify is under test.
r, theta = symbols("r theta")
M, a = symbols("M a", positive=True)
s, c = sin(theta), cos(theta)
sigma = r**2 + a**2*c**2
delta = r**2 - 2*M*r + a**2
d = a**2*cos(2*theta) + a**2 + 2*r**2

g010 = M*(-a**4*c**2 - a**2*r**2*c**2 + a**2*r**2 + r**4)/(sigma**2*delta)
g020 = -4*M*a**2*r*sin(2*theta)/d**2
g112 = -a**2*sin(2*theta)/d
g212 = r/sigma
g023 = 2*M*a**3*r*s**3*c/sigma**2
g310 = 2*M*a*(-a**2*cos(2*theta) - a**2 + 2*r**2)/(delta*d**2)
R = -g010.diff(theta) + g010*g112 + g020*g212 - g020*g010 - g023*g310

# Substitute d = 2*sigma and sin(2*theta) = 2*s*c in the contraction,
# use s**2 = 1-c**2 and collect over the common denominator.
expected_R = (M*a**2*s*c*(a**2*c**2 - 3*r**2)*(3*a**2 - 2*M*r + 3*r**2)
              / (sigma**3*delta))


def kerr_remainder():
    # Accept equivalent trig forms without calling simplify a second time.
    result = simplify(R)
    numerator = together(expand_trig(result) - expected_R).as_numer_denom()[0]
    u, v = symbols("u v")
    gens = u, v, a, r, M
    poly = Poly(numerator.xreplace({s: u, c: v}), *gens)
    return poly.rem(Poly(u**2 + v**2 - 1, *gens)).as_expr()


# Replay the RNG states at entry to dmp_zz_wang for p during simplify(R)
# on 1.14.0. The offsets count 32-bit outputs since seeding, measured by
# matching rng.getstate() against a separate Random(seed). This isolates
# these draws even when newer versions make different calls in simplify.
for seed, offsets in [(0, (1446,)), (1, (1168,)), (2, (1250, 1458))]:
    for call, offset in enumerate(offsets, 1):
        rng.seed(seed)
        for _ in range(offset):
            rng.getrandbits(32)
        check(f"Kerr component: 1.14 seed {seed}, call {call} on p", wang_limit,
              lambda: dmp_zz_wang(f, 4, ZZ), [f])

# Allow for cold caches on the first call. All deadlines together total 56.5 s.
for i, seed in enumerate((1, 2, 0, 3, 4)):
    rng.seed(seed)
    check(f"Kerr component: simplify seed {seed}", 12 if i == 0 else 7,
          kerr_remainder, 0)

raise SystemExit(int(failures != 0))
