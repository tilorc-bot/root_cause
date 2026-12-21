import signal

from sympy import diophantine, symbols


def timed_out(signum, frame):
    raise TimeoutError


def check(name, compute, expected):
    try:
        signal.alarm(4)
        actual = compute()
        if actual == expected:
            print(f"OK [{name}]")
            return True
        kind = "wrong-result"
        detail = f"gave {actual}, expected {expected}"
    except TimeoutError:
        kind, detail = "timeout", "exceeded 4 seconds"
    except Exception as exc:
        kind, detail = "exception", f"{type(exc).__name__}: {exc}"
    finally:
        signal.alarm(0)
    print(f"BUG [{name}] {kind}: {' '.join(detail.split())[:500]}")
    return False


signal.signal(signal.SIGALRM, timed_out)
x, y = symbols("x y", integer=True)
f = x**2 + x + y**2

# Consecutive integers have nonnegative product, zero only if one is 0.
roots = [(-1, 0), (0, 0)]
results = [
    check("reported equation: permute=True",
          lambda: sorted(diophantine(f, permute=True)), roots),
    check("reported equation: value at (1, 0)",
          lambda: f.subs({x: 1, y: 0}), 2),
    check("reported equation: permute=False",
          lambda: sorted(diophantine(f, permute=False)), roots),
    check("linear term in y only",
          lambda: sorted(diophantine(x**2 + y**2 + y, permute=True)),
          [(0, -1), (0, 0)]),
    check("linear term in both variables",
          lambda: sorted(diophantine(f + y, permute=True)),
          [(-1, -1), (-1, 0), (0, -1), (0, 0)]),
    check("no linear terms on the unit circle",
          lambda: sorted(diophantine(x**2 + y**2 - 1, permute=True)),
          [(-1, 0), (0, -1), (0, 1), (1, 0)]),
    # x*(x+1) is even, so for a sum of 1 we need y**2 = 1.
    check("both signs of y valid with a linear term in x",
          lambda: sorted(diophantine(f - 1, permute=True)),
          [(-1, -1), (-1, 1), (0, -1), (0, 1)]),
    # 4*(f + x*y) = (2*y + x)**2 + x*(3*x + 4), forcing x = -1 or 0.
    check("linear term in x with a mixed quadratic term",
          lambda: sorted(diophantine(f + x*y, permute=True)),
          [(-1, 0), (-1, 1), (0, 0)]),
]
raise SystemExit(0 if all(results) else 1)
