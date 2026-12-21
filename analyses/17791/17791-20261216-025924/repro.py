"""Check definite integrals of |sin(x)| around the two reported bounds."""

import signal

from sympy import Abs, Symbol, cos, integrate, pi, simplify, sin

x = Symbol("x")
g = Abs(sin(x))

# Each complete period of length pi contributes 2.
cases = [
    ("example 1: from 0 to 4", 0, 4, 3 + cos(4)),
    ("example 1: control, from pi to 4", pi, 4, 1 + cos(4)),
    ("example 2: from 0 to 4 + 2*pi", 0, 4 + 2*pi, 7 + cos(4)),
    ("example 2: added interval from 4 to 4 + 2*pi", 4, 4 + 2*pi, 4),
    ("example 2: extend 4 by just pi", 0, 4 + pi, 5 + cos(4)),
    ("example 2: control, stop at 2*pi", 0, 2*pi, 4),
    ("example 2: half a period past 2*pi", 0, 5*pi/2, 5),
]


def timeout(signum, frame):
    raise TimeoutError("exceeded 7 seconds")


signal.signal(signal.SIGALRM, timeout)
failed = False
for name, lower, upper, expected in cases:
    signal.alarm(7)
    try:
        actual = integrate(g, (x, lower, upper))
        if simplify(actual - expected) == 0:
            print(f"OK [{name}]")
            continue
        kind = "wrong-result"
        detail = f"gave {actual}, expected {expected}"
    except TimeoutError as exc:
        kind, detail = "timeout", str(exc)
    except Exception as exc:
        kind, detail = "exception", f"{type(exc).__name__}: {exc}"
    finally:
        signal.alarm(0)
    failed = True
    print(f"BUG [{name}] {kind}: {' '.join(detail.split())[:500]}")

raise SystemExit(int(failed))
