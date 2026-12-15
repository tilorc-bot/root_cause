import signal

from sympy import O, S, exp, fps, symbols


x = symbols("x")
failed = False


def timeout(signum, frame):
    raise TimeoutError("exceeded 5 seconds")


def check(name, compute, expected):
    global failed
    signal.alarm(5)
    try:
        actual = compute()
        if actual == expected:
            print(f"OK [{name}]")
            return
        kind = "wrong-result"
        detail = f"gave {actual}, expected {expected}"
    except TimeoutError as exc:
        kind = "timeout"
        detail = str(exc) or "timed out"
    except Exception as exc:
        kind = "exception"
        detail = f"{type(exc).__name__}: {exc}"
    finally:
        signal.alarm(0)
    failed = True
    detail = " ".join(detail.splitlines())[:500]
    print(f"BUG [{name}] {kind}: {detail}")


def reciprocal(f, n=2):
    return fps(f).inverse().truncate(n)


signal.signal(signal.SIGALRM, timeout)
check("reported truncation", lambda: reciprocal(2 + x),
      S.Half - x/4 + O(x**2))
check("constant coefficient", lambda: reciprocal(2 + x).coeff(x, 0), S.Half)
check("linear coefficient", lambda: reciprocal(2 + x).coeff(x, 1), -S.One/4)
check("product constant",
      lambda: ((2 + x)*reciprocal(2 + x)).expand().coeff(x, 0), 1)

check("constant only", lambda: reciprocal(2 + x, 1), S.Half + O(x))
check("fractional constant", lambda: reciprocal(S.Half + x), 2 - 4*x + O(x**2))
check("negative constant", lambda: reciprocal(-2 + x), -S.Half - x/4 + O(x**2))
check("scaled exponential", lambda: reciprocal(2*exp(x), 3),
      S.Half - x/2 + x**2/4 + O(x**3))
check("constant one", lambda: reciprocal(1 + x), 1 - x + O(x**2))
check("constant minus one", lambda: reciprocal(-1 + x), -1 - x + O(x**2))

raise SystemExit(int(failed))
