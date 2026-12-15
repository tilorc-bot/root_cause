import signal
import sys

from sympy import Matrix, S, diag, exp, integrate, oo, pi, simplify, sqrt, symbols
from sympy.stats import MultivariateNormal, density, marginal_distribution


def timed_out(signum, frame):
    raise TimeoutError("exceeded 5 seconds")


def check(name, compute, expected):
    signal.alarm(5)
    try:
        actual = compute()
        if simplify(actual - expected) == 0:
            print(f"OK [{name}]")
            return True
        kind = "wrong-result"
        detail = f"gave {actual}, expected {expected}"
    except TimeoutError as exc:
        kind, detail = "timeout", str(exc)
    except Exception as exc:
        kind, detail = "exception", f"{type(exc).__name__}: {exc}"
    finally:
        signal.alarm(0)
    detail = " ".join(detail.splitlines())
    if len(detail) > 500:
        detail = detail[:497] + "..."
    print(f"BUG [{name}] {kind}: {detail}")
    return False


signal.signal(signal.SIGALRM, timed_out)
x, y, z = symbols("x y z", real=True)
X = MultivariateNormal("X", [0, 0, 0], diag(1, 1, 4))
peak = 1 / sqrt(2*pi)
third_peak = peak / 2

# Distinct means identify the selected coordinate even with equal variances.
Y = MultivariateNormal("Y", [-1, 2, 5], diag(1, 1, 1))
B = MultivariateNormal("B", [0, 0], diag(1, 4))
# The covariance of the last two coordinates has determinant 4*5 - 2**2 = 16.
W = MultivariateNormal("W", [0]*4, diag(1, 4, Matrix([[4, 2], [2, 5]])))

results = [
    check("3D third at zero", lambda: marginal_distribution(X, X[2])(0),
          third_peak),
    check("3D joint density integrated at z=0",
          lambda: integrate(density(X)(x, y, 0), (x, -oo, oo), (y, -oo, oo)),
          third_peak),
    check("3D third with distinct means",
          lambda: marginal_distribution(Y, Y[2])(z),
          peak * exp(-(z - 5)**2 / 2)),
    check("3D integer index 2 at one standard deviation",
          lambda: marginal_distribution(X, 2)(2), third_peak * exp(-S.Half)),
    check("3D first at zero", lambda: marginal_distribution(X, X[0])(0), peak),
    check("3D second at zero", lambda: marginal_distribution(X, X[1])(0), peak),
    check("2D second at zero", lambda: marginal_distribution(B, B[1])(0),
          third_peak),
    check("3D first and third at origin",
          lambda: marginal_distribution(X, X[0], X[2])(0, 0), peak * third_peak),
    check("4D correlated last pair at origin",
          lambda: marginal_distribution(W, W[2], W[3])(0, 0), 1 / (8*pi)),
]
sys.exit(0 if all(results) else 1)
