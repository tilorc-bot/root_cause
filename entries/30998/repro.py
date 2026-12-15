"""Check termination and the defining derivative of each indefinite integral."""

import signal

from sympy import Rational, integrate, symbols


class Deadline(BaseException):
    """Interrupt even integration algorithms that catch Exception."""


def interrupt(signum, frame):
    raise Deadline


def check(name, exponent):
    y = symbols('y', real=True)
    f = 1 / (y**exponent + 1)
    stage = 'integrate'
    signal.alarm(9)
    try:
        primitive = integrate(f, y)
        stage = 'checking the derivative'
        # Differentiation also accepts the documented unevaluated Integral.
        # Sample away from the branch point and allow float roundoff.
        slope = primitive.diff(y)
        for point in (Rational(1, 16), Rational(1, 2), 4):
            actual = complex(slope.evalf(25, subs={y: point}))
            expected = complex(f.evalf(25, subs={y: point}))
            if not abs(actual - expected) < 1e-12:
                print(f'BUG [{name}] wrong-result: derivative at y={point} '
                      f'was {actual}, expected {expected}')
                return False
    except Deadline:
        print(f'BUG [{name}] timeout: {stage} exceeded the 9-second check limit')
        return False
    except Exception as exc:
        detail = ' '.join(f'{type(exc).__name__}: {exc}'.split())
        print(f'BUG [{name}] exception: {detail[:500]}')
        return False
    finally:
        signal.alarm(0)
    print(f'OK [{name}]')
    return True


if __name__ == '__main__':
    signal.signal(signal.SIGALRM, interrupt)
    cases = [
        ('reported float 0.5', 0.5),
        ('exact half', Rational(1, 2)),
        ('float 0.25', 0.25),
        ('exact quarter', Rational(1, 4)),
        ('float 0.75', 0.75),
    ]
    results = [check(name, exponent) for name, exponent in cases]
    raise SystemExit(int(not all(results)))
