# 11891: SymPy cannot integrate spherical bessel functions, but it can integrate bessel functions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11891](https://github.com/sympy/sympy/issues/11891) |
| **State** | open |
| **Labels** | `integrals` |
| **Opened** | 2016-12-01 |
| **Updated** | 2019-04-25 |

## Body

The following example demonstrates a situation in which SymPy cannot integrate `x^n jn(ell, x)` unless it is expressed in terms of `besselj()`:

    #!/usr/bin/env python3

    from sympy import *


    def sphbesj(ell, x):
        return sqrt(pi/2/x) * besselj(ell + 1/S(2), x)


    def int_jl_xn():
        x = symbols('x', real=True, positive=True)
        ell = symbols('ell', integer=True, positive=True)
        n = symbols('n')


        # using jn:
        expr = jn(ell, x) * x**n

        print("integrand:")
        pprint(expr)

        I = integrate(expr, (x, 0, oo))
        print("integral:")
        pprint(I)


        # using besselj:
        expr = sphbesj(ell, x) * x**n

        print("integrand:")
        pprint(Eq(expr, simplify(expr)))

        I = integrate(expr, (x, 0, oo))
        print("integral:")
        pprint(I)


    int_jl_xn()

It should be able to do the integral in either case, possibly by doing the rewriting in terms of `besselj()` automatically.
