import signal

from sympy import diophantine, symbols


def on_timeout(signum, frame):
    raise TimeoutError("exceeded 5 seconds")


def check(name, compute, expected):
    signal.alarm(5)
    try:
        actual = compute()
        if actual == expected:
            print(f"OK [{name}]")
            return True
        detail = f"wrong-result: gave {actual}, expected {expected}"
    except TimeoutError as exc:
        detail = f"timeout: {exc}"
    except Exception as exc:
        detail = f"exception: {type(exc).__name__}: {exc}"
    finally:
        signal.alarm(0)
    print(f"BUG [{name}] {' '.join(detail.split())[:500]}")
    return False


def solutions(name, expr, expected, permute=True):
    return check(name, lambda: sorted(diophantine(expr, permute=permute)), expected)


signal.signal(signal.SIGALRM, on_timeout)
x, y = symbols("x y", integer=True)
squares = x**2 + y**2
reported = squares + x
roots = [(-1, 0), (0, 0)]

results = [
    solutions("linear x with permute=True", reported, roots),
    check("substitute (1, 0)", lambda: reported.subs({x: 1, y: 0}), 2),
    solutions("linear x with permute=False", reported, roots, permute=False),
    solutions("linear y only", squares + y, [(0, -1), (0, 0)]),
    solutions("negative linear x", squares - x, [(0, 0), (1, 0)]),
    # x*(x + 1) is even and nonnegative, so y**2 must equal 1.
    solutions("linear x with nonzero y", reported - 1,
              [(-1, -1), (-1, 1), (0, -1), (0, 1)]),
    # (2*y + x)**2 = -x*(3*x + 4) forces x to be -1 or 0.
    solutions("linear x with cross term", reported + x*y,
              [(-1, 0), (-1, 1), (0, 0)]),
    solutions("both linear terms", reported + y,
              [(-1, -1), (-1, 0), (0, -1), (0, 0)]),
    solutions("no linear terms", squares - 1,
              [(-1, 0), (0, -1), (0, 1), (1, 0)]),
]
raise SystemExit(0 if all(results) else 1)
