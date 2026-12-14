# 24838: sympy.core.sympify.SympifyError: SympifyError.  version 1.11.1 on Python 3.10.9

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#24838](https://github.com/sympy/sympy/issues/24838) |
| **State** | open |
| **Labels** | `integrals`, `integrals.risch` |
| **Opened** | 2023-03-03 |
| **Updated** | 2023-10-08 |

## Body

Is this  a known problem? On Linux:

```
>python
Python 3.10.9 (main, Dec 19 2022, 17:35:49) [GCC 12.2.0] on linux
Type "help", "copyright", "credits" or "license" for more information.
>>> from sympy import *
>>> x= symbols('x ')
>>> integrate(exp(x+exp(x))+exp(x-exp(x)),x)

Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
  File "/home/me/.local/lib/python3.10/site-packages/sympy/integrals/integrals.py", line 1567, in integrate
    return integral.doit(**doit_flags)
  File "/home/me/.local/lib/python3.10/site-packages/sympy/integrals/integrals.py", line 612, in doit
    antideriv = self._eval_integral(
  File "/home/me/.local/lib/python3.10/site-packages/sympy/integrals/integrals.py", line 955, in _eval_integral
    result, i = risch_integrate(f, x, separate_integral=True,
  File "/home/me/.local/lib/python3.10/site-packages/sympy/integrals/risch.py", line 1829, in risch_integrate
    ans, i, b = integrate_hyperexponential(fa, fd, DE, conds=conds)
  File "/home/me/.local/lib/python3.10/site-packages/sympy/integrals/risch.py", line 1584, in integrate_hyperexponential
    i = p - (qd*derivation(qa, DE) - qa*derivation(qd, DE)).as_expr()/\
  File "/home/me/.local/lib/python3.10/site-packages/sympy/integrals/risch.py", line 928, in derivation
    r += (d.as_expr()*pv.diff(v).as_expr()).as_poly(t)
  File "/home/me/.local/lib/python3.10/site-packages/sympy/polys/polytools.py", line 70, in wrapper
    g = _sympify(g)
  File "/home/me/.local/lib/python3.10/site-packages/sympy/core/sympify.py", line 529, in _sympify
    return sympify(a, strict=True)
  File "/home/me/.local/lib/python3.10/site-packages/sympy/core/sympify.py", line 388, in sympify
    raise SympifyError(a)
sympy.core.sympify.SympifyError: SympifyError: None


```

Changing the minus sign to plus sign, the crash goes away

```
>>> integrate(exp(x+exp(x))+exp(x+exp(x)),x)
2*exp(exp(x))

```

btw, the result should have been `2*sinh(exp(x))` for the case where it crashes (i.e. with the minus sign in the second term). 

--Nasser

