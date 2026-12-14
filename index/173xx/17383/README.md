# 17383: Sympy.integrate returns incorrect result. (Problem with DiracDelta functions.)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17383](https://github.com/sympy/sympy/issues/17383) |
| **State** | open |
| **Labels** | `integrals` |
| **Opened** | 2019-08-11 |
| **Updated** | 2020-08-10 |

## Body

Long story short:
`integrate(exp(x)* DiracDelta(x,1) , (x,-1,z))`
returns
`-Heaviside(z)`
. This is false! The correct answer would be
`DiracDelta(z, 0) - Heaviside(z)`
as can be proven using partial integration.
Interestingly, Sympy is able to correctly tell that
`integrate((1+x+b*x**2)* DiracDelta(x,1) , (x,-1,z))`
is
`DiracDelta(z, 0) - Heaviside(z)`
and that
`integrate((sinh(x)+cosh(x))* DiracDelta(x,1) , (x,-1,z))`
is
`DiracDelta(z, 0) - Heaviside(z)`
. Note that sinh(x)+cosh(x) = exp(x)
The following two integrals are also wrong:
`integrate((sinh(x-1)+cosh(x-1))* DiracDelta(x-1,1) , (x,0,z))`
returns
`-DiracDelta(0, 0) + DiracDelta(z, 0) - Heaviside(z - 1)`
and
integrate((sinh(x)+cosh(x))* DiracDelta(x-1,1) , (x,0,z))
returns
-cosh(1)*Heaviside(z - 1) - sinh(1)*Heaviside(z - 1)


Note: sympy.__version__ is "1.4"
