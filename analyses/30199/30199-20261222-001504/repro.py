"""Checks for SymPy issue 30199: code that SciPyPrinter writes for lowergamma,
uppergamma, betainc and betainc_regularized inside a larger expression.

SciPy and NumPy are not needed. lambdify is given the SciPyPrinter, with the
settings lambdify itself uses for modules=["scipy", "numpy"], and mpmath
versions of the four scipy.special functions that the generated code calls.
The reference values are elementary closed forms.
"""
import inspect
import sys
from math import exp

import mpmath
from sympy import (betainc, betainc_regularized, lambdify, lowergamma,
                   symbols, uppergamma)
from sympy.printing.numpy import SciPyPrinter

# The definitions in the scipy.special documentation: gammainc, gammaincc and
# betainc are the regularized functions.
SCIPY_SPECIAL = {
    'gamma': mpmath.gamma,
    'gammainc': lambda a, x: mpmath.gammainc(a, 0, x, regularized=True),
    'gammaincc': lambda a, x: mpmath.gammainc(a, x, mpmath.inf, regularized=True),
    'beta': mpmath.beta,
    'betainc': lambda a, b, x: mpmath.betainc(a, b, 0, x, regularized=True),
}

a, x = symbols("a x", positive=True)


def scipy_lambdify(args, expr):
    printer = SciPyPrinter({'fully_qualified_modules': False, 'inline': True,
                            'allow_unknown_functions': True})
    return lambdify(args, expr, modules=[SCIPY_SPECIAL], printer=printer)


def B(z):
    """Integral of t*(1 - t)**2 from 0 to z, which is betainc(2, 3, 0, z)."""
    return z**2/2 - 2*z**3/3 + z**4/4


def upper3(z):
    """uppergamma(3, z)"""
    return (z**2 + 2*z + 2)*exp(-z)


def lower3(z):
    """lowergamma(3, z)"""
    return 2 - upper3(z)


X = 0.4
I_REG = 12*(B(X) - B(0.1))  # beta(2, 3) = 1/12

# name, how to build the function, arguments, correct value
CHECKS = [
    ("minimal repro: x over betainc",
     lambda: scipy_lambdify([x], x/betainc(2, 3, 0, x)), (X,), X/B(X)),
    ("minimal repro: control, bare betainc",
     lambda: scipy_lambdify([x], betainc(2, 3, 0, x)), (X,), B(X)),
    ("minimal repro: control, mpmath printer",
     lambda: lambdify([x], x/betainc(2, 3, 0, x), modules="mpmath"),
     (X,), X/B(X)),
    ("lowergamma: reciprocal",
     lambda: scipy_lambdify((a, x), 1/lowergamma(a, x)), (3, X), 1/lower3(X)),
    ("lowergamma: control, bare",
     lambda: scipy_lambdify((a, x), lowergamma(a, x)), (3, X), lower3(X)),
    ("uppergamma: square",
     lambda: scipy_lambdify((a, x), uppergamma(a, x)**2), (3, X), upper3(X)**2),
    ("uppergamma: control, bare",
     lambda: scipy_lambdify((a, x), uppergamma(a, x)), (3, X), upper3(X)),
    ("betainc_regularized: reciprocal",
     lambda: scipy_lambdify([x], 1/betainc_regularized(2, 3, 0.1, x)),
     (X,), 1/I_REG),
    ("betainc_regularized: control, bare",
     lambda: scipy_lambdify([x], betainc_regularized(2, 3, 0.1, x)),
     (X,), I_REG),
]


def main():
    failed = False
    for name, build, args, expected in CHECKS:
        try:
            f = build()
            got = complex(f(*args))
            if abs(got - expected) <= 1e-9*abs(expected):
                print(f"OK [{name}]")
                continue
            code = " ".join(inspect.getsource(f).split("return", 1)[1].split())
            problem = (f"wrong-result: got {got.real:.12g}, "
                       f"expected {expected:.12g}; code: {code}")
        except Exception as e:
            problem = f"exception: {type(e).__name__}: " + " ".join(str(e).split())
        failed = True
        print(f"BUG [{name}] {problem}")
    return int(failed)


if __name__ == "__main__":
    sys.exit(main())
