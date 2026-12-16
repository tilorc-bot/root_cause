"""Check for large seed-dependent slowdowns on the quartic in issue 20456."""
from random import Random
import signal

from sympy import Function, Poly, ZZ, classify_ode, factor, symbols
from sympy.core.random import seed
from sympy.polys.factortools import dmp_zz_wang


class Deadline(BaseException):
    pass


def expire(signum, frame):
    raise Deadline


def check(name, compute, expected, seconds=1):
    # The ordinary factor and Wang calls take milliseconds. Allow a much
    # larger margin than the variation between ordinary seeds.
    try:
        signal.alarm(seconds)
        try:
            result = compute()
        finally:
            signal.alarm(0)
    except Deadline:
        kind = "timeout"
        detail = f"exceeded {seconds} s"
    except Exception as exc:
        kind = "exception"
        detail = f"{type(exc).__name__}: {exc}"
    else:
        if result == expected:
            print(f"OK [{name}]", flush=True)
            return True
        kind = "wrong-result"
        detail = f"gave {result}, expected {expected}"
    print(f"BUG [{name}] {kind}: {' '.join(detail.split())[:500]}", flush=True)
    return False


def original_draws(n):
    # Replay the 2020 independent generator through Wang's list seed API.
    # Five points of six coordinates per radius, at radii 1, 3, 5, ...
    rng = Random(n)
    return [rng.randint(-r, r) for r in range(1, 41, 2) for _ in range(5 * 6)]


t, x = symbols("t x")
a = symbols("a:5")
p = sum(c * t**i * x**i for i, c in enumerate(a))
expr = p**-0.5
# The generator order reproduces the reported dense list. As a polynomial
# in a0, p is monic and linear, so its only irreducible factor is p itself.
g = Poly(p, t, x, *a, domain=ZZ).rep.to_list()


def wang(n):
    return dmp_zz_wang(g, 6, ZZ, seed=n)


# The quartic ODE was fact_17 in test_slow_examples_factorable in 2023.
# Its right side depends only on x, so it is separable.
y = Function("f")(x)
eq = y.diff(x) - p.subs(t, 1)**-0.5


def is_separable():
    return "separable" in classify_ode(eq, y)


if __name__ == "__main__":
    signal.signal(signal.SIGALRM, expire)
    ok = True
    for n in (1019, 1020, 1021, 2549):
        seed(n)
        prefix = "control, " if n in (1019, 1021) else ""
        ok &= check(f"factor: {prefix}seed {n}", lambda: factor(expr), expr)

    for n in (0, 3, 4, 5, 15, 16, 17, 20, 704, 1019, 1020, 1021, 2549):
        prefix = "" if n in (4, 16, 1020, 2549) else "control, "
        ok &= check(f"dmp_zz_wang: {prefix}seed {n}", lambda: wang(n), [g])

    for n in (4, 16):
        seed(n)
        draws = original_draws(n)
        ok &= check(f"dmp_zz_wang: 2020 draws for seed {n}", lambda: wang(draws), [g])

    seed(0)
    ok &= check("classify_ode: control, quartic ODE seed 0", is_separable, True, 6)
    seed(177)
    ok &= check("classify_ode: quartic ODE seed 177", is_separable, True, 6)
    raise SystemExit(0 if ok else 1)
