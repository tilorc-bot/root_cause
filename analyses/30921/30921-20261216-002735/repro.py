"""Check the cost and outcome of real root counting over symbolic domains."""

import signal
from unittest.mock import patch

from sympy import Function, Poly, diff, integrate, pi, symbols
from sympy.polys import rootisolation
from sympy.polys.densetools import dup_sign_variations
from sympy.polys.polyerrors import DomainError


class Deadline(BaseException):
    pass


def expired(signum, frame):
    raise Deadline


signal.signal(signal.SIGALRM, expired)
failed = False


def bug(name, kind, detail):
    global failed
    failed = True
    print(f"BUG [{name}] {kind}: {' '.join(detail.split())[:500]}")


def check(name, compute, expected, seconds=2):
    signal.alarm(seconds)
    try:
        actual = compute()
    except Deadline:
        bug(name, "timeout", f"exceeded {seconds} s waiting for {expected}")
        return
    except DomainError as exc:
        if expected != "DomainError":
            bug(name, "exception", f"DomainError: {exc}")
            return
        actual = "DomainError"
    except Exception as exc:
        bug(name, "exception", f"{type(exc).__name__}: {exc}")
        return
    finally:
        signal.alarm(0)

    if actual == expected:
        print(f"OK [{name}]")
    else:
        bug(name, "wrong-result", f"gave {actual}, expected {expected}")


def check_rejection(label, count, seconds=2):
    # Observe the real computation. The call count detects the wasted work
    # even for small polynomials where the time penalty is hard to measure.
    with patch.object(rootisolation, "dup_sturm", wraps=rootisolation.dup_sturm) as sturm:
        check(f"{label}: eventual rejection", count, "DomainError", seconds)
    check(f"{label}: Sturm calls before rejection", lambda: sturm.call_count, 0)


x, a, b, c = symbols("x a b c")
p = Poly(x**7 + a*x**3 + b*x**2 + c, x)
K = p.domain.get_field()
check("degree seven: field rejects sign counting",
      lambda: dup_sign_variations([K.one, -K.one], K), "DomainError")
# The field check alone takes less than a millisecond on the test machine.
check("degree seven: prompt rejection", p.count_roots, "DomainError", seconds=2)
check_rejection("degree seven", p.count_roots, seconds=25)

q = Poly(a*x**2 + b*x + c, x).to_field()
check_rejection("quadratic over fraction field", lambda: q.count_roots(-1, 1))
check("constant: no roots even over symbolic domain",
      Poly(a + b + c, x).count_roots, 0)

# With b = c = 0 the polynomial factors as x**3 * (x**4 + a).
check("degree seven: a=1 and b=c=0", Poly(x**7 + x**3, x).count_roots, 1)
check("degree seven: a=-1 and b=c=0", Poly(x**7 - x**3, x).count_roots, 3)
check("comparable generator: roots of x**2 - pi", Poly(x**2 - pi, x).count_roots, 2)
# The negative remainder of x**2 - a divided by 2*x is a.
check("symbolic Sturm sequence: direct request",
      lambda: [s.as_expr() for s in Poly(x**2 - a, x).sturm()], [x**2 - a, 2*x, a])


def integration_root_calls():
    pressure, T, nu, R, B = symbols("p T nu R b", positive=True)
    A = Function("a", positive=True)(T)
    integrand = pressure - T*diff(R*T/(nu - B) - A/(nu**2 + B*nu), T)
    with patch.object(Poly, "count_roots", autospec=True, side_effect=Poly.count_roots) as count:
        integrate(integrand, nu)
    return count.call_count


check("integration 23605: Poly.count_roots calls", integration_root_calls, 0, seconds=10)
raise SystemExit(int(failed))
