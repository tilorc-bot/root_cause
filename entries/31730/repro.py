"""Checks for SymPy issue 31730."""

import signal

from sympy import (Matrix, checksol, exp, floor, log, sin, solve,
                   solve_linear_system, symbols)


def timed_out(signum, frame):
    raise TimeoutError


signal.signal(signal.SIGALRM, timed_out)
failed = False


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
    except TimeoutError:
        kind, detail = "timeout", "exceeded 3 seconds"
    except Exception as exc:
        kind, detail = "exception", f"{type(exc).__name__}: {exc}"
    finally:
        signal.alarm(0)
    failed = True
    detail = " ".join(detail.split())[:500].rstrip()
    print(f"BUG [{name}] {kind}: {detail}")


x, y = symbols("x y", real=True)
u = exp(x)
direct = [u - 2, u - 3]
doubled = [u - 2, exp(2*x) - 3]


def system(name, equations, expected):
    check(name, lambda: solve(equations, (x, y), dict=True), expected)


# Once u = 2, exp(n*x) must equal 2**n regardless of y.
system("direct contradiction alone", direct, [])
system("direct contradiction with y*exp(x)", direct + [y*u], [])
system("doubled exponent alone", doubled, [])
system("doubled exponent with y*exp(x)", doubled + [y*u], [])
system("tripled exponent with y*exp(x)", [u - 2, exp(3*x) - 7, y*u], [])
system("direct contradiction with shifted y", direct + [(y - 1)*u], [])

# exp(x) never vanishes, so y*exp(x) = 0 is equivalent to y = 0.
system("direct contradiction with y alone", direct + [y], [])
system("consistent doubled exponent", [u - 2, exp(2*x) - 4, y*u],
       [{x: log(2), y: 0}])

check("inconsistent logarithmic linear system",
      lambda: solve_linear_system(Matrix([[1, 0, log(2)], [1, 0, log(3)]]), x, y),
      None)

# Setting y to zero leaves each individual condition on x undecided.
check("checksol with y zero for exp(x) = 2", lambda: checksol(u - 2, {y: 0}), None)
check("checksol with y zero for exp(x) = 3", lambda: checksol(u - 3, {y: 0}), None)
check("checksol with y zero for product", lambda: checksol(y*u, {y: 0}), True)

a = symbols("a", positive=True)
p = exp(-a)/2
eqs = [floor(x) - floor(2*x), x - p, sin(x - p)]
# 0 < p < 1/2, so both floors are zero. checksol may be inconclusive
# (None) or prove the solution (True), but must not reject it.
check("valid floor system", lambda: solve(eqs, x, dict=True), [{x: p}])
check("checksol accepts or leaves floor solution undecided",
      lambda: checksol(eqs, {x: p}, numerical=False, force=False) in (None, True),
      True)

raise SystemExit(int(failed))
