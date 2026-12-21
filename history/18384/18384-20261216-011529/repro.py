import signal

from sympy import Integral, Rational, cos, integrate, pi, sin, symbols


def timed_out(signum, frame):
    raise TimeoutError("exceeded 4 seconds")


def check(name, compute, expected):
    signal.alarm(4)
    try:
        result = compute()
        if result == expected:
            print(f"OK [{name}]")
            return True
        detail = f"wrong-result: gave {result}, expected {expected}"
    except TimeoutError as exc:
        detail = f"timeout: {exc}"
    except Exception as exc:
        detail = f"exception: {type(exc).__name__}: {exc}"
    finally:
        signal.alarm(0)
    print(f"BUG [{name}] {' '.join(detail.split())[:500]}")
    return False


signal.signal(signal.SIGALRM, timed_out)
phi, x = symbols("phi x", real=True)
product = sin(phi) * cos(phi)
results = []

for label, expr, start, end, expected in [
    ("pi to 2*pi", abs(product), pi, 2*pi, 1),
    ("0 to pi", abs(product), 0, pi, 1),
    ("0 to 2*pi", abs(product), 0, 2*pi, 2),
    ("double-angle form", abs(sin(2*phi))/2, pi, 2*pi, 1),
    ("without absolute value", product, pi, 2*pi, 0),
]:
    results.append(check(
        f"Original integral: {label}",
        lambda: Integral(expr, (phi, start, end)).doit(), expected))

# Within one quadrant the area is the absolute change in sin(x)**2/2.
half = Rational(1, 2)
quarter = Rational(1, 4)
for label, start, end, expected in [
    ("first", 0, pi/2, half),
    ("second", pi/2, pi, half),
    ("third", pi, 3*pi/2, half),
    ("fourth", 3*pi/2, 2*pi, half),
    ("third quadrant interior", 7*pi/6, 4*pi/3, quarter),
    ("fourth quadrant interior", 5*pi/3, 11*pi/6, quarter),
]:
    results.append(check(
        f"Quadrants: {label}",
        lambda: integrate(abs(sin(x)*cos(x)), (x, start, end)), expected))

raise SystemExit(0 if all(results) else 1)
