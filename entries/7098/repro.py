"""SymPy #7098. Hash seeds take effect only at interpreter startup."""

import os
import subprocess
import sys


# With x = sin(t)**2, the differential is 2 dt and x = 1/2 at t = pi/4.
WORKER = """
import sys
from sympy import Integral, S, Symbol, integrate, pi, sqrt

x = Symbol('x')
f = 1/sqrt(x) * 1/sqrt(1-x)
case = sys.argv[1]
if case == 'evaluated':
    value = integrate(f, (x, 0, 1))
    if value.has(Integral):
        print(f'gave {value}, expected an evaluated result')
else:
    expr, a, b, expected = {
        'full': (f, 0, 1, pi),
        'reversed': (f, 1, 0, -pi),
        'lower': (f, 0, S.Half, pi/2),
        'upper': (f, S.Half, 1, pi/2),
        'left': (1/sqrt(x), 0, 1, 2),
        'right': (1/sqrt(1-x), 0, 1, 2),
    }[case]
    value = integrate(expr, (x, a, b))
    if value != expected:
        print(f'gave {value}, expected {expected}')
"""


def check(name, case, seed=2):
    try:
        result = subprocess.run(
            [sys.executable, "-P", "-c", WORKER, case],
            env=dict(os.environ, PYTHONHASHSEED=str(seed)),
            capture_output=True, text=True, timeout=7,
        )
    except subprocess.TimeoutExpired:
        kind, detail = "timeout", "exceeded 7 seconds"
    except Exception as exc:
        kind, detail = "exception", f"{type(exc).__name__}: {exc}"
    else:
        if result.returncode:
            kind = "exception"
            error = result.stderr.strip()
            detail = error.splitlines()[-1] if error else f"exit {result.returncode}"
        elif result.stdout.strip():
            kind, detail = "wrong-result", result.stdout
        else:
            print(f"OK [{name}]")
            return True
    detail = " ".join(detail.split())
    print(f"BUG [{name}] {kind}: {detail[:500]}")
    return False


results = [
    check("beta integral: full interval with hash seed 2", "full"),
    check("beta integral: control, full interval with hash seed 0", "full", 0),
    check("beta integral: evaluates without a residual Integral", "evaluated"),
    check("beta integral: reversed limits", "reversed"),
    check("beta integral: lower half", "lower"),
    check("beta integral: upper half", "upper"),
    check("beta integral: control, singularity at zero only", "left"),
    check("beta integral: control, singularity at one only", "right"),
]
sys.exit(0 if all(results) else 1)
