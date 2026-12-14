# 23690: SystemError: excessive stack use.  Sympy 1.10.1 using Python 3.10.4

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23690](https://github.com/sympy/sympy/issues/23690) |
| **State** | open |
| **Labels** | `Performance`, `integrals.heurisch`, `polys` |
| **Opened** | 2022-06-27 |
| **Updated** | 2022-07-31 |

## Body

I do not know if this is known issue or already fixed. If it is please feel free to close this. Just reporting an issue found.

```
>python
Python 3.10.4 (main, Apr  2 2022, 09:04:19) [GCC 11.2.0] on linux
Type "help", "copyright", "credits" or "license" for more information.
>>> from sympy import *
>>> x=symbols('x')
>>> a=symbols('a')
>>> integrand="(a**2-4*cos(x)**2)**(3/4)*sin(2*x)"
>>> integrate(S(integrand),x)

Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
  File "/home/me/.local/lib/python3.10/site-packages/sympy/integrals/integrals.py", line 1566, in integrate
    return integral.doit(**doit_flags)
  File "/home/me/.local/lib/python3.10/site-packages/sympy/integrals/integrals.py", line 613, in doit
    antideriv = self._eval_integral(
  File "/home/me/.local/lib/python3.10/site-packages/sympy/integrals/integrals.py", line 1084, in _eval_integral
    h = heurisch_wrapper(g, x, hints=[])
  File "/home/me/.local/lib/python3.10/site-packages/sympy/integrals/heurisch.py", line 143, in heurisch_wrapper
    res = heurisch(f, x, rewrite, hints, mappings, retries, degree_offset,
  File "/home/me/.local/lib/python3.10/site-packages/sympy/integrals/heurisch.py", line 733, in heurisch
    solution = _integrate('Q')
  File "/home/me/.local/lib/python3.10/site-packages/sympy/integrals/heurisch.py", line 711, in _integrate
    coeff_ring = PolyRing(poly_coeffs, ground)
  File "/home/me/.local/lib/python3.10/site-packages/sympy/polys/rings.py", line 230, in __new__
    obj.monomial_mul = codegen.mul()
  File "/home/me/.local/lib/python3.10/site-packages/sympy/polys/monomials.py", line 424, in mul
    return self._build(code, name)
  File "/home/me/.local/lib/python3.10/site-packages/sympy/polys/monomials.py", line 406, in _build
    exec(code, ns)
SystemError: excessive stack use: stack is 5005 deep

```

On Linux Ubutnu 22.04 under WSL 2.0 with 128 GB RAM.


