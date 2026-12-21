import signal
from itertools import product

from sympy import FiniteSet, S, Set, nonlinsolve, solveset, symbols


class CheckTimeout(BaseException):
    pass


def expire(signum, frame):
    raise CheckTimeout


signal.signal(signal.SIGALRM, expire)
failed = False


def check(name, compute, expected):
    global failed
    signal.alarm(5)
    try:
        actual = compute()
        if actual == expected:
            print(f"OK [{name}]")
            return
        problem = f"wrong-result: gave {actual}, expected {expected}"
    except CheckTimeout:
        problem = "timeout: exceeded 5 seconds"
    except Exception as exc:
        problem = f"exception: {type(exc).__name__}: {exc}"
    finally:
        signal.alarm(0)
    failed = True
    print(f"BUG [{name}] {' '.join(problem.split())[:500]}")


m, n = symbols("m n", real=True)
f1 = 2**m - 2**(2*n)
f2 = 4*2**m - 2**(4*n)


def real_pairs(system):
    # nonlinsolve can include complex branches even for real symbols.
    result = nonlinsolve(system, m, n)
    if not isinstance(result, FiniteSet):
        return result
    pairs = set()
    for branch in result:
        domains = []
        for value in branch:
            values = value if isinstance(value, Set) else FiniteSet(value)
            real = values.intersect(S.Reals)
            if real.is_finite_set is not True:
                # Keep the original answer for diagnostics on unrestricted n.
                return result
            domains.append(real)
        for a, b in product(*domains):
            pairs.add((a.subs(n, b).simplify(), b.subs(m, a).simplify()))
    return FiniteSet(*pairs)


def eliminate_m():
    (root,) = solveset(f1, m, domain=S.Reals)
    return f2.subs(m, root)


answer = FiniteSet((2, 1))
check("reported system", lambda: real_pairs([f1, f2]), answer)
check("substitute the real root for m", eliminate_m, 4*2**(2*n) - 2**(4*n))
check("real roots after substitution",
      lambda: solveset(eliminate_m(), n, domain=S.Reals), FiniteSet(1))

# With coefficient c, both powers must equal c.
check("coefficient 16", lambda: real_pairs([f1, 16*2**m - 2**(4*n)]),
      FiniteSet((4, 2)))
check("coefficient 1", lambda: real_pairs([f1, 2**m - 2**(4*n)]),
      FiniteSet((0, 0)))
check("base 3", lambda: real_pairs([3**m - 3**(2*n), 9*3**m - 3**(4*n)]),
      answer)

# On the reals the two equations reduce to m = 2*n and m + 2 = 4*n.
check("first equation linearized", lambda: real_pairs([m - 2*n, f2]), answer)
check("both equations linearized",
      lambda: real_pairs([m - 2*n, m + 2 - 4*n]), answer)

# In the related system from #29315, 2**m and 2**n have sum 10 and
# product 16, so they must be 2 and 8 in either order.
check("related system 29315 with real symbols",
      lambda: real_pairs([m + n - 4, 2**m + 2**n - 10]),
      FiniteSet((1, 3), (3, 1)))

raise SystemExit(int(failed))
