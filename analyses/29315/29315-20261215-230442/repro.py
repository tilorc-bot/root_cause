"""Compare solutions on a finite sample of the line x + y = 4."""
import signal

from sympy import (
    E, Eq, FiniteSet, I, ImageSet, Lambda, S, Set, Tuple, exp, log,
    nonlinsolve, pi, symbols,
)

x, y = symbols("x y")


def admits(solutions, point):
    """Interpret both ordinary and set-valued nonlinsolve tuples."""
    if not isinstance(solutions, FiniteSet):
        return bool(solutions.contains(point).rewrite(exp).simplify())

    values = dict(zip((x, y), point))
    for a, b in solutions:
        # An ImageSet's integer parameter can also occur in the other
        # coordinate. Keep the two coordinates tied to the same index.
        if isinstance(b, ImageSet) and a.free_symbols.intersection(b.lamda.variables):
            pair = Lambda(b.lamda.variables, Tuple(a, b.lamda.expr))
            match = ImageSet(pair, *b.base_sets).contains(point)
        else:
            match = S.true
            for coord, value in zip((a, b), point):
                coord = coord.subs(values)
                match &= coord.contains(value) if isinstance(coord, Set) else Eq(coord, value)
        if bool(match.rewrite(exp).simplify()):
            return True
    return False


def expired(signum, frame):
    raise TimeoutError


def check(name, equation, period, expected):
    signal.alarm(7)
    try:
        solutions = nonlinsolve([x + y - 4, equation], x, y)
        sample = (0, 1, 2, 3, 4, 1 + period, 2 + period)
        actual = FiniteSet(*(v for v in sample if admits(solutions, Tuple(4 - v, v))))
        if actual == expected:
            print(f"OK [{name}]")
            return True
        detail = (f"on sampled points (4 - y, y), admitted y in {actual}, "
                  f"expected {expected}. Returned {solutions}")
        kind = "wrong-result"
    except TimeoutError:
        kind, detail = "timeout", "exceeded 7 seconds"
    except Exception as exc:
        kind, detail = "exception", f"{type(exc).__name__}: {exc}"
    finally:
        signal.alarm(0)
    print(f"BUG [{name}] {kind}: {' '.join(detail.split())[:500]}")
    return False


signal.signal(signal.SIGALRM, expired)
p = 2*pi*I/log(2)
q = 2*pi*I/log(3)
r = 2*pi*I

# On the line, b**x + b**y = c gives t**2 - c*t + b**4 = 0
# for t = b**y. The roots are b and b**3, or just 4 for c=8, b=2.
checks = [
    check("reported base 2 sum", 2**x + 2**y - 10, p, FiniteSet(1, 3, 1 + p)),
    check("base 3 sum", 3**x + 3**y - 30, q, FiniteSet(1, 3, 1 + q)),
    check("base 2 double root", 2**x + 2**y - 8, p, FiniteSet(2, 2 + p)),
    check("natural exponential sum", exp(x) + exp(y) - E - exp(3), r, FiniteSet(1, 3, 1 + r)),
    check("polynomial with same real roots", x*y - 3, p, FiniteSet(1, 3)),
    # The product is identically 16 when x + y = 4.
    check("redundant product", 2**x * 2**y - 16, p, FiniteSet(0, 1, 2, 3, 4, 1 + p, 2 + p)),
    check("inconsistent product", 2**x * 2**y - 10, p, S.EmptySet),
]
raise SystemExit(0 if all(checks) else 1)
