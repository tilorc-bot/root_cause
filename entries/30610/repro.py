"""Checks for SymPy issue 30610: ask(Q.extended_real(sqrt(x)), Q.negative(x)).

Q.negative(x) means x is a finite real number below zero, so sqrt(x) is
I*sqrt(-x), a nonzero imaginary number: not real and not infinite. The answer
is False. None ("cannot tell") would be incomplete but not wrong, so the
reported check accepts it; the controls need the exact value.
"""
import sys

from sympy import Q, Symbol, ask, sqrt

x = Symbol('x')

CHECKS = [
    # name, function, accepted results, text of the call
    ("extended_real of sqrt(x), x negative",
     lambda: ask(Q.extended_real(sqrt(x)), Q.negative(x)), (False, None),
     "ask(Q.extended_real(sqrt(x)), Q.negative(x))"),
    ("control, sqrt(-1).is_extended_real",
     lambda: sqrt(-1).is_extended_real, (False,),
     "sqrt(-1).is_extended_real"),
    ("control, real of sqrt(x), x negative",
     lambda: ask(Q.real(sqrt(x)), Q.negative(x)), (False,),
     "ask(Q.real(sqrt(x)), Q.negative(x))"),
    ("control, extended_real of sqrt(x), x positive",
     lambda: ask(Q.extended_real(sqrt(x)), Q.positive(x)), (True,),
     "ask(Q.extended_real(sqrt(x)), Q.positive(x))"),
]

failed = False
for name, func, accepted, text in CHECKS:
    try:
        result = func()
    except Exception as e:
        failed = True
        message = " ".join(str(e).split())
        print(f"BUG [{name}] exception: {text} raised {type(e).__name__}: {message}")
        continue
    if any(result is a for a in accepted):
        print(f"OK [{name}]")
    else:
        failed = True
        print(f"BUG [{name}] wrong-result: {text} gives {result}, expected {accepted[0]}")

sys.exit(1 if failed else 0)
