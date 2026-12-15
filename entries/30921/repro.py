"""Check the cost of rejecting unsupported real root counts in #30921."""

import signal
from unittest.mock import patch

from sympy import Function, Poly, diff, integrate, symbols
from sympy.polys import rootisolation
from sympy.polys.densetools import dup_sign_variations
from sympy.polys.polyerrors import DomainError


class Deadline(BaseException):
    pass


def expire(signum, frame):
    raise Deadline


def check(name, compute, expected, seconds=3):
    signal.alarm(seconds)
    try:
        actual = compute()
        if actual == expected:
            print(f"OK [{name}]")
            return True
        detail = f"wrong-result: gave {actual}, expected {expected}"
    except Deadline:
        detail = f"timeout: exceeded {seconds} s waiting for {expected}"
    except Exception as exc:
        detail = f"exception: {type(exc).__name__}: {exc}"
    finally:
        signal.alarm(0)
    print(f"BUG [{name}] {' '.join(detail.split())[:500]}")
    return False


def outcome(operation):
    try:
        return operation()
    except DomainError:
        return "DomainError"


def check_rejection(name, poly):
    # Measure work independently of machine speed, even if the call times out.
    with patch.object(rootisolation, "dup_sturm", wraps=rootisolation.dup_sturm) as sturm:
        rejected = check(f"{name} prompt rejection", lambda: outcome(poly.count_roots),
                         "DomainError", seconds=2)
    skipped = check(f"{name} Sturm calls", lambda: sturm.call_count, 0)
    return rejected and skipped


def integration_calls():
    # The related example from #23605 is reported to bypass root counting.
    p, T, nu, R, b = symbols("p T nu R b", positive=True)
    a = Function("a", positive=True)(T)
    pressure = R*T/(nu - b) - a/(nu**2 + b*nu)
    integrand = p - T*diff(pressure, T)
    with patch.object(Poly, "count_roots", autospec=True, side_effect=Poly.count_roots) as count:
        integrate(integrand, nu)
    return count.call_count


signal.signal(signal.SIGALRM, expire)
x, a, b, c = symbols("x a b c")
reported = Poly(x**7 + a*x**3 + b*x**2 + c, x)
field = reported.domain.get_field()
quadratic = Poly(x**2 + a, x)
cubic = Poly(x**3 + a*x**2 + b*x + c, x).to_field()

results = [
    check_rejection("reported degree seven", reported),
    check("empty sign list over ZZ(a,b,c)",
          lambda: outcome(lambda: dup_sign_variations([], field)), "DomainError"),
    check_rejection("symbolic quadratic", quadratic),
    check_rejection("cubic over fraction field", cubic),
    check("constant over symbolic ring", lambda: Poly(a + b + c, x).count_roots(), 0),
    # x**3*(x**4 + 1) has only 0, while x**3*(x**4 - 1) adds -1 and 1.
    check("positive specialization", lambda: Poly(x**7 + x**3, x).count_roots(), 1),
    check("negative specialization", lambda: Poly(x**7 - x**3, x).count_roots(), 3),
    check("explicit parametric Sturm sequence",
          lambda: [p.as_expr() for p in quadratic.sturm()], [x**2 + a, 2*x, -a]),
    check("23605 integration root count calls", integration_calls, 0, seconds=15),
]
raise SystemExit(int(not all(results)))
