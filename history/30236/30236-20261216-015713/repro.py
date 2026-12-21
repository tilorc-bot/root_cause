"""Compare the derivative of each antiderivative with its integrand."""
from functools import lru_cache
import signal
import time

from sympy import I, N, Rational, diff, integrate, simplify, sqrt, symbols


x, a = symbols('x a')
p = symbols('a', positive=True, real=True)
t = symbols('t', positive=True)
f = x**2 / sqrt(a**2 - x**2)
g = 1 / (x * sqrt(x**2 - p**2))


@lru_cache(None)
def derivative(expr, **options):
    return diff(integrate(expr, x, **options), x)


def timeout(signum, frame):
    raise TimeoutError('integration or comparison exceeded time limit')


signal.signal(signal.SIGALRM, timeout)
deadline = time.monotonic() + 50
failed = False


def check(name, expr, point, digits=None, **options):
    global failed
    try:
        remaining = deadline - time.monotonic()
        if remaining <= 0:
            raise TimeoutError('script time limit reached')
        signal.setitimer(signal.ITIMER_REAL, min(8, remaining))
        actual = derivative(expr, **options).subs(point)
        expected = expr.subs(point)
        if digits:
            # The original report rounds each term before subtraction.
            actual, expected = N(actual, digits), N(expected, digits)
        else:
            actual = simplify(actual)
        if simplify(expected - actual) == 0:
            print(f'OK [{name}]')
            return
        kind = 'wrong-result'
        detail = f"derivative gave {actual}, expected {expected}"
    except TimeoutError as exc:
        kind, detail = 'timeout', str(exc)
    except Exception as exc:
        kind, detail = 'exception', f'{type(exc).__name__}: {exc}'
    finally:
        signal.setitimer(signal.ITIMER_REAL, 0)
    failed = True
    print(f'BUG [{name}] {kind}: {" ".join(detail.split())[:500]}')


check('example 1: six digits at x=-3, a=2', f, {x: -3, a: 2}, digits=6)
check('example 1: exact derivative at x=-4, a=2', f, {x: -4, a: 2})
check('example 1: off the real axis at x=-3+I, a=2', f, {x: -3+I, a: 2}, digits=15)
check('example 1: control, x=3, a=2', f, {x: 3, a: 2})
check('example 1: real integrand at x=-1, a=-2', f, {x: -1, a: -2})
check('example 1: control, x=-1, a=2', f, {x: -1, a: 2})
check('example 1: control, set a=2 before integration', f.subs(a, 2), {x: -3}, digits=6)
check('example 1: control, assume a positive', f.subs(a, p), {x: -3, p: 2}, digits=6)

# For t > 0 these substitutions span both real intervals outside [-a, a].
check('example 2: x < -a for positive a', g, {x: -sqrt(p**2 + t**2)})
check('example 2: control, x > a for positive a', g, {x: sqrt(p**2 + t**2)})
check('example 2: control, x=-1, a=2', g, {x: -1, p: 2})
check('example 2: positive a at x=-3, a=2', g, {x: -3, p: 2})
check('example 2: unrestricted a at x=-3, a=2', g.subs(p, a), {x: -3, a: 2})
check('example 2: a=sqrt(2) from #30319 item 5', g.subs(p, sqrt(2)), {x: -Rational(333, 64)})
check('example 2: meijerg=True at x=-3, a=2', g, {x: -3, p: 2}, meijerg=True)
check('example 2: control, manual=True at x=-3, a=2', g, {x: -3, p: 2}, manual=True)

raise SystemExit(int(failed))
