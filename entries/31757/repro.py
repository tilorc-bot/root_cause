import signal

from sympy import Matrix, binomial, combsimp, factorial, simplify, symbols


def timeout(signum, frame):
    raise TimeoutError


def check(name, compute, expected):
    global failed
    signal.alarm(3)
    try:
        actual = compute()
        if actual == expected:
            print(f"OK [{name}]")
            return
        kind = "wrong-result"
        detail = f"gave {actual}, expected {expected}"
    except TimeoutError:
        kind, detail = "timeout", "exceeded 3 seconds"
    except Exception as exc:
        kind, detail = "exception", f"{type(exc).__name__}: {exc}"
    finally:
        signal.alarm(0)
    failed = True
    detail = " ".join(detail.splitlines())[:500]
    print(f"BUG [{name}] {kind}: {detail}")


signal.signal(signal.SIGALRM, timeout)
failed = False
a, b = symbols("a b", commutative=False)
n, k = symbols("n k", integer=True, positive=True)
coeff = binomial(n, k)
expr = coeff*a*b*a
ratio = factorial(n)/(factorial(k)*factorial(n - k))

check("simplify bare aba", lambda: simplify(a*b*a), a*b*a)
check("simplify binomial aba", lambda: simplify(expr), expr)
check("combsimp binomial aba", lambda: combsimp(expr), expr)
check("combsimp factorial ratio", lambda: combsimp(ratio), coeff)
check("combsimp factorial ratio aba", lambda: combsimp(ratio*a*b*a), expr)
check("simplify factorial ratio aba", lambda: simplify(ratio*a*b*a), expr)

A = Matrix([[0, 1], [0, 0]])
B = Matrix([[0, 0], [1, 0]])


def at_matrices(product):
    return product.subs({n: 3, k: 1}).xreplace({a: A, b: B}).doit()


check("matrix ABA", lambda: A*B*A, A)
check("matrix A squared B", lambda: A**2*B, Matrix.zeros(2))
check("original at matrices", lambda: at_matrices(expr), 3*A)
check("simplify at matrices", lambda: at_matrices(simplify(expr)), 3*A)
check("combsimp at matrices", lambda: at_matrices(combsimp(expr)), 3*A)

check("simplify numeric coefficient aba", lambda: simplify(3*a*b*a), 3*a*b*a)
check("combsimp single factorial aba", lambda: combsimp(factorial(n)*a*b*a),
      factorial(n)*a*b*a)
check("combsimp binomial ba", lambda: combsimp(coeff*b*a), coeff*b*a)
check("combsimp binomial bab", lambda: combsimp(coeff*b*a*b), coeff*b*a*b)

# Expanding allows the equivalent ordered product (a*b)**2.
pair = coeff*a*b*a*b
check("simplify binomial abab", lambda: simplify(pair).expand(), pair)
check("combsimp binomial abab", lambda: combsimp(pair).expand(), pair)

raise SystemExit(int(failed))
