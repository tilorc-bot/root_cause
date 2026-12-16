"""Real solutions of equations involving principal logarithms."""

import signal

from sympy import (
    FiniteSet, I, Interval, S, log, logcombine, oo, pi, simplify, solveset,
    sqrt, symbols,
)


class CheckTimeout(BaseException):
    pass


def timed_out(signum, frame):
    raise CheckTimeout


def check(name, compute, expected):
    signal.setitimer(signal.ITIMER_REAL, 2.5)
    try:
        actual = compute()
        if actual == expected:
            print(f"OK [{name}]")
            return True
        detail = f"wrong-result: gave {actual}, expected {expected}"
    except CheckTimeout:
        detail = "timeout: exceeded 2.5 seconds"
    except Exception as exc:
        detail = f"exception: {type(exc).__name__}: {exc}"
    finally:
        signal.setitimer(signal.ITIMER_REAL, 0)
    print(f"BUG [{name}]", " ".join(detail.splitlines())[:500])
    return False


def main():
    signal.signal(signal.SIGALRM, timed_out)
    x = symbols("x", real=True)
    p = symbols("p", positive=True)
    positive = Interval.open(0, oo)
    negative = Interval.open(-oo, 0)
    turn = 2*pi*I
    results = []

    def solve(name, expr, expected, domain=S.Reals):
        results.append(check(name, lambda: solveset(expr, x, domain), expected))

    def value(name, expr, point, expected):
        results.append(check(name, lambda: simplify(expr.subs(x, point)), expected))

    # For p > 0, log(-p) = log(p) + I*pi and log(p**2) = 2*log(p).
    square = 2*log(x) - log(x**2)
    solve("Log of a square: real solutions", square, positive)
    value("Log of a square: at -1", square, -1, turn)
    value("Log of a square: negative input", square, -p, turn)
    value("Log of a square: positive input", square, p, 0)
    value("Log of a square: undefined at zero", square, 0, S.NaN)
    solve("Log of a square: positive domain", square, positive, positive)
    solve("Log of a square: negative domain", square, S.EmptySet, negative)
    solve("Log of a square: nonnegative domain", square, positive, Interval(0, oo))
    solve("Log of a square: target 2*pi*I", square - turn, negative)
    results.append(check("Log of a square: forced combination",
                         lambda: logcombine(square, force=True), 0))

    # Exponentiating gives x**2 - 9 = 1. At the negative root both
    # arguments are negative, so their principal arguments add to 2*pi.
    pair = log(x - 3) + log(x + 3)
    root = sqrt(10)
    solve("Log sum: real solutions", pair, FiniteSet(root))
    value("Log sum: at sqrt(10)", pair, root, 0)
    value("Log sum: at -sqrt(10)", pair, -root, turn)

    def docstring_example():
        from sympy.solvers.solveset import _solve_logarithm
        y = symbols("x")
        return _solve_logarithm(log(y - 3) + log(y + 3), 0, y, S.Reals)

    results.append(check("Log sum: _solve_logarithm docstring example",
                         docstring_example, FiniteSet(root)))
    solve("Log sum: single log of the product", log(x**2 - 9), FiniteSet(-root, root))
    solve("Log sum: half coefficients", pair/2, FiniteSet(root))

    solve("Shifted log sum: target 2*pi*I", pair - turn, FiniteSet(-root))
    # For target pi*I the product is -1 and exactly one argument is negative.
    solve("Shifted log sum: target pi*I", pair - pi*I, FiniteSet(-sqrt(8), sqrt(8)))

    # Scaling by 2 preserves the argument of every nonzero real number.
    scaled = log(x) - log(2*x) + log(2)
    nonzero = S.Reals - FiniteSet(0)
    solve("Scaled argument: real solutions", scaled, nonzero)
    solve("Scaled argument: zero excluded from domain", scaled, nonzero, nonzero)

    # Equal logs require x + 1 = 2*x - 1. Both arguments are then 3.
    solve("Log difference: real solutions", log(x + 1) - log(2*x - 1), FiniteSet(2))
    return 0 if all(results) else 1


if __name__ == "__main__":
    raise SystemExit(main())
