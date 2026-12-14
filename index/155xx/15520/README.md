# 15520: 5th-order ODE with irrational coefficient fails

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#15520](https://github.com/sympy/sympy/issues/15520) |
| **State** | open |
| **Labels** | `solvers.dsolve` |
| **Opened** | 2018-11-21 |
| **Updated** | 2019-01-25 |

## Body

Follow up to #15311.

Thanks @oscarbenjamin for the fix in #15408.  
I think there are some deeper issues.  If those were fixed perhaps your fix would not be needed.  Or maybe it is still needed to get concrete results instead of `RootOf` junk; I'm not sure.

Anyway, consider this existing test:
```py
 def test_nth_linear_constant_coeff_homogeneous_rootof():
     eq = f(x).diff(x, 5) + 11*f(x).diff(x) - 2*f(x)
     sol = Eq(f(x),
         C1*exp(x*rootof(x**5 + 11*x - 2, 0)) +
         C2*exp(x*rootof(x**5 + 11*x - 2, 1)) +
         C3*exp(x*rootof(x**5 + 11*x - 2, 2)) +
         C4*exp(x*rootof(x**5 + 11*x - 2, 3)) +
        C5*exp(x*rootof(x**5 + 11*x - 2, 4)))
    assert dsolve(eq) == sol
```
But if you change the 11 to sqrt(3), it will fail
```
eq = f(x).diff(x, 5) + sqrt(3)*f(x).diff(x) - 2*f(x)
NotImplementedError: CRootOf is not supported over EX
```


Inevitably `roots` will return empty for some polynomials of degree 5 and above (b/c of Abel-Ruffini).  And then the new code falls back on `RootOf`, which fails as per @oscarbenjamin's issue #15413.
