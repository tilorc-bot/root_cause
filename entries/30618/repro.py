"""Checks for SymPy issue 30618: Q.extended_real is not closed under + or *."""
import sys

from sympy import Q, ask, nan, oo, symbols

x, y = symbols('x y')
both = Q.extended_real(x) & Q.extended_real(y)
failed = False


def check(name, func, expected):
    global failed
    try:
        got = func()
    except Exception as e:
        failed = True
        msg = ' '.join(str(e).split())
        print(f'BUG [{name}] exception: {type(e).__name__}: {msg}')
        return
    if got is expected:
        print(f'OK [{name}]')
    else:
        failed = True
        print(f'BUG [{name}] wrong-result: got {got}, expected {expected}')


# x = oo, y = -oo satisfies the assumptions and x + y is nan; x = y = 0 also
# satisfies them and x + y is 0. So neither True nor False is right.
check('sum: extended_real(x + y) is undecided',
      lambda: ask(Q.extended_real(x + y), both), None)
# The same for x*y, with x = 0, y = oo and with x = y = 0.
check('product: extended_real(x*y) is undecided',
      lambda: ask(Q.extended_real(x*y), both), None)

# The premises of the two counterexamples hold on their own.
check('sum: control, oo and -oo are extended real, sum is nan',
      lambda: (ask(Q.extended_real(oo)) is True
               and ask(Q.extended_real(-oo)) is True
               and (x + y).subs({x: oo, y: -oo}) is nan), True)
check('product: control, 0 and oo are extended real, product is nan',
      lambda: (ask(Q.extended_real(0)) is True
               and ask(Q.extended_real(oo)) is True
               and (x*y).subs({x: 0, y: oo}) is nan), True)
# Finite reals are closed under both operations, so True is right there.
finite = Q.real(x) & Q.real(y)
check('sum: control, True for finite real x and y',
      lambda: ask(Q.extended_real(x + y), finite), True)
check('product: control, True for finite real x and y',
      lambda: ask(Q.extended_real(x*y), finite), True)

sys.exit(1 if failed else 0)
