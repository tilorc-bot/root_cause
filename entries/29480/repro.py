"""Check how ask classifies products when one factor can vanish."""

import signal

from sympy import I, Q, Symbol, ask, pi, sqrt


n = Symbol("n")
m = Symbol("m")
zero = Q.zero(n)
nonzero = Q.nonzero(n)

# With just Q.real(n) or Q.integer(n), n = 0 and n = 1 give opposite
# answers to the corresponding queries below, so ask should return None.
checks = [
    ("example 1: control, real n*pi for zero n", Q.real(n*pi), zero, True),

    ("example 2: real n*I for zero n", Q.real(n*I), zero, True),
    ("example 2: control, real n*I for real n", Q.real(n*I), Q.real(n), None),
    ("example 2: control, real n*I for nonzero n", Q.real(n*I), nonzero, False),

    ("example 3: imaginary n*I for zero n", Q.imaginary(n*I), zero, False),
    ("example 3: imaginary n*m for zero n and imaginary m",
     Q.imaginary(n*m), zero & Q.imaginary(m), False),
    ("example 3: imaginary n*I for real n", Q.imaginary(n*I), Q.real(n), None),
    ("example 3: control, imaginary n*I for nonzero n",
     Q.imaginary(n*I), nonzero, True),
    ("example 3: control, imaginary literal zero", Q.imaginary(0), True, False),

    ("example 4: integer n*pi for zero n", Q.integer(n*pi), zero, True),
    ("example 4: integer n*sqrt(2) for zero n", Q.integer(n*sqrt(2)), zero, True),
    ("example 4: integer n*m for zero n and irrational m",
     Q.integer(n*m), zero & Q.irrational(m), True),
    ("example 4: integer n*pi for integer n", Q.integer(n*pi), Q.integer(n), None),
    ("example 4: control, integer n*pi for nonzero integer n",
     Q.integer(n*pi), nonzero & Q.integer(n), False),
    ("example 4: control, integer 2*n for zero n", Q.integer(2*n), zero, True),
    ("example 4: control, integer literal zero", Q.integer(0), True, True),
]


def timed_out(signum, frame):
    raise TimeoutError("ask exceeded 3 seconds")


signal.signal(signal.SIGALRM, timed_out)
failed = False
for name, query, assumptions, expected in checks:
    signal.alarm(3)
    try:
        result = ask(query, assumptions)
    except TimeoutError as exc:
        problem = f"timeout: {exc}"
    except Exception as exc:
        problem = f"exception: {type(exc).__name__}: {exc}"
    else:
        if result is expected:
            print(f"OK [{name}]")
            continue
        problem = f"wrong-result: gave {result}, expected {expected}"
    finally:
        signal.alarm(0)
    print(f"BUG [{name}] {' '.join(problem.splitlines())[:500]}")
    failed = True

raise SystemExit(int(failed))
