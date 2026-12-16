"""Exercise the same factor call with reproducible choices of random seed."""
import signal

import sympy as sp
from sympy.core.random import seed


# Preserve the input string, including the caret notation.
NUM = (
    "8*e^6*i^2*(12*m_e^10 + 6*m_e^8*s_12 - 6*m_e^8*s_13 - 6*m_e^8*s_15 + 2*m_e^8*s_22 + "
    "38*m_e^8*s_33 + 72*m_e^8*s_35 - m_e^6*s_12*s_22 + 4*m_e^6*s_12*s_23 + 4*m_e^6*s_12*s_25 "
    "+ 17*m_e^6*s_12*s_33 + 32*m_e^6*s_12*s_35 + 2*m_e^6*s_13*s_22 - 6*m_e^6*s_13*s_23 - "
    "6*m_e^6*s_13*s_25 - 16*m_e^6*s_13*s_33 - 30*m_e^6*s_13*s_35 + 2*m_e^6*s_15*s_22 - "
    "6*m_e^6*s_15*s_23 - 6*m_e^6*s_15*s_25 - 16*m_e^6*s_15*s_33 - 30*m_e^6*s_15*s_35 + "
    "10*m_e^6*s_22*s_35 + 8*m_e^6*s_23^2 - 16*m_e^6*s_23*s_25 - 8*m_e^6*s_25^2 + "
    "36*m_e^6*s_33^2 + 150*m_e^6*s_33*s_35 + 148*m_e^6*s_35^2 - 4*m_e^4*s_12*s_22*s_33 - "
    "5*m_e^4*s_12*s_22*s_35 + 4*m_e^4*s_12*s_23^2 - 8*m_e^4*s_12*s_23*s_25 + "
    "8*m_e^4*s_12*s_23*s_33 + 20*m_e^4*s_12*s_23*s_35 - 4*m_e^4*s_12*s_25^2 + "
    "8*m_e^4*s_12*s_25*s_33 + 20*m_e^4*s_12*s_25*s_35 + 14*m_e^4*s_12*s_33^2 + "
    "57*m_e^4*s_12*s_33*s_35 + 54*m_e^4*s_12*s_35^2 - 2*m_e^4*s_13*s_22*s_23 + "
    "2*m_e^4*s_13*s_22*s_25 + 8*m_e^4*s_13*s_22*s_33 + 10*m_e^4*s_13*s_22*s_35 + "
    "8*m_e^4*s_13*s_23*s_25 - 18*m_e^4*s_13*s_23*s_33 - 34*m_e^4*s_13*s_23*s_35 - "
    "14*m_e^4*s_13*s_25*s_33 - 26*m_e^4*s_13*s_25*s_35 - 10*m_e^4*s_13*s_33^2 - "
    "44*m_e^4*s_13*s_33*s_35 - 44*m_e^4*s_13*s_35^2 + 2*m_e^4*s_15*s_22*s_23 + "
    "2*m_e^4*s_15*s_22*s_25 + 8*m_e^4*s_15*s_22*s_33 + 10*m_e^4*s_15*s_22*s_35 - "
    "8*m_e^4*s_15*s_23^2 - 14*m_e^4*s_15*s_23*s_33 - 26*m_e^4*s_15*s_23*s_35 - "
    "14*m_e^4*s_15*s_25*s_33 - 26*m_e^4*s_15*s_25*s_35 - 10*m_e^4*s_15*s_33^2 - "
    "44*m_e^4*s_15*s_33*s_35 - 44*m_e^4*s_15*s_35^2 - 2*m_e^4*s_22*s_33^2 + "
    "4*m_e^4*s_22*s_33*s_35 + 20*m_e^4*s_22*s_35^2 - 8*m_e^4*s_23^2*s_33 + "
    "8*m_e^4*s_23^2*s_35 - 48*m_e^4*s_23*s_25*s_33 - 80*m_e^4*s_23*s_25*s_35 - "
    "8*m_e^4*s_25^2*s_33 - 24*m_e^4*s_25^2*s_35 + 10*m_e^4*s_33^3 + 76*m_e^4*s_33^2*s_35 + "
    "172*m_e^4*s_33*s_35^2 + 120*m_e^4*s_35^3 - 3*m_e^2*s_12*s_22*s_33^2 - "
    "10*m_e^2*s_12*s_22*s_33*s_35 - 6*m_e^2*s_12*s_22*s_35^2 - 4*m_e^2*s_12*s_23^2*s_33 + "
    "4*m_e^2*s_12*s_23^2*s_35 - 24*m_e^2*s_12*s_23*s_25*s_33 - 40*m_e^2*s_12*s_23*s_25*s_35 "
    "+ 4*m_e^2*s_12*s_23*s_33^2 + 24*m_e^2*s_12*s_23*s_33*s_35 + 32*m_e^2*s_12*s_23*s_35^2 - "
    "4*m_e^2*s_12*s_25^2*s_33 - 12*m_e^2*s_12*s_25^2*s_35 + 4*m_e^2*s_12*s_25*s_33^2 + "
    "24*m_e^2*s_12*s_25*s_33*s_35 + 32*m_e^2*s_12*s_25*s_35^2 + 3*m_e^2*s_12*s_33^3 + "
    "22*m_e^2*s_12*s_33^2*s_35 + 46*m_e^2*s_12*s_33*s_35^2 + 28*m_e^2*s_12*s_35^3 + "
    "2*m_e^2*s_13*s_22*s_23*s_33 - 2*m_e^2*s_13*s_22*s_23*s_35 + 6*m_e^2*s_13*s_22*s_25*s_33 "
    "+ 10*m_e^2*s_13*s_22*s_25*s_35 + 6*m_e^2*s_13*s_22*s_33^2 + "
    "20*m_e^2*s_13*s_22*s_33*s_35 + 12*m_e^2*s_13*s_22*s_35^2 + 8*m_e^2*s_13*s_23*s_25*s_33 "
    "+ 24*m_e^2*s_13*s_23*s_25*s_35 - 8*m_e^2*s_13*s_23*s_33^2 - "
    "42*m_e^2*s_13*s_23*s_33*s_35 - 48*m_e^2*s_13*s_23*s_35^2 - 8*m_e^2*s_13*s_25^2*s_33 - "
    "8*m_e^2*s_13*s_25^2*s_35 - 4*m_e^2*s_13*s_25*s_33^2 - 22*m_e^2*s_13*s_25*s_33*s_35 - "
    "24*m_e^2*s_13*s_25*s_35^2 - 6*m_e^2*s_13*s_33^2*s_35 - 20*m_e^2*s_13*s_33*s_35^2 - "
    "16*m_e^2*s_13*s_35^3 + 6*m_e^2*s_15*s_22*s_23*s_33 + 10*m_e^2*s_15*s_22*s_23*s_35 + "
    "2*m_e^2*s_15*s_22*s_25*s_33 + 6*m_e^2*s_15*s_22*s_25*s_35 + 6*m_e^2*s_15*s_22*s_33^2 + "
    "20*m_e^2*s_15*s_22*s_33*s_35 + 12*m_e^2*s_15*s_22*s_35^2 - 8*m_e^2*s_15*s_23^2*s_33 - "
    "24*m_e^2*s_15*s_23^2*s_35 + 8*m_e^2*s_15*s_23*s_25*s_33 + 8*m_e^2*s_15*s_23*s_25*s_35 - "
    "4*m_e^2*s_15*s_23*s_33^2 - 22*m_e^2*s_15*s_23*s_33*s_35 - 24*m_e^2*s_15*s_23*s_35^2 - "
    "8*m_e^2*s_15*s_25*s_33^2 - 34*m_e^2*s_15*s_25*s_33*s_35 - 32*m_e^2*s_15*s_25*s_35^2 - "
    "6*m_e^2*s_15*s_33^2*s_35 - 20*m_e^2*s_15*s_33*s_35^2 - 16*m_e^2*s_15*s_35^3 + "
    "2*m_e^2*s_22*s_33^2*s_35 + 12*m_e^2*s_22*s_33*s_35^2 + 16*m_e^2*s_22*s_35^3 - "
    "8*m_e^2*s_23^2*s_33*s_35 - 48*m_e^2*s_23*s_25*s_33*s_35 - 64*m_e^2*s_23*s_25*s_35^2 + "
    "16*m_e^2*s_25^2*s_33^2 + 24*m_e^2*s_25^2*s_33*s_35 + 6*m_e^2*s_33^3*s_35 + "
    "32*m_e^2*s_33^2*s_35^2 + 56*m_e^2*s_33*s_35^3 + 32*m_e^2*s_35^4 - s_12*s_22*s_33^2*s_35 "
    "- 2*s_12*s_22*s_33*s_35^2 - 4*s_12*s_23^2*s_33*s_35 - 24*s_12*s_23*s_25*s_33*s_35 - "
    "32*s_12*s_23*s_25*s_35^2 + 4*s_12*s_23*s_33^2*s_35 + 16*s_12*s_23*s_33*s_35^2 + "
    "16*s_12*s_23*s_35^3 + 8*s_12*s_25^2*s_33^2 + 12*s_12*s_25^2*s_33*s_35 + "
    "4*s_12*s_25*s_33^2*s_35 + 16*s_12*s_25*s_33*s_35^2 + 16*s_12*s_25*s_35^3 + "
    "s_12*s_33^3*s_35 + 4*s_12*s_33^2*s_35^2 + 4*s_12*s_33*s_35^3 + "
    "2*s_13*s_22*s_23*s_33*s_35 + 6*s_13*s_22*s_25*s_33*s_35 + 8*s_13*s_22*s_25*s_35^2 + "
    "2*s_13*s_22*s_33^2*s_35 + 4*s_13*s_22*s_33*s_35^2 + 8*s_13*s_23*s_25*s_33*s_35 + "
    "16*s_13*s_23*s_25*s_35^2 - 4*s_13*s_23*s_33^2*s_35 - 16*s_13*s_23*s_33*s_35^2 - "
    "16*s_13*s_23*s_35^3 - 8*s_13*s_25^2*s_33^2 - 24*s_13*s_25^2*s_33*s_35 - "
    "16*s_13*s_25^2*s_35^2 + 6*s_15*s_22*s_23*s_33*s_35 + 8*s_15*s_22*s_23*s_35^2 - "
    "4*s_15*s_22*s_25*s_33^2 - 6*s_15*s_22*s_25*s_33*s_35 + 2*s_15*s_22*s_33^2*s_35 + "
    "4*s_15*s_22*s_33*s_35^2 - 8*s_15*s_23^2*s_33*s_35 - 16*s_15*s_23^2*s_35^2 + "
    "8*s_15*s_23*s_25*s_33^2 + 24*s_15*s_23*s_25*s_33*s_35 + 16*s_15*s_23*s_25*s_35^2 - "
    "4*s_15*s_25*s_33^3 - 20*s_15*s_25*s_33^2*s_35 - 32*s_15*s_25*s_33*s_35^2 - "
    "16*s_15*s_25*s_35^3)"
)
DEN = (
    "(4*m_e^8*s_14^2 - 4*m_e^8*s_14*s_44 + m_e^8*s_44^2 + 16*m_e^6*s_14^2*s_33 + "
    "32*m_e^6*s_14^2*s_35 - 16*m_e^6*s_14*s_33*s_44 - 32*m_e^6*s_14*s_35*s_44 + "
    "4*m_e^6*s_33*s_44^2 + 8*m_e^6*s_35*s_44^2 + 24*m_e^4*s_14^2*s_33^2 + "
    "96*m_e^4*s_14^2*s_33*s_35 + 96*m_e^4*s_14^2*s_35^2 - 24*m_e^4*s_14*s_33^2*s_44 - "
    "96*m_e^4*s_14*s_33*s_35*s_44 - 96*m_e^4*s_14*s_35^2*s_44 + 6*m_e^4*s_33^2*s_44^2 + "
    "24*m_e^4*s_33*s_35*s_44^2 + 24*m_e^4*s_35^2*s_44^2 + 16*m_e^2*s_14^2*s_33^3 + "
    "96*m_e^2*s_14^2*s_33^2*s_35 + 192*m_e^2*s_14^2*s_33*s_35^2 + 128*m_e^2*s_14^2*s_35^3 - "
    "16*m_e^2*s_14*s_33^3*s_44 - 96*m_e^2*s_14*s_33^2*s_35*s_44 - "
    "192*m_e^2*s_14*s_33*s_35^2*s_44 - 128*m_e^2*s_14*s_35^3*s_44 + 4*m_e^2*s_33^3*s_44^2 + "
    "24*m_e^2*s_33^2*s_35*s_44^2 + 48*m_e^2*s_33*s_35^2*s_44^2 + 32*m_e^2*s_35^3*s_44^2 + "
    "4*s_14^2*s_33^4 + 32*s_14^2*s_33^3*s_35 + 96*s_14^2*s_33^2*s_35^2 + "
    "128*s_14^2*s_33*s_35^3 + 64*s_14^2*s_35^4 - 4*s_14*s_33^4*s_44 - "
    "32*s_14*s_33^3*s_35*s_44 - 96*s_14*s_33^2*s_35^2*s_44 - 128*s_14*s_33*s_35^3*s_44 - "
    "64*s_14*s_35^4*s_44 + s_33^4*s_44^2 + 8*s_33^3*s_35*s_44^2 + 24*s_33^2*s_35^2*s_44^2 + "
    "32*s_33*s_35^3*s_44^2 + 16*s_35^4*s_44^2)"
)
EXPR = NUM + "/" + DEN
m_e, s_14, s_33, s_35, s_44 = sp.symbols("m_e s_14 s_33 s_35 s_44")
q = m_e**2 + s_33 + 2*s_35
LIMIT = 8


class Deadline(BaseException):
    pass


def expired(signum, frame):
    raise Deadline


def check(name, source, state, power):
    signal.alarm(LIMIT)
    try:
        seed(state)
        result = sp.factor(source, m_e)

        # Check the exact identity up to expansion and the multiplicity of
        # the factor involving m_e. The input denominator expands from
        # (2*s_14 - s_44)**2 * q**4. Its first factor is constant in m_e.
        # The degree-10 part of NUM has constant leading coefficient 12.
        # Setting s_12,s_13,s_15,s_22,s_23,s_25,s_33,s_35 to
        # 0,-1,0,1,-2,-1,0,1 gives even-power coefficients (descending)
        # 12,80,160,-90,-230,-40, Eisenstein at 5. Thus no factorization
        # into positive m_e degrees is possible before specialization either.
        a, b = result.as_numer_denom()
        n, d = sp.sympify(source).as_numer_denom()
        actual = (a.expand(), b.expand(), result.as_powers_dict().get(q, 0))
        expected = (n.expand(), d.expand(), power)
        if actual == expected:
            print(f"OK [{name}]", flush=True)
            return True
        if actual[2] != power:
            detail = f"gave exponent {actual[2]} of {q}, expected {power}"
        else:
            side = 0 if actual[0] != expected[0] else 1
            part = ("numerator", "denominator")[side]
            diff = (actual[side] - expected[side]).expand()
            detail = f"expanded {part} minus expected gave {diff}, expected 0"
        kind = "wrong-result"
    except Deadline:
        kind, detail = "timeout", f"factor check exceeded {LIMIT} seconds"
    except Exception as exc:
        kind, detail = "exception", f"{type(exc).__name__}: {exc}"
    finally:
        signal.alarm(0)

    detail = " ".join(detail.split())
    if len(detail) > 500:
        detail = detail[:497] + "..."
    print(f"BUG [{name}] {kind}: {detail}", flush=True)
    return False


if __name__ == "__main__":
    signal.signal(signal.SIGALRM, expired)
    checks = [
        ("reported expression with seed 43", EXPR, 43, -4),
        ("reported expression with seed 95", EXPR, 95, -4),
        ("control, same expression with seed 0", EXPR, 0, -4),
        ("numerator alone with seed 95", NUM, 95, 0),
        ("control, numerator alone with seed 43", NUM, 43, 0),
        ("control, denominator alone with seed 95", DEN, 95, 4),
    ]
    results = [check(*case) for case in checks]
    raise SystemExit(int(not all(results)))
