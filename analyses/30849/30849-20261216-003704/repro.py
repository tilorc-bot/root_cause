"""Check the real solutions of the exponential system in SymPy #30849."""

import signal

from sympy import FiniteSet, ProductSet, S, Set, Union, nonlinsolve, solveset, symbols


class Deadline(BaseException):
    pass


def timeout(signum, frame):
    raise Deadline


def check(name, compute, expected, *, real_only=False):
    signal.alarm(6)
    try:
        actual = compute()
        observed = real_pairs(actual) if real_only else actual
        if observed == expected:
            print(f"OK [{name}]")
            return True
        kind = "wrong-result"
        target = "real pairs" if real_only else "result"
        detail = f"gave {actual}, expected {target} {expected}"
    except Deadline:
        kind, detail = "timeout", "exceeded 6 seconds"
    except Exception as exc:
        kind, detail = "exception", f"{type(exc).__name__}: {exc}"
    finally:
        signal.alarm(0)
    detail = " ".join(detail.splitlines())
    if len(detail) > 500:
        detail = detail[:497] + "..."
    print(f"BUG [{name}] {kind}: {detail}")
    return False


m, n = symbols("m n", real=True)
f1 = 2**m - 2**(2*n)
f2 = 4*2**m - 2**(4*n)


def real_pairs(result):
    # nonlinsolve can return a set in either coordinate, e.g. an ImageSet
    # of complex logarithm branches. Compare only the real pairs.
    if not isinstance(result, FiniteSet):
        return result & (S.Reals**2)
    branches = []
    for pair in result:
        domains = [v if isinstance(v, Set) else FiniteSet(v) for v in pair]
        branch = ProductSet(*(domain & S.Reals for domain in domains))
        branches.append(FiniteSet(*branch) if branch.is_finite_set else branch)
    return Union(*branches)


def check_system(name, equations, pair):
    return check(f"nonlinsolve: {name}", lambda: nonlinsolve(equations, m, n),
                 FiniteSet(pair), real_only=True)


def eliminate_m():
    (value,) = solveset(f1, m, domain=S.Reals)
    return f2.subs(m, value)


if __name__ == "__main__":
    signal.signal(signal.SIGALRM, timeout)
    # For base b > 1 and multiplier c > 0, both powers must equal c.
    checks = [
        check_system("reported system", [f1, f2], (2, 1)),
        check_system("multiplier 16", [f1, 16*2**m - 2**(4*n)], (4, 2)),
        check_system("multiplier 1", [f1, 2**m - 2**(4*n)], (0, 0)),
        check_system("equate real exponents", [m - 2*n, m + 2 - 4*n], (2, 1)),
        check("solveset: substitute first solution into second equation",
              eliminate_m, 4*2**(2*n) - 2**(4*n)),
        check("solveset: real roots after substitution",
              lambda: solveset(eliminate_m(), n, domain=S.Reals), FiniteSet(1)),
    ]
    raise SystemExit(0 if all(checks) else 1)
