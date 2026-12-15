"""SymPy #31775: sequential thin lenses acting on a Gaussian beam."""

import math
import signal

from sympy import Rational, pi
from sympy.physics.optics import BeamParameter, ThinLens


def expected_z(*focals):
    # q = z + i*pi*w**2/lambda. Each thin lens subtracts 1/f from 1/q.
    q = complex(1, math.pi * 0.001**2 / 530e-9)
    return (1 / (1 / q - sum(1 / f for f in focals))).real


def beam():
    return BeamParameter(530e-9, 1, w=0.001)


def sequential(*focals, numeric=False):
    p = beam()
    if numeric:
        p = BeamParameter(530e-9, 1, z_r=float(p.z_r.evalf()))
    for f in focals:
        p = ThinLens(f) * p
    return p.z


def exact_pair():
    p = BeamParameter(Rational(53, 10**8), 1, w=Rational(1, 1000))
    return (ThinLens(2) * (ThinLens(Rational(1, 2)) * p)).z


def combined():
    return ((ThinLens(3) * ThinLens(2) * ThinLens(0.5)) * beam()).z


# For q = 1 + i*r and P = sum(1/f), z is just
# (1 - P*(1 + r**2)) / ((1 - P)**2 + (P*r)**2).
# Allow ample variation in form and printing. The combined examples use
# fewer than 100 characters, so this only flags substantial growth.
MAX_CHARS = 1000
SECONDS = 4


class Deadline(BaseException):
    pass


def expire(signum, frame):
    raise Deadline


def check(name, compute, expected):
    signal.alarm(SECONDS)
    try:
        z = compute()
        if expected == 'compact':
            size = len(str(z))
            ok = size <= MAX_CHARS
            detail = f'z has {size} characters, expected at most {MAX_CHARS}'
        elif expected == 'pi':
            ok = z.has(pi)
            detail = 'expected symbolic pi in z, found none'
        else:
            value = float(z)
            ok = math.isclose(value, expected, rel_tol=1e-12, abs_tol=1e-14)
            detail = f'gave {value}, expected {expected}'
    except Deadline:
        print(f'BUG [{name}] timeout: exceeded {SECONDS} seconds')
        return False
    except Exception as exc:
        message = ' '.join(str(exc).split())
        detail = f'{type(exc).__name__}: {message}'
        print(f'BUG [{name}] exception: {detail[:500]}')
        return False
    finally:
        signal.alarm(0)

    if ok:
        print(f'OK [{name}]')
    else:
        print(f'BUG [{name}] wrong-result: {detail}')
    return ok


if __name__ == '__main__':
    signal.signal(signal.SIGALRM, expire)
    two = expected_z(0.5, 2)
    three = expected_z(0.5, 2, 3)
    cases = [
        ('one lens size', lambda: sequential(0.5), 'compact'),
        ('two sequential size', lambda: sequential(0.5, 2), 'compact'),
        ('two sequential value', lambda: sequential(0.5, 2), two),
        ('two combined size', lambda: (ThinLens(2) * ThinLens(0.5) * beam()).z, 'compact'),
        ('two sequential first focal length 1 size', lambda: sequential(1, 2), 'compact'),
        ('two sequential exact inputs size', exact_pair, 'compact'),
        ('three combined size', combined, 'compact'),
        ('three combined symbolic pi', combined, 'pi'),
        ('three combined value', combined, three),
        ('three numeric Rayleigh range size', lambda: sequential(0.5, 2, 3, numeric=True), 'compact'),
        ('three numeric Rayleigh range value', lambda: sequential(0.5, 2, 3, numeric=True), three),
        ('three sequential size', lambda: sequential(0.5, 2, 3), 'compact'),
        ('three sequential value', lambda: sequential(0.5, 2, 3), three),
    ]
    results = [check(*case) for case in cases]
    raise SystemExit(0 if all(results) else 1)
