import signal

from sympy import DiracDelta, Rational, S, Sum, Symbol, integrate
from sympy.stats import Geometric, P, Uniform, density


def time_limit(signum, frame):
    raise TimeoutError


def check(name, compute, expected, seconds=3):
    signal.alarm(seconds)
    try:
        actual = compute()
        if actual == expected:
            print(f"OK [{name}]")
            return True
        detail = f"wrong-result: gave {actual}, expected {expected}"
    except TimeoutError:
        detail = f"timeout: exceeded {seconds} seconds"
    except Exception as exc:
        detail = f"exception: {type(exc).__name__}: {exc}"
    finally:
        signal.alarm(0)
    print(f"BUG [{name}] {' '.join(detail.split())[:500]}")
    return False


signal.signal(signal.SIGALRM, time_limit)
x, y = Symbol('x'), Symbol('y')
f = Sum(DiracDelta(x - y), (y, 1, 3))
bounds = (x, 0, 5)
U = Uniform('U', 0, 2)
G = Geometric('G', S.Half)

# Evaluate every check even when an earlier one fails.
results = [
    check("integral: unscaled sum", lambda: integrate(f, bounds), 3),
    check("integral: half the sum", lambda: integrate(f/2, bounds), Rational(3, 2)),
    check("integral: twice the sum", lambda: integrate(2*f, bounds), 6),
    check("integral: half the sum with only two masses inside",
          lambda: integrate(f/2, (x, 0, Rational(5, 2))), 1),
    check("integral: half inside the sum",
          lambda: integrate(Sum(DiracDelta(x - y)/2, (y, 1, 3)), bounds),
          Rational(3, 2)),
    check("integral: half the expanded sum",
          lambda: integrate(f.doit()/2, bounds), Rational(3, 2)),

    check("probability: U - G <= -1", lambda: P(U - G <= -1), Rational(3, 8), 7),
    check("probability: U - G > -1", lambda: P(U - G > -1), Rational(5, 8), 7),
    # At -3/2 only G = 2 and G = 3 contribute, each with uniform density 1/2.
    check("probability: density at minus three halves",
          lambda: density(U - G)(Rational(-3, 2)), Rational(3, 16), 7),
    check("probability: contribution from G = 1",
          lambda: density(G)(1)*P(U <= 0), 0),
    check("probability: contribution from G = 2",
          lambda: density(G)(2)*P(U <= 1), Rational(1, 8)),
    check("probability: contribution from G >= 3",
          lambda: P(G >= 3), Rational(1, 4)),
]
raise SystemExit(0 if all(results) else 1)
