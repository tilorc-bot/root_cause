# Reproduction script for SymPy issue 30319: https://github.com/sympy/sympy/issues/30319
# provenance: model=gpt-6.2-sol reasoning_effort=medium prompt_version=backlog-v1 date=2026-12-14
# Contract: exit 0 = fixed, exit 1 with a 'BUG:' line = still present, other = broken script.
import os
import signal
import sys
import traceback

# On this commit the whole-line integral can time out with some hash seeds.
# Re-execute with a seed that reaches the wrong numeric result promptly.
if __name__ == "__main__" and os.environ.get("PYTHONHASHSEED") != "1":
    os.execve(sys.executable, [sys.executable, *sys.argv],
              {**os.environ, "PYTHONHASHSEED": "1"})


from sympy import (
    Abs, Integral, Piecewise, Rational, S, Symbol, acsc, atan, cos, diff,
    integrate as sympy_integrate, log, oo, pi, simplify, sin, sqrt,
)
from sympy.integrals.meijerint import meijerint_definite


x = Symbol("x")


class WrongResult(Exception):
    pass


class IntegrationError(Exception):
    pass


class TimedOut(Exception):
    pass


def timeout(signum, frame):
    raise TimedOut


def require(condition, message):
    if not condition:
        raise WrongResult(message)


def evaluate(integrator, *args):
    try:
        return integrator(*args)
    except TimedOut:
        raise
    except Exception as exc:
        message = " ".join(str(exc).splitlines())
        raise IntegrationError(f"exception {type(exc).__name__}: {message}") from exc


def integrate(f, bounds):
    return evaluate(sympy_integrate, f, bounds)


def check_value(result, expected):
    require(result is not None and not result.has(Integral),
            f"got {result}, expected {expected}")
    require(simplify(result - expected) == 0,
            f"got {result}, expected {expected}")


def check_abs_sine(n):
    # There are n**2 periods of length pi/n, each of area 2/n.
    check_value(integrate(Abs(sin(n*x)), (x, 0, n*pi)), n**2 * Rational(2, n))


def check_meijer_ratio():
    # sin(4*x)/sin(x) = 4*cos(x)*cos(2*x) = 2*(cos(3*x) + cos(x)).
    result = evaluate(meijerint_definite, sin(4*x)/sin(x), x, 0, pi/2)
    require(result is not None, "returned None, expected (4/3, True)")
    value, condition = result
    check_value(value, 2*(sin(3*pi/2)/3 + sin(pi/2)))
    require(condition == S.true, f"returned condition {condition}, expected True")


def check_infinite():
    p = x**3 - 4*x
    f = (p*sin(x) + diff(p, x)*cos(x))/(p**2 + cos(x)**2)
    # Away from the roots of p, f = -d/dx atan(cos(x)/p).
    # The atan tends to 0 at both infinities. At each simple root -2, 0, 2
    # the sign of cos(root)/p'(root) is negative, so its right limit minus
    # its left limit is -pi. Summing the three jumps gives the integral.
    check_value(integrate(f, (x, -oo, oo)), -3*pi)


def check_atan_jump():
    f = atan((3*x - x**3)/(1 - 3*x**2))
    # By the tangent triple-angle formula the integrand is 3*atan(x),
    # with pi subtracted after x = 1/sqrt(3). Integrate the two pieces.
    upper = sqrt(3)
    expected = 3*(upper*pi/3 - log(1 + upper**2)/2) - pi*(upper - 1/upper)
    check_value(integrate(f, (x, 0, upper)), expected)


def compare_derivatives(result, integrand, points):
    real_x = Symbol("real_x", real=True)
    derivative = diff(result.subs(x, real_x), real_x)
    for point in points:
        value = derivative.evalf(30, subs={real_x: point})
        expected = integrand.evalf(30, subs={x: point})
        error = Abs(value - expected)
        require(error.is_finite is True and (error < Rational(1, 10**20)) == S.true,
                f"A'({point})={value.evalf(5)}, expected {expected.evalf(5)}")


def check_antiderivative(f):
    # The fundamental theorem requires A'(x) = f(x) on each real component.
    point = Rational(333, 64)
    compare_derivatives(integrate(f, x), f, (point, -point))


def check_log_piecewise():
    f = x**Rational(1, 4)*log(x)
    result = integrate(f, x)
    # The reported guard would require the same modulus to be both below
    # and above one. A real symbol suffices to test this modulus condition.
    real_x = Symbol("real_x", real=True)
    for piecewise in result.atoms(Piecewise):
        for _, condition in piecewise.args:
            try:
                domain = condition.subs(x, real_x).as_set()
            except NotImplementedError:
                continue
            require(domain != S.EmptySet, f"impossible guard {condition}")
    # Integration by parts gives (4/5)*x**(5/4)*(log(x) - 4/5).
    primitive = Rational(4, 5)*x**Rational(5, 4)*(log(x) - Rational(4, 5))
    compare_derivatives(result, diff(primitive, x), (S.Half, S(2)))


def main():
    cases = (
        ("Abs(sin(2*x))", check_abs_sine, (2,)),
        ("Abs(sin(3*x))", check_abs_sine, (3,)),
        ("Meijer G sine ratio", check_meijer_ratio, ()),
        ("infinite integral", check_infinite, ()),
        ("atan jump", check_atan_jump, ()),
        ("1/(x*sqrt(x**2-2))", check_antiderivative, (1/(x*sqrt(x**2 - 2)),)),
        ("sqrt(x**2-1)/x", check_antiderivative, (sqrt(x**2 - 1)/x,)),
        ("x**2*cos(acsc(x))", check_antiderivative, (x**2*cos(acsc(x)),)),
        ("x**(1/4)*log(x)", check_log_piecewise, ()),
    )
    failures = {}
    signal.signal(signal.SIGALRM, timeout)
    # The whole-line case is much slower after the finite Meijer G case.
    # Run it first, then report failures in the order of the issue examples.
    for index in (3, 0, 1, 2, 4, 5, 6, 7, 8):
        name, check, args = cases[index]
        signal.alarm(14 if check is check_infinite else 5)
        try:
            check(*args)
        except TimedOut:
            failures[index] = f"timeout {name}"
        except WrongResult as exc:
            failures[index] = f"{name} {exc}"
        except IntegrationError as exc:
            failures[index] = str(exc)
        finally:
            signal.alarm(0)
    if failures:
        print("BUG: " + " | ".join(failures[index] for index in sorted(failures)))
        return 1
    return 0


if __name__ == "__main__":
    try:
        exit_code = main()
    except Exception:
        traceback.print_exc()
        exit_code = 2
    sys.exit(exit_code)
