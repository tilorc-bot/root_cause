"""Check the run time and value of the definite integral in SymPy #30869."""

from multiprocessing import get_context

from sympy import Integral, Rational, Symbol, asin, atanh, cos, integrate, log, pi, sqrt


def compare(send, compute, expected):
    try:
        actual = compute()
        # integrate may legitimately return an unevaluated Integral. Check
        # its value too, keeping numerical quadrature inside the time limit.
        if actual == expected or abs(actual.evalf(30) - expected.evalf(30)) < 1e-25:
            result = None
        else:
            result = f"wrong-result: gave {actual}, expected {expected}"
    except Exception as exc:
        result = f"exception: {type(exc).__name__}: {exc}"
    if result:
        result = " ".join(result.splitlines())[:500]
    send.send(result)


def check(name, seconds, compute, expected):
    # Isolate each integration so a timeout cannot affect later checks.
    ctx = get_context("fork")
    receive, send = ctx.Pipe(duplex=False)
    worker = ctx.Process(target=compare, args=(send, compute, expected))
    worker.start()
    send.close()
    worker.join(seconds)
    if worker.is_alive():
        worker.kill()
        worker.join()
        error = f"timeout: exceeded {seconds} seconds, expected {expected}"
    else:
        try:
            error = receive.recv()
        except EOFError:
            error = f"exception: worker exited with status {worker.exitcode}"
    receive.close()
    worker.close()
    if error:
        print(f"BUG [{name}] {error}", flush=True)
        return False
    print(f"OK [{name}]", flush=True)
    return True


if __name__ == "__main__":
    x = Symbol("x")
    c = cos(x)
    bounds = (x, 0, pi)
    f = log((1 + c/2)/(1 - c/2))/c
    third = log((1 + c/3)/(1 - c/3))/c
    value = pi**2/3

    # F(a) = 2*pi*asin(a) for |a| < 1. The last check integrates
    # the parameter derivative at a = 1/2.
    results = [
        check("reported integral", 18, lambda: integrate(f, bounds), value),
        check("coefficient one third", 12, lambda: integrate(third, bounds),
              2*pi*asin(Rational(1, 3))),
        check("equivalent atanh form", 12,
              lambda: integrate(2*atanh(c/2)/c, bounds), value),
        check("numerical integral", 4, lambda: Integral(f, bounds).evalf(30), value),
        check("parameter derivative", 7,
              lambda: integrate(2/(1 - c**2/4), bounds), 4*pi/sqrt(3)),
    ]
    raise SystemExit(0 if all(results) else 1)
