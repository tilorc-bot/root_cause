# 20898: integrate(atan(tan(x)), x) etc. gives wrong anti-derivative

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20898](https://github.com/sympy/sympy/issues/20898) |
| **State** | open |
| **Labels** | `integrals` |
| **Opened** | 2021-02-02 |
| **Updated** | 2021-05-29 |

## Body

There is some code in the method doit of the class Integral (line 605--626 in sympy/integrals/integrals.py, latest version on master at time of writing) to handle discontinuous antiderivatives.  I have found three examples that gives the wrong answer with the current code.

Example 1:

    from sympy import integrate, atan, tan, cos, Symbol
    x = Symbol('x')
    integrate(atan(tan(x)), x)

gives

    (atan(tan(x)) + pi*floor((x - pi/2)/pi))**2/2

which is correct if the floor function is removed since there is no discontinuity to remove.  With the floor function, the answer is equivalent to `(x-pi)**2/2`.

Example 2:

    integrate(atan(tan(x))**2, x)

gives

    (atan(tan(x)) + pi*floor((x - pi/2)/pi))**3/3

which would be correct if the floor function was added outside of the
power (of course with a different coefficient).  As it is now, the
answer is equivalent to `(x-pi)**3/3`.

Example 3:

    integrate((cos(2*x))/(2+cos(x)), x).simplify()

gives

    -4*x + 2*sin(x) + 14*sqrt(3)*atan(sqrt(3)*tan(x/2)/3)/3 + 28*sqrt(3)*pi*floor(x/(2*pi) - 1/2)/3

This example gives a rather messy answer but after simplification we
can see that the coefficient of the floor function is twice as big as
it should be.  I suspect this is due to some recursion causing the
floor function to be added twice.

