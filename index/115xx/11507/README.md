# 11507: PolynomialDivisionError with resultant of two almost identical equations

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11507](https://github.com/sympy/sympy/issues/11507) |
| **State** | open |
| **Labels** | `floats`, `polys` |
| **Opened** | 2016-08-11 |
| **Updated** | 2019-03-13 |

## Body

I'm trying to run the following program

```
from sympy import *
from sympy.abc import *

def eliminate_time_variable(r):
  time_dependent_equation = -x**2 - (-8*t + z)**2 - (t**2 + y)**2 + r**2
  diff_t = diff(time_dependent_equation, t)
  time_independent_equation = resultant(time_dependent_equation, diff_t, t)
  return time_independent_equation

print(eliminate_time_variable(1.0)) # <- returns without error
eliminate_time_variable(1.000000000001) # <- fails with PolynomialDivisionError
eliminate_time_variable(0.999999999999) # <- fails with PolynomialDivisionError
```

The error message I get says that my domain is R[x,y,z] and I'm guaranteed zero detection, and the error says it might be a Sympy bug.

Does anyone see why just slight perturbations of the `r` variable produce errors?

EDIT: It seems to work with arguments 2.0, 3.0...etc, but fail for 2.5, 3.5, etc. I wonder if there's some kind of conversion to integers happening to 2.0, 3.0 etc, which might be a hint that this error is floating point related?

EDIT 2: Indeed, when `r` can be coerced to integer the domain of `time_dependent_equation.as_poly()` is `ZZ` rather than `RR`. So I guess the question boils down to: why does the resultant work in `ZZ` but not `RR`?

