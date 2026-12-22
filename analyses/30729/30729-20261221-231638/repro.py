"""Checks for SymPy issue 30729: satisfiable(algorithm="z3") without Z3."""
import sys

# Make both optional solvers unavailable, whether or not they are installed:
# a None entry in sys.modules makes "import z3" raise ImportError.
sys.modules["z3"] = None
sys.modules["pycosat"] = None

from sympy import Q, Symbol, satisfiable

x = Symbol("x", real=True)
contradiction = Q.gt(x, 0) & Q.lt(x, 0)   # no real x is both > 0 and < 0

failed = False


def check(name, func, accept_import_error, accept_false):
    """OK for False and/or ImportError, as allowed; BUG for anything else."""
    global failed
    wanted = " or ".join(["False"] * accept_false
                         + ["ImportError"] * accept_import_error)
    try:
        result = func()
    except ImportError as e:
        if accept_import_error:
            print(f"OK [{name}]")
            return
        kind, got = "exception", f"ImportError: {e}"
    except Exception as e:
        kind, got = "exception", f"{type(e).__name__}: {e}"
    else:
        if accept_false and result is False:
            print(f"OK [{name}]")
            return
        kind, got = "wrong-result", f"returned {result}"
    failed = True
    print(f"BUG [{name}] {kind}: " + " ".join(f"{got}; expected {wanted}".split()))


# The issue asks for ImportError; the correct answer False is accepted too.
check("z3 requested but missing, x > 0 & x < 0",
      lambda: satisfiable(contradiction, algorithm="z3"), True, True)

check("control, dpll2 with use_lra_theory",
      lambda: satisfiable(contradiction, use_lra_theory=True), False, True)

check("control, pycosat requested but missing",
      lambda: satisfiable(contradiction, algorithm="pycosat"), True, False)

sys.exit(1 if failed else 0)
