"""Performance checks for #15743. Times are local test budgets in seconds."""
import signal
import time

import mpmath as mp
from sympy import (CRootOf, Eq, Function, I, checkodesol, collect, cos, exp,
                   nroots, pi, pretty, sin, sqrt, symbols)
from sympy.abc import x


class Deadline(BaseException):
    pass


def expired(*_):
    raise Deadline


signal.signal(signal.SIGALRM, expired)
failed = False


def check(name, compute, expected, seconds, *, digits=None, hard_limit=None):
    global failed
    limit = hard_limit or seconds
    signal.setitimer(signal.ITIMER_REAL, limit)
    try:
        start = time.monotonic()
        actual = compute()
        elapsed = time.monotonic() - start
        if digits is None:
            ok = actual == expected
        else:
            value = mp.mpc(*actual.as_real_imag())
            ok = abs(value - expected) < mp.mpf(10)**(2 - digits)
        if not ok:
            detail = f"wrong-result: gave {actual}, expected {expected}"
        elif elapsed > seconds:
            detail = f"timeout: took {elapsed:.2f} s, exceeded {seconds} s budget"
        else:
            print(f"OK [{name}]", flush=True)
            return
    except Deadline:
        detail = f"timeout: exceeded {limit} s"
    except Exception as exc:
        detail = f"exception: {type(exc).__name__}: {exc}"
    finally:
        signal.setitimer(signal.ITIMER_REAL, 0)
    failed = True
    print(f"BUG [{name}] {' '.join(detail.split())[:500]}", flush=True)


p = x**5 + 11*x - 2
roots = [CRootOf(p, i) for i in range(5)]
# Keep all 15 summands separate, as in the report.
terms = [(c*exp(r), i, j) for i, r in enumerate(roots)
         for j, c in enumerate((-2, r**5, 11*r))]
sol = sum(t for t, _, _ in terms)
mp.mp.dps = 120
# Order by real roots first, then by real and imaginary parts.
refs = sorted(mp.polyroots([1, 0, 0, 0, 11, -2]),
              key=lambda z: (mp.im(z) != 0, mp.re(z), mp.im(z)))

check("quintic sum: all 15 terms", sol.evalf, 0, 8, digits=15)
CRootOf.clear_cache()
# Starting cold, the first two omissions need the most work. The others
# reuse the same roots at ordinary precision.
for k, (term, i, j) in enumerate(terms):
    z = refs[i]
    omitted = (-2, z**5, 11*z)[j] * mp.exp(z)
    which = ("constant", "fifth power", "linear")[j]
    check(f"quintic sum: control, omit {which} term at root {i}",
          lambda: (sol - term).evalf(), -omitted,
          6 if k == 0 else 2 if k == 1 else 0.25, digits=15)


def collected():
    result = sol
    for r in roots:
        result = collect(result, exp(r))
    return result


CRootOf.clear_cache()
check("quintic sum: print collected expression",
      lambda: bool(str(collected())), True, 1)
check("quintic sum: pretty print collected expression",
      lambda: bool(pretty(collected())), True, 1)


def ode_residual():
    # The test linked in #15743 uses five independent exponentials.
    f = Function("f")(x)
    ode = f.diff(x, 5) + 11*f.diff(x) - 2*f
    rhs = sum(c*exp(x*r) for c, r in zip(symbols("C1:6"), roots))
    _, residual = checkodesol(ode, Eq(f, rhs), order=5, solve_for_func=False)
    # checkodesol documents that False can accompany an identically zero
    # residual. Check completion and the residual using p(r) = 0.
    return residual.expand().xreplace({r**5: 2 - 11*r for r in roots}).expand()


CRootOf.clear_cache()
check("ODE: checkodesol on five exponentials", ode_residual, 0, 9)

CRootOf.clear_cache()
check("quintic sum: control, real root polynomial alone",
      lambda: p.subs(x, roots[0]).evalf(), 0, 0.5, digits=15)
check("quintic sum: complex root polynomial alone",
      lambda: p.subs(x, roots[4]).evalf(), 0, 3, digits=15)

CRootOf.clear_cache()
# Allow the cold run to finish after the budget if possible, to time
# the two subsequent calls with the same cached 100 digits as in #15743.
check("quintic root: 100 digits from cold",
      lambda: roots[4].evalf(100), refs[4], 3, digits=100, hard_limit=14)
check("quintic root: control, repeat at 100 digits",
      lambda: roots[4].evalf(100), refs[4], 0.5, digits=100)
check("quintic root: control, extend to 101 digits",
      lambda: roots[4].evalf(101), refs[4], 1, digits=101)

q = x**4 + x**3 + x**2 + x + 1
a = CRootOf(q, 2)
b = -1 - sum(exp(2*k*I*pi/5) for k in (1, 2, 3))
# Index 2 has positive real and negative imaginary part. It is the
# missing fifth root of unity in 1 + zeta + zeta**2 + zeta**3.
CRootOf.clear_cache()
check("quartic sum: difference of equal roots",
      lambda: (a - b).evalf(), 0, 3, digits=15)
CRootOf.clear_cache()
check("quartic sum: control, add one",
      lambda: (a - b + 1).evalf(), 1, 1.5, digits=15)
check("quartic sum: control, positive square root cancellation",
      lambda: (CRootOf(x**2 - 2, 1) - sqrt(2)).evalf(), 0, 0.5, digits=15)
check("quartic sum: control, trigonometric cancellation",
      lambda: (sin(1)**2 + cos(1)**2 - 1).evalf(), 0, 0.5, digits=15)

CRootOf.clear_cache()
check("quartic root: 100 digits from cold",
      lambda: a.evalf(100), mp.exp(-2j*mp.pi/5), 2, digits=100)


def correct_roots():
    with mp.workdps(1020):
        values = [mp.mpc(*r.as_real_imag()) for r in nroots(q, 1000)]
        return len(values) == 4 and all(
            min(abs(v - mp.exp(2j*k*mp.pi/5)) for v in values) < mp.mpf("1e-998")
            for k in range(1, 5))


def isolates_root():
    box = CRootOf(q + 1, 2)._get_interval()
    z = mp.findroot(lambda t: t**4 + t**3 + t**2 + t + 2, 0.5 - 1j)
    return (float(box.ax) <= z.real <= float(box.bx) and
            float(box.ay) <= z.imag <= float(box.by))


check("quartic root: control, nroots at 1000 digits", correct_roots, True, 1)
check("quartic root: control, isolate with constant two", isolates_root, True, 1)
raise SystemExit(int(failed))
