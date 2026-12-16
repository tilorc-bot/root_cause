"""Definite integrals on [0, 1] from SymPy issue 31365."""
import signal
from multiprocessing import get_context
from time import monotonic

deadline = monotonic() + 55

from sympy import Rational, Symbol, diff, integrate, pi, simplify, sqrt


def weight(x):
    return sqrt(x) * sqrt(1 - x)


def derivative_form(x):
    return x * (1 - x) * diff((1 - x)**2, x)**2 * weight(x)


x = Symbol("x", real=True)
p = Symbol("x", positive=True)
minimal = (x - 1)**2 * weight(x)
derivative = derivative_form(x)
combined = 4 * x * (1 - x)**3 * weight(x)

# After replacing (x - 1)**2 by (1 - x)**2, integrate x**a * (1-x)**b
# as B(a+1, b+1), using Gamma(1/2) = sqrt(pi) and Gamma(z+1) = z*Gamma(z).
base = 5*pi/128       # B(3/2, 7/2)
extra = 7*pi/256      # B(3/2, 9/2)
both = 7*pi/1024      # B(5/2, 9/2)
cases = []


def integral(name, expr, expected, var=x, **options):
    cases.append((name, lambda: integrate(expr, (var, 0, 1), **options), expected))


integral("minimal: default", minimal, base)
integral("minimal: positive x", (p - 1)**2 * weight(p), base, p)
integral("minimal: meijerg=True", minimal, base, meijerg=True)
integral("minimal: meijerg=False", minimal, base, meijerg=False)
integral("minimal: manual=True", minimal, base, manual=True)

cases.append(("squared derivative: simplify difference",
              lambda: simplify(derivative - combined), 0))
integral("squared derivative: default", derivative, 4*both)
integral("squared derivative: positive x", derivative_form(p), 4*both, p)
integral("squared derivative: combined powers", combined, 4*both)
integral("squared derivative: meijerg=True", derivative, 4*both, meijerg=True)
integral("squared derivative: meijerg=False", derivative, 4*both, meijerg=False)
integral("squared derivative: manual=True", derivative, 4*both, manual=True)

integral("extra factor (1-x): default", (1 - x) * minimal, extra)
integral("extra factor x*(1-x): default", x * (1 - x) * minimal, both)
integral("minimal: fourth power of x-1", (x - 1)**4 * weight(x), 21*pi/1024)
integral("minimal: scaled square (2*x-2)**2", (2*x - 2)**2 * weight(x), 4*base)
integral("minimal: reversed base (1-x)**2", (1 - x)**2 * weight(x), base)
integral("minimal: first power of x-1", (x - 1) * weight(x), -pi/16)
integral("minimal: omit sqrt(x)", (x - 1)**2 * sqrt(1 - x), Rational(2, 7))
integral("minimal: omit sqrt(1-x)", (x - 1)**2 * sqrt(x), Rational(16, 105))


def timeout(signum, frame):
    raise TimeoutError


def check(index):
    name, compute, expected = cases[index]
    seconds = min(16, deadline - monotonic())
    if seconds <= 0:
        return f"BUG [{name}] timeout: script time limit reached"
    signal.signal(signal.SIGALRM, timeout)
    signal.setitimer(signal.ITIMER_REAL, seconds)
    try:
        value = compute()
        if value == expected or simplify(value - expected) == 0:
            return f"OK [{name}]"
        kind = "wrong-result"
        detail = f"gave {value}, expected {expected}"
    except TimeoutError:
        kind, detail = "timeout", f"exceeded {seconds:.1f} seconds"
    except Exception as exc:
        kind, detail = "exception", f"{type(exc).__name__}: {exc}"
    finally:
        signal.setitimer(signal.ITIMER_REAL, 0)
    return f"BUG [{name}] {kind}: {' '.join(detail.split())[:500]}"


if __name__ == "__main__":
    # Share the constructed expressions and send only indices to the workers.
    with get_context("fork").Pool(2) as pool:
        results = pool.map(check, range(len(cases)), chunksize=1)
    print(*results, sep="\n")
    raise SystemExit(int(any(line.startswith("BUG") for line in results)))
