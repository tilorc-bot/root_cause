"""Check principal roots when substituting a product in SymPy issue 31761."""

import signal

from sympy import I, sqrt, symbols


def timed_out(signum, frame):
    raise TimeoutError


def check(name, compute, expected):
    signal.alarm(4)
    try:
        actual = compute()
        if actual == expected:
            print(f"OK [{name}]")
            return True
        detail = f"wrong-result: gave {actual}, expected {expected}"
    except TimeoutError:
        detail = "timeout: exceeded 4 seconds"
    except Exception as exc:
        detail = f"exception: {type(exc).__name__}: {exc}"
    finally:
        signal.alarm(0)
    print(f"BUG [{name}] {' '.join(detail.split())[:500]}")
    return False


signal.signal(signal.SIGALRM, timed_out)
x, y, z, a = symbols("x y z a")
xy = x*y
expr = xy*sqrt(z**2)
inner = xy*sqrt((xy + z)**2)

results = [
    check("unrelated square root", lambda: expr.subs(xy, 1), sqrt(z**2)),
    check("negative z", lambda: expr.subs(xy, 1).subs(z, -2), 2),
    check("product inside and outside root",
          lambda: inner.subs(xy, 1), sqrt((1 + z)**2)),
    check("negative inner sum", lambda: inner.subs(xy, 1).subs(z, -2), 1),
    check("single power with symbolic exponent",
          lambda: (xy*z**(a/2)).subs(xy, 1), z**(a/2)),

    # Both (-I)**2 and (-1)**3 are -1, whose principal square root is I.
    check("negative imaginary z", lambda: expr.subs(xy, 1).subs(z, -I), I),
    check("square root of a cube",
          lambda: (xy*sqrt(z**3)).subs(xy, 1).subs(z, -1), I),
    check("square root of a symbolic power",
          lambda: (xy*sqrt(z**a)).subs(xy, 1), sqrt(z**a)),
    check("nonunit replacement", lambda: expr.subs(xy, 2), 2*sqrt(z**2)),

    check("negative z first", lambda: expr.subs(z, -2).subs(xy, 1), 2),
    check("single symbol replacement", lambda: expr.subs(x, 1), y*sqrt(z**2)),
    check("square root of a sum",
          lambda: (xy*sqrt(z**2 + 1)).subs(xy, 1), sqrt(z**2 + 1)),
]
raise SystemExit(0 if all(results) else 1)
