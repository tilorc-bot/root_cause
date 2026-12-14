# 15749: Sympy returns some of the integral unevaluated

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#15749](https://github.com/sympy/sympy/issues/15749) |
| **State** | open |
| **Labels** | `integrals`, `integrals.meijerg` |
| **Opened** | 2019-01-07 |
| **Updated** | 2026-09-05 |

## Body

### Sympy returns some of the integral unevaluated

Examples:
`integrate(sqrt(sin(x)))`
`integrate(exp(sin(x)))`
`integrate(sin(x)**Rational(3,2))`

#### for integral `integrate(sqrt(sin(x)))` and `integrate(exp(sin(x)))` it returns

```
>>> from sympy import *
>>> x = symbols('x')
>>> integrate(sqrt(sin(x)))
Integral(sqrt(sin(x)), x)
```

```
>>> from sympy import *
>>> x = symbols('x')
>>> integrate(exp(sin(x)))
Integral(exp(sin(x)), x)
```

Above code is in python 3.7.1 Shell. In Sympy Live it returns in symbolic form but does not evaluate the integral.

#### for integral `integrate(sin(x)**Rational(3,2))` it returns

```
>>> from sympy import *
>>> x = symbols('x')
>>> integrate(sin(x)**Rational(3,2))
Integral(sin(x)**(3/2), x)
```

Above code is in python 3.7.1 Shell. In Sympy Live it gives `Error: Operation timed out.`

There are many more examples of integrals which either return in symbolic form without evaluated or it gives a timeout error. I have run these code in python 3.7.1 Shell, cmd and Sympy Live but none of it works. I think issues #7051 and #15730 is very much related to these issues. Do not know why this is happening but I will try to figure out this.

