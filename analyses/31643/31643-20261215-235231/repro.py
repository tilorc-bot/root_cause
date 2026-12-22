"""Minimal polynomials of reciprocal functions and common-angle sums."""
from multiprocessing import get_context
from time import monotonic

from sympy import Symbol, cos, cot, csc, minimal_polynomial, pi, sec, sin, sqrt, tan
from sympy.polys.polyerrors import NotAlgebraic

x = Symbol("x")


def compare(expr, expected, compose):
    try:
        result = minimal_polynomial(expr, x, compose=compose)
    except Exception as exc:
        if expected is NotAlgebraic and isinstance(exc, NotAlgebraic):
            return ""
        return f"exception: {type(exc).__name__}: {exc}"
    if expected is NotAlgebraic:
        return f"wrong-result: gave {result}, expected NotAlgebraic"
    if result != expected:
        return f"wrong-result: gave {result}, expected {expected}"
    return ""


def worker(out, expr, expected, compose):
    message = " ".join(compare(expr, expected, compose).split())
    out.send(message[:497] + "..." if len(message) > 500 else message)


def cases():
    # The irreducible factors for cos, sin and tan follow respectively
    # from T_7(x)+1, T_7(x) and Im((1+i*x)**7) for real x.
    # Reversing coefficients gives the reciprocal polynomial up to sign.
    a = pi/7
    p_sec = x**3 - 4*x**2 - 4*x + 8
    p_csc = 7*x**6 - 56*x**4 + 112*x**2 - 64
    p_cot = 7*x**6 - 35*x**4 + 21*x**2 - 1
    yield "sec: cos at pi over 7", cos(a), 8*x**3 - 4*x**2 - 4*x + 1
    yield "sec: pi over 7", sec(a), p_sec
    yield "sec: reciprocal of cos", 1/cos(a), p_sec
    yield "sec: pi over 9", sec(pi/9), x**3 + 6*x**2 - 8
    yield "csc: sin at pi over 7", sin(a), 64*x**6 - 112*x**4 + 56*x**2 - 7
    yield "csc: pi over 7", csc(a), p_csc
    yield "csc: reciprocal of sin", 1/sin(a), p_csc
    yield "csc: pi over 9", csc(pi/9), 3*x**6 - 36*x**4 + 96*x**2 - 64
    yield "cot: tan at pi over 7", tan(a), x**6 - 21*x**4 + 35*x**2 - 7
    yield "cot: pi over 7", cot(a), p_cot
    yield "cot: cos divided by sin", cos(a)/sin(a), p_cot
    yield "cot: reciprocal of tan", 1/tan(a), p_cot
    yield "cot: pi over 9", cot(pi/9), 3*x**6 - 27*x**4 + 33*x**2 - 1

    # cot(3*pi/10) = tan(pi/5), whose square is 5 - 2*sqrt(5).
    p = x**4 - 10*x**2 + 5
    yield "cot at 3 pi over 10: default", cot(3*pi/10), p
    yield "cot at 3 pi over 10: compose=False", cot(3*pi/10), p, False
    # Multiply x minus each of the eight conjugates 1 +/- sqrt(5)
    # +/- sqrt(6) +/- sqrt(2).
    yield ("mixed reciprocals: sec plus csc", sec(2*pi/5) + csc(pi/12),
           x**8 - 8*x**7 - 24*x**6 + 256*x**5 - 112*x**4
           - 1408*x**3 + 1024*x**2 + 1536*x + 256)
    # (4*t-2)*(2*t**2-1)-1 is the cubic for t = cos(pi/7).
    yield "sec identity: direct", 4*cos(a) - sec(2*a) - 2, x
    yield "sec identity: reciprocal of cos", 4*cos(a) - 1/cos(2*a) - 2, x

    # exp(i*pi*sqrt(2)) is transcendental by Gelfond-Schneider.
    for f in (sec, csc, cot):
        yield f"irrational angle: {f.__name__}", f(pi*sqrt(2)), NotAlgebraic

    # In each row isolate the last radical, writing the identity R = sqrt(q).
    # With z = exp(i*pi/n), cos(k*pi/n) = (z**k + z**(-k))/2 and
    # sin(k*pi/n) = cos((n/2-k)*pi/n). In row 1 use sqrt(3) = 2*cos(pi/6).
    # After clearing denominators R**2-q reduces to 0 modulo Phi_(2n).
    # R is positive in all five rows (about 3.32, 3.32, 1.73, 2.65, 1.41).
    a, b, c = pi/66, pi/70, pi/84
    sums = [
        1/cos(23*a) + 4*sin(12*a) - 4*sin(16*a) + sqrt(3) - sqrt(11),
        tan(a) - 4*sin(2*a) + 4*sin(8*a) + 4*sin(12*a) - sqrt(11),
        tan(7*a) + 4*sin(4*a) - 4*sin(20*a) + 4*sin(28*a) - sqrt(3),
        tan(9*b) - 4*sin(16*b) + 4*sin(24*b) - 4*sin(32*b) + sqrt(7),
        sin(5*c)/sin(20*c) + 2*sin(5*c) - 2*sin(15*c) + 2*sin(31*c) - sqrt(2),
    ]
    for i, expr in enumerate(sums, 1):
        yield f"sum {i}: default", expr, x
        yield f"sum {i}: compose=False", expr, x, False

    # Changing one sign in row 4 leaves 8*cos(3*pi/70) = 4*(z+1/z)
    # for a primitive 140th root. This is the square-free part of
    # resultant(Phi_140(z), 4*z**2 - x*z + 4, z).
    p = (x**24 - 368*x**22 + 58880*x**20 - 5369856*x**18 + 307494912*x**16
         - 11480858624*x**14 + 281135808512*x**12 - 4432137814016*x**10
         + 43087111913472*x**8 - 240380729622528*x**6 + 690493302243328*x**4
         - 844424930131968*x**2 + 281474976710656)
    delta = 8*sin(32*b)
    yield "sign change: sum 4 with positive last sine", sums[3] + delta, p
    yield "sign change: single sine", delta, p

    # Sum-to-product gives 2*sin(pi/6)*cos(pi/9) = sin(7*pi/18).
    d = pi/18
    short = sin(d) + sin(5*d) - sin(7*d)
    yield "short sum: default", short, x
    yield "short sum: compose=False", short, x, False
    yield "short sum: one sine with compose=False", sin(d), 8*x**3 - 6*x + 1, False


def main():
    # Isolate each computation so even a long native factorization can be stopped.
    ctx = get_context("fork")
    deadline = monotonic() + 52
    failed = False
    for name, expr, expected, *options in cases():
        compose = options[0] if options else True
        reader, writer = ctx.Pipe(duplex=False)
        proc = ctx.Process(target=worker, args=(writer, expr, expected, compose))
        proc.start()
        writer.close()
        limit = min(4, max(0, deadline - monotonic()))
        proc.join(limit)
        if proc.is_alive():
            proc.kill()
            proc.join()
            message = f"timeout: exceeded {limit:g} seconds"
        else:
            try:
                message = reader.recv()
            except EOFError:
                message = f"exception: worker exited with status {proc.exitcode}"
        reader.close()
        proc.close()
        if message:
            failed = True
            print(f"BUG [{name}] {message}", flush=True)
        else:
            print(f"OK [{name}]", flush=True)
    return int(failed)


if __name__ == "__main__":
    raise SystemExit(main())
