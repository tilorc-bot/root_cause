import signal

from sympy import KroneckerDelta, Sum, symbols


def timed_out(signum, frame):
    raise TimeoutError("exceeded 4 seconds")


def check(name, compute, expected):
    global failed
    signal.alarm(4)
    try:
        actual = compute()
        if actual == expected:
            print(f"OK [{name}]")
            return
        detail = f"wrong-result: gave {actual}, expected {expected}"
    except TimeoutError as exc:
        detail = f"timeout: {exc}"
    except Exception as exc:
        detail = f"exception: {type(exc).__name__}: {exc}"
    finally:
        signal.alarm(0)
    failed = True
    print(f"BUG [{name}] {' '.join(detail.splitlines())[:500]}")


signal.signal(signal.SIGALRM, timed_out)
failed = False
i, n = symbols("i n", integer=True)


def delta_sum(point=1, lower=2, upper=n):
    return Sum(KroneckerDelta(i, point), (i, lower, upper))


# For reversed limits only indices strictly between the endpoints count,
# each with a minus sign. Thus the reported sum is -1 for n < 1 and 0 otherwise.
check("upper bound: evaluate then substitute n=0",
      lambda: delta_sum().doit().subs(n, 0), -1)
check("upper bound: substitute n=0 then evaluate",
      lambda: delta_sum().subs(n, 0).doit(), -1)
check("upper bound: symbolic result depends on n",
      lambda: n in delta_sum().doit().free_symbols, True)
check("upper bound: longer reversed interval at n=-1",
      lambda: delta_sum().doit().subs(n, -1), -1)
check("upper bound: empty sum at n=1",
      lambda: delta_sum().doit().subs(n, 1), 0)
check("upper bound: singleton misses delta at n=2",
      lambda: delta_sum().doit().subs(n, 2), 0)

check("endpoints: reversed sum excludes upper endpoint",
      lambda: delta_sum(point=0).doit().subs(n, 0), 0)
check("endpoints: reversed sum excludes lower endpoint",
      lambda: delta_sum(point=2).doit().subs(n, 0), 0)
check("endpoints: forward sum includes lower endpoint",
      lambda: delta_sum(point=2).doit().subs(n, 3), 1)
check("lower bound: evaluate then substitute n=2",
      lambda: delta_sum(lower=n, upper=0).doit().subs(n, 2), -1)

raise SystemExit(int(failed))
