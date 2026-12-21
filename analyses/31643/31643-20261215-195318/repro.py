"""Check issue 31643, including the two methods for each slow sum."""

import signal

from sympy import (
    NotAlgebraic, Poly, Symbol, cos, cot, csc, cyclotomic_poly,
    minimal_polynomial, pi, resultant, sec, sin, sqrt, tan,
)

x = Symbol("x")
failed = False


class Deadline(BaseException):
    pass


def stop(signum, frame):
    raise Deadline


def check(name, expr, expected, *, seconds=1, **options):
    global failed
    target = "NotAlgebraic" if expected is NotAlgebraic else str(expected)
    try:
        signal.alarm(seconds)
        actual = minimal_polynomial(expr, x, **options)
        if expected is not NotAlgebraic and (actual - expected).expand() == 0:
            print(f"OK [{name}]")
            return
        detail = f"wrong-result: gave {str(actual)[:220]}, expected {target}"
    except Deadline:
        detail = f"timeout: minimal_polynomial exceeded {seconds} s, expected {target}"
    except Exception as exc:
        if expected is NotAlgebraic and isinstance(exc, NotAlgebraic):
            print(f"OK [{name}]")
            return
        detail = f"exception: {type(exc).__name__}: {exc}, expected {target}"
    finally:
        signal.alarm(0)
    failed = True
    print(f"BUG [{name}] {' '.join(detail.split())[:500]}")


signal.signal(signal.SIGALRM, stop)

# The cosine cubic follows from Phi_14(z) / z**3 with z + 1/z = 2*x.
# Expand sin(7*a) and Im((1 + I*tan(a))**7), removing the zero root.
a = pi/7
p_cos = 8*x**3 - 4*x**2 - 4*x + 1
p_sin = 64*x**6 - 112*x**4 + 56*x**2 - 7
p_tan = x**6 - 21*x**4 + 35*x**2 - 7
check("cos pi over 7", cos(a), p_cos)
check("sin pi over 7", sin(a), p_sin)
check("tan pi over 7", tan(a), p_tan)

# For a nonzero root, reverse the coefficients and normalize the sign.
p_sec = x**3 - 4*x**2 - 4*x + 8
p_csc = 7*x**6 - 56*x**4 + 112*x**2 - 64
p_cot = 7*x**6 - 35*x**4 + 21*x**2 - 1
check("sec pi over 7", sec(a), p_sec)
check("csc pi over 7", csc(a), p_csc)
check("cot pi over 7", cot(a), p_cot)
check("reciprocal cos", 1/cos(a), p_sec)
check("reciprocal sin", 1/sin(a), p_csc)
check("cos divided by sin", cos(a)/sin(a), p_cot)
check("reciprocal tan", 1/tan(a), p_cot)

# cot(3*pi/10) = tan(pi/5). The mixed sum is 1 + sqrt(5) + sqrt(6)
# + sqrt(2), so multiply x minus each of its eight sign conjugates.
check("cot 3 pi over 10", cot(3*pi/10), x**4 - 10*x**2 + 5)
check("sec plus csc", sec(2*pi/5) + csc(pi/12),
      x**8 - 8*x**7 - 24*x**6 + 256*x**5 - 112*x**4 - 1408*x**3
      + 1024*x**2 + 1536*x + 256)

# (4*t - 2)*(2*t**2 - 1) - 1 is the cosine cubic above.
check("cos and sec cancellation", 4*cos(a) - sec(2*a) - 2, x)
check("cos and sec shifted", 4*cos(a) - sec(2*a) + 2, x - 4)
for func in (sec, csc, cot):
    check(f"{func.__name__} at pi times sqrt 2", func(pi*sqrt(2)), NotAlgebraic)

# A shorter root-of-unity sum from Phi_14, and an angle with a radical form.
b = pi/14
small = sin(b) - sin(3*b) + sin(5*b) - cos(pi/3)
radicals = 1/cos(pi/12) - sqrt(6) + sqrt(2)
check("short sum level 14", small, x)
check("short sum level 14 compose=False", small, x, compose=False)
check("radical sum level 12", radicals, x)
check("radical sum level 12 compose=False", radicals, x, compose=False)

# For z = exp(I*pi/n), put C(k) = z**k + z**(-k). Replace twice each
# cosine by C(k), twice each sine by C(n/2-k), sqrt(3) by C(n/6)
# and sqrt(2) by C(n/4) where they occur. After clearing denominators
# the third and fifth identities have zero remainder modulo Phi_(2*n).
# For rows 1, 2, 4 the parts excluding the last radical square to 11,
# 11, 7 by the same reduction and lie in (3,4), (3,4), (-3,-2).
u, v, w = pi/66, pi/70, pi/84
sums = [
    ("66 reciprocal cos", 1/cos(23*u) + 4*sin(12*u) - 4*sin(16*u)
     + sqrt(3) - sqrt(11)),
    ("66 tan 1", tan(u) - 4*sin(2*u) + 4*sin(8*u) + 4*sin(12*u) - sqrt(11)),
    ("66 tan 7", tan(7*u) + 4*sin(4*u) - 4*sin(20*u) + 4*sin(28*u) - sqrt(3)),
    ("70 tan 9", tan(9*v) - 4*sin(16*v) + 4*sin(24*v) - 4*sin(32*v) + sqrt(7)),
    ("84 sine ratio", sin(5*w)/sin(20*w) + 2*sin(5*w) - 2*sin(15*w)
     + 2*sin(31*w) - sqrt(2)),
]
for label, expr in sums:
    check(f"sum {label}", expr, x, seconds=4)
    check(f"sum {label} compose=False", expr, x, compose=False, seconds=2)

# Flipping one sign leaves 8*sin(32*v) = 8*cos(3*v) = 4*(z + 1/z)
# for a primitive 140th root z. Inverse pairs give double roots.
z = Symbol("z")
r = resultant(cyclotomic_poly(140, z), x*z - 4*(z**2 + 1), z)
p_flip = Poly(r, x).sqf_part().as_expr()
check("70 sign flip reduced", 8*sin(32*v), p_flip)
check("70 sign flip full sum", sums[3][1] + 8*sin(32*v), p_flip, seconds=4)

raise SystemExit(int(failed))
